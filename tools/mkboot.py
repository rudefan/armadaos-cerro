#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
mkboot.py - Android boot image (header v0) packer / inspector for Sony Xperia
            msm8998 "yoshino" devices (XZP / maple, XZS, XZ1 ...).

Why this exists
---------------
On yoshino the DTB is *not* in a separate dtbo partition.  Sony's LK finds the
device tree by looking at the FDT(s) that are appended to the kernel blob inside
boot.img, and it trusts the header's ``kernel_size`` to know where that blob
ends.  Therefore:

    kernel_size == len(kernel) + len(all appended DTBs)

If you forget to fold the DTBs into ``kernel_size`` the bootloader cannot find a
matching DTB, silently gives up and drops you back to fastboot.  That failure
mode is already verified on hardware, so this tool always accounts for it.

Packing layout (page size 4096):

    [ boot header, padded to page_size ][ kernel | dtb1 | dtb2 ... ][ ramdisk ]

Header v0 fields written by default (XZP values):

    magic         "ANDROID!"
    kernel_addr   0x00008000
    ramdisk_addr  0x01000000
    tags_addr     0x00f00000
    page_size     4096
    header_version 0

Usage
-----
Pack::

    python mkboot.py --kernel Image.gz --dtb maple.dtb -r ramdisk.cpio.gz \
        --cmdline "console=ttyMSM0,115200n8 ..." -o boot.img

Inspect::

    python mkboot.py --dump los-boot.img
    python mkboot.py --dump los-boot.img --extract-dtb outdir/

`--dump` prints every header field, the absolute offset/size of each FDT found
in the kernel blob (plus its model/compatible strings), and the ramdisk offset
and size.  Exit status is non-zero when the image cannot be parsed.

Pure Python 3 standard library only.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import struct
import sys
import zlib

# --------------------------------------------------------------------------
# constants
# --------------------------------------------------------------------------

BOOT_MAGIC = b"ANDROID!"
FDT_MAGIC = 0xD00DFEED
FDT_MAGIC_BYTES = b"\xd0\x0d\xfe\xed"

DEFAULT_PAGE_SIZE = 4096
DEFAULT_KERNEL_ADDR = 0x00008000
DEFAULT_RAMDISK_ADDR = 0x01000000
DEFAULT_TAGS_ADDR = 0x00F00000
DEFAULT_HEADER_VERSION = 0

# magic[8] + 10*u32 + name[16] + cmdline[512] + id[32] + extra_cmdline[1024]
HEADER_FMT = "<8s10I16s512s32s1024s"
HEADER_SIZE = struct.calcsize(HEADER_FMT)  # 1632
assert HEADER_SIZE == 1632, HEADER_SIZE

MAX_CMDLINE = 512
MAX_EXTRA_CMDLINE = 1024
MAX_NAME = 16

# Android boot image os_version encoding: (A << 14) | (B << 7) | C
OS_VERSION_DEFAULT = 0

COMPRESSION_NAMES = {
    b"\x1f\x8b": "gzip",
    b"\xfd7zXZ\x00": "xz",
    b"\x04\x22\x4d\x18": "lz4",
    b"BZh": "bzip2",
    b"\x5d\x00\x00": "lzma",
    b"070701": "cpio (newc)",
    b"070702": "cpio (crc)",
    b"070707": "cpio (odc)",
}


# --------------------------------------------------------------------------
# small helpers
# --------------------------------------------------------------------------

def align(value: int, alignment: int) -> int:
    """Round *value* up to a multiple of *alignment*."""
    if alignment <= 1:
        return value
    return (value + alignment - 1) // alignment * alignment


def read_file(path: str) -> bytes:
    with open(path, "rb") as fh:
        return fh.read()


def write_file(path: str, data: bytes) -> None:
    parent = os.path.dirname(os.path.abspath(path))
    if parent and not os.path.isdir(parent):
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(data)


def human(n: int) -> str:
    if n >= 1024 * 1024:
        return "%.2f MiB" % (n / (1024.0 * 1024.0))
    if n >= 1024:
        return "%.1f KiB" % (n / 1024.0)
    return "%d B" % n


def detect_compression(blob: bytes) -> str:
    for magic, name in COMPRESSION_NAMES.items():
        if blob.startswith(magic):
            return name
    if blob[:2] == b"\x1f\x8b":
        return "gzip"
    return "raw" if blob else "empty"


def cmdline_field(text: str, limit: int, what: str) -> bytes:
    raw = text.encode("utf-8")
    if len(raw) >= limit:
        raise SystemExit(
            "error: %s is %d bytes, max %d (must keep a trailing NUL)"
            % (what, len(raw), limit - 1)
        )
    return raw + b"\x00" * (limit - len(raw))


# --------------------------------------------------------------------------
# boot header
# --------------------------------------------------------------------------

class BootHeader(object):
    """Android boot image header, version 0 (+ v1/v2 extra fields for dumping)."""

    __slots__ = (
        "magic", "kernel_size", "kernel_addr", "ramdisk_size", "ramdisk_addr",
        "second_size", "second_addr", "tags_addr", "page_size",
        "header_version", "os_version", "name", "cmdline", "id",
        "extra_cmdline", "recovery_dtbo_size", "recovery_dtbo_offset",
        "header_size", "dtb_size", "dtb_addr",
    )

    def __init__(self, data: bytes):
        if len(data) < HEADER_SIZE:
            raise ValueError(
                "file too small for a boot header (%d < %d bytes)"
                % (len(data), HEADER_SIZE)
            )
        (
            magic, kernel_size, kernel_addr, ramdisk_size, ramdisk_addr,
            second_size, second_addr, tags_addr, page_size,
            header_version, os_version, name, cmdline, img_id, extra_cmdline,
        ) = struct.unpack_from(HEADER_FMT, data, 0)

        self.magic = magic
        self.kernel_size = kernel_size
        self.kernel_addr = kernel_addr
        self.ramdisk_size = ramdisk_size
        self.ramdisk_addr = ramdisk_addr
        self.second_size = second_size
        self.second_addr = second_addr
        self.tags_addr = tags_addr
        self.page_size = page_size
        self.header_version = header_version
        self.os_version = os_version
        self.name = name
        self.cmdline = cmdline
        self.id = img_id
        self.extra_cmdline = extra_cmdline

        # v1/v2 additions live right after the v0 struct (header_size tells us).
        self.recovery_dtbo_size = 0
        self.recovery_dtbo_offset = 0
        self.header_size = 0
        self.dtb_size = 0
        self.dtb_addr = 0
        if header_version >= 1 and len(data) >= HEADER_SIZE + 16:
            (self.recovery_dtbo_size, self.recovery_dtbo_offset,
             self.header_size) = struct.unpack_from("<3I", data, HEADER_SIZE)
            if header_version >= 2 and len(data) >= HEADER_SIZE + 24:
                (self.dtb_size, self.dtb_addr) = struct.unpack_from(
                    "<2I", data, HEADER_SIZE + 16
                )

    # -- text helpers ----------------------------------------------------
    def text(self, field: bytes) -> str:
        return field.split(b"\x00", 1)[0].decode("utf-8", "replace")

    @property
    def cmdline_str(self) -> str:
        return self.text(self.cmdline)

    @property
    def extra_cmdline_str(self) -> str:
        return self.text(self.extra_cmdline)

    @property
    def name_str(self) -> str:
        return self.text(self.name)

    # -- layout ----------------------------------------------------------
    @property
    def effective_page_size(self) -> int:
        # Some ancient/odd images store 0; fall back to 2048 like mkbootimg.
        return self.page_size if self.page_size else 2048

    @property
    def kernel_offset(self) -> int:
        return self.effective_page_size  # header occupies exactly one page

    @property
    def ramdisk_offset(self) -> int:
        return align(self.kernel_offset + self.kernel_size,
                     self.effective_page_size)

    @property
    def second_offset(self) -> int:
        return align(self.ramdisk_offset + self.ramdisk_size,
                     self.effective_page_size)

    @property
    def recovery_dtbo_offset_file(self) -> int:
        if self.header_version < 1 or self.recovery_dtbo_size == 0:
            return 0
        return align(self.second_offset + self.second_size,
                     self.effective_page_size)

    @property
    def dtb_offset_file(self) -> int:
        if self.header_version < 2 or self.dtb_size == 0:
            return 0
        base = self.recovery_dtbo_offset_file or align(
            self.second_offset + self.second_size, self.effective_page_size
        )
        base += self.recovery_dtbo_size
        return align(base, self.effective_page_size)

    def serialize(self) -> bytes:
        if self.header_version != 0:
            raise ValueError("only header v0 can be written")
        raw = struct.pack(
            HEADER_FMT,
            BOOT_MAGIC,
            self.kernel_size, self.kernel_addr,
            self.ramdisk_size, self.ramdisk_addr,
            self.second_size, self.second_addr,
            self.tags_addr, self.page_size,
            self.header_version, self.os_version,
            self.name, self.cmdline, self.id, self.extra_cmdline,
        )
        return raw + b"\x00" * (self.page_size - len(raw))


# --------------------------------------------------------------------------
# FDT parsing
# --------------------------------------------------------------------------

class Fdt(object):
    __slots__ = ("offset", "size", "version", "model", "compatible", "raw")

    def __init__(self, blob: bytes, offset: int):
        (magic, totalsize, off_struct, off_strings, off_rsvmap, version,
         _last_comp, _cpu, size_strings, size_struct) = struct.unpack_from(
            ">10I", blob, offset
        )
        if magic != FDT_MAGIC:
            raise ValueError("bad FDT magic 0x%08x" % magic)
        self.offset = offset
        self.size = totalsize
        self.version = version
        self.raw = blob[offset:offset + totalsize]
        self.model = None
        self.compatible = []
        try:
            self._parse_names(off_struct, off_strings, size_struct, size_strings)
        except Exception:
            # Names are cosmetic; never fail the whole dump over them.
            pass

    def _parse_names(self, off_struct, off_strings, size_struct, size_strings):
        blob = self.raw
        strings = blob[off_strings:off_strings + size_strings]
        struct_blk = blob[off_struct:off_struct + size_struct]
        pos = 0
        depth = 0
        while pos + 4 <= len(struct_blk):
            (token,) = struct.unpack_from(">I", struct_blk, pos)
            pos += 4
            if token == 1:  # FDT_BEGIN_NODE
                end = struct_blk.find(b"\x00", pos)
                if end < 0:
                    return
                pos = align(end + 1, 4)
                depth += 1
            elif token == 2:  # FDT_END_NODE
                depth -= 1
            elif token == 3:  # FDT_PROP
                if pos + 8 > len(struct_blk):
                    return
                (plen, nameoff) = struct.unpack_from(">II", struct_blk, pos)
                pos += 8
                value = struct_blk[pos:pos + plen]
                pos = align(pos + plen, 4)
                if depth == 1 and nameoff < len(strings):
                    end = strings.find(b"\x00", nameoff)
                    pname = strings[nameoff:end if end >= 0 else len(strings)]
                    if pname == b"model":
                        self.model = value.split(b"\x00", 1)[0].decode(
                            "utf-8", "replace")
                    elif pname == b"compatible":
                        self.compatible = [
                            s.decode("utf-8", "replace")
                            for s in value.split(b"\x00")
                            if s
                        ]
            elif token == 4:  # FDT_NOP
                continue
            elif token == 9:  # FDT_END
                return
            else:
                return

    def describe(self) -> str:
        bits = []
        if self.model:
            bits.append("model=%s" % self.model)
        if self.compatible:
            bits.append("compatible={%s}" % ", ".join(self.compatible))
        return " ".join(bits)


def scan_fdts(blob: bytes):
    """Return a list of :class:`Fdt` for every valid flattened device tree.

    DTBs are normally concatenated back to back, but *not* 8-byte aligned in
    real Sony images (los-boot.img FDT#1 ends at 15,457,342 and FDT#2 begins at
    that exact byte), so advance by ``totalsize`` -- never by the aligned size,
    and never resynchronise on an 8-byte boundary.
    """
    found = []
    pos = 0
    total = len(blob)
    while pos + 40 <= total:
        idx = blob.find(FDT_MAGIC_BYTES, pos)
        if idx < 0:
            break
        if idx + 40 > total:
            break
        pos = idx + 4  # fallback: keep looking just past this candidate
        try:
            (magic, totalsize, off_struct, off_strings, off_rsvmap,
             _ver, _lc, _cpu, size_strings, size_struct) = struct.unpack_from(
                ">10I", blob, idx
            )
        except struct.error:
            break
        plausible = (
            magic == FDT_MAGIC
            and 40 <= totalsize <= total - idx
            and off_struct < totalsize
            and off_strings < totalsize
            and off_rsvmap < totalsize
            and size_struct >= 8
            and off_struct + size_struct <= totalsize
            and off_strings + size_strings <= totalsize
        )
        if plausible:
            try:
                fdt = Fdt(blob, idx)
            except ValueError:
                fdt = None
            if fdt is not None:
                found.append(fdt)
                # next DTB may start at exactly idx+totalsize (unaligned)
                pos = idx + max(4, totalsize)
                continue
        pos = idx + 4
    return found


# --------------------------------------------------------------------------
# dump
# --------------------------------------------------------------------------

def dump_image(path: str, extract_dir: str = None) -> int:
    data = read_file(path)
    print("boot image : %s" % os.path.abspath(path))
    print("file size  : %d (%s)" % (len(data), human(len(data))))
    try:
        hdr = BootHeader(data)
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2

    if hdr.magic != BOOT_MAGIC:
        print("error: bad magic %r (expected %r)" % (hdr.magic, BOOT_MAGIC),
              file=sys.stderr)
        return 2

    print("magic      : %s" % hdr.magic.decode("ascii", "replace"))
    print("header ver : %d" % hdr.header_version)
    print("page size  : %d" % hdr.effective_page_size)
    print("name       : %s" % (hdr.name_str or "-"))
    print("cmdline    : %s" % (hdr.cmdline_str or "-"))
    if hdr.extra_cmdline_str:
        print("extra cmd  : %s" % hdr.extra_cmdline_str)
    if any(hdr.id):
        print("id         : %s" % hdr.id.hex())
    print("os_version : 0x%08x" % hdr.os_version)

    # ---- kernel -------------------------------------------------------
    k_off, k_size = hdr.kernel_offset, hdr.kernel_size
    k_end = k_off + k_size
    kernel = data[k_off:k_end]
    print("kernel     : offset %d size %d (%s) addr 0x%08x end %d"
          % (k_off, k_size, human(k_size), hdr.kernel_addr, k_end))
    if len(kernel) < k_size:
        print("  WARNING  : kernel truncated by %d bytes"
              % (k_size - len(kernel)))
    comp = detect_compression(kernel)
    print("  payload  : %s%s"
          % (comp, "" if comp in ("raw", "empty") else " (compressed)"))

    # ---- FDTs inside the kernel blob ----------------------------------
    fdts = scan_fdts(kernel)
    print("DTB / FDT  : %d found in kernel blob" % len(fdts))
    if not fdts:
        print("  none")
    for i, fdt in enumerate(fdts, 1):
        abs_off = k_off + fdt.offset
        trail = len(kernel) - (fdt.offset + fdt.size)
        print("  #%d offset %d size %d (%s) fdt_ver %d trailing %d"
              % (i, abs_off, fdt.size, human(fdt.size), fdt.version, trail))
        desc = fdt.describe()
        if desc:
            print("      %s" % desc)
    if fdts:
        last_end = fdts[-1].offset + fdts[-1].size
        raw_bytes = sum(f.size for f in fdts)
        print("  DTB span  : kernel+%d .. kernel+%d (%d bytes in %d FDTs)"
              % (fdts[0].offset, last_end, raw_bytes, len(fdts)))
        printed_end = k_off + last_end
        print("  end offset: %d; kernel_size ends at %d -> last FDT %s "
              "kernel_size" % (printed_end, k_end,
                               "inside" if last_end <= k_size else "OUTSIDE"))
        if last_end > k_size:
            print("  WARNING  : last FDT extends past kernel_size -> LK will "
                  "not find it (fastboot fallback)")

    # ---- ramdisk ------------------------------------------------------
    r_off, r_size = hdr.ramdisk_offset, hdr.ramdisk_size
    ramdisk = data[r_off:r_off + r_size]
    print("ramdisk    : offset %d size %d (%s) addr 0x%08x%s"
          % (r_off, r_size, human(r_size), hdr.ramdisk_addr,
             "" if r_size else "  (none)"))
    if r_size:
        print("  payload  : %s" % detect_compression(ramdisk))
        if len(ramdisk) < r_size:
            print("  WARNING  : ramdisk truncated by %d bytes"
                  % (r_size - len(ramdisk)))

    # ---- second / dtbo / dtb -----------------------------------------
    if hdr.second_size:
        print("second     : offset %d size %d (%s) addr 0x%08x"
              % (hdr.second_offset, hdr.second_size, human(hdr.second_size),
                 hdr.second_addr))
    if hdr.header_version >= 1 and hdr.recovery_dtbo_size:
        print("recovery_dtbo: offset %d size %d (%s)"
              % (hdr.recovery_dtbo_offset_file, hdr.recovery_dtbo_size,
                 human(hdr.recovery_dtbo_size)))
    if hdr.header_version >= 2 and hdr.dtb_size:
        print("dtb        : offset %d size %d (%s) addr 0x%08x"
              % (hdr.dtb_offset_file, hdr.dtb_size, human(hdr.dtb_size),
                 hdr.dtb_addr))

    # ---- slack / tail -------------------------------------------------
    tail_end = (hdr.dtb_offset_file + hdr.dtb_size
                if hdr.header_version >= 2 and hdr.dtb_size
                else r_off + r_size)
    tail_end = max(tail_end, k_end)
    if len(data) > tail_end:
        print("trailing   : %d bytes after last used page (%s)"
              % (len(data) - tail_end, human(len(data) - tail_end)))

    # ---- extract ------------------------------------------------------
    if extract_dir:
        os.makedirs(extract_dir, exist_ok=True)
        written = []
        for i, fdt in enumerate(fdts, 1):
            suffix = ""
            if fdt.model:
                suffix = "-" + "".join(
                    ch if ch.isalnum() or ch in "-_." else "_"
                    for ch in fdt.model
                )
            out = os.path.join(extract_dir, "dtb-%02d%s.dtb" % (i, suffix))
            write_file(out, fdt.raw)
            written.append(out)
        if not fdts:
            print("extract    : nothing to extract")
        for out in written:
            print("extract    : %s (%d bytes)" % (out, os.path.getsize(out)))
    return 0


# --------------------------------------------------------------------------
# pack
# --------------------------------------------------------------------------

def load_template(path: str):
    data = read_file(path)
    hdr = BootHeader(data)
    if hdr.magic != BOOT_MAGIC:
        raise SystemExit("error: template %s has bad magic" % path)
    return hdr


def collect_dtbs(specs):
    """Expand --dtb values (repeatable and/or comma separated) into paths."""
    paths = []
    for spec in specs or []:
        for piece in spec.split(","):
            piece = piece.strip()
            if piece:
                paths.append(piece)
    return paths


def cmd_pack(args) -> int:
    page = args.page_size
    if page < 512 or page & (page - 1):
        raise SystemExit("error: --page-size must be a power of two >= 512")

    tmpl = load_template(args.template) if args.template else None

    # ---- kernel + appended DTBs ---------------------------------------
    kernel = read_file(args.kernel)
    if not kernel:
        raise SystemExit("error: kernel file %s is empty" % args.kernel)

    dtb_paths = collect_dtbs(args.dtb)
    blob = bytearray(kernel)
    total_dtb = 0
    dtb_meta = []
    for path in dtb_paths:
        dtb = read_file(path)
        if len(dtb) < 40 or dtb[:4] != FDT_MAGIC_BYTES:
            raise SystemExit(
                "error: %s is not a flattened device tree (magic %r)"
                % (path, dtb[:4])
            )
        (totalsize,) = struct.unpack_from(">I", dtb, 4)
        if totalsize > len(dtb):
            raise SystemExit(
                "error: %s declares %d bytes but file is %d"
                % (path, totalsize, len(dtb))
            )
        # FDTs must be 8-byte aligned relative to the start of the blob.
        blob += b"\x00" * (align(len(blob), 8) - len(blob))
        append_off = len(blob)
        blob += dtb
        total_dtb += len(dtb)
        dtb_meta.append((path, append_off, len(dtb)))
    kernel_dtb = bytes(blob)

    kernel_addr = args.kernel_addr
    ramdisk_addr = args.ramdisk_addr
    tags_addr = args.tags_addr
    os_version = args.os_version
    name = args.name
    cmdline = args.cmdline
    extra_cmdline = args.extra_cmdline

    if tmpl is not None:
        if kernel_addr is None:
            kernel_addr = tmpl.kernel_addr
        if ramdisk_addr is None:
            ramdisk_addr = tmpl.ramdisk_addr
        if tags_addr is None:
            tags_addr = tmpl.tags_addr
        if args.page_size_explicit is False:
            page = tmpl.effective_page_size
        if os_version is None:
            os_version = tmpl.os_version
        if cmdline is None:
            cmdline = tmpl.cmdline_str
        if extra_cmdline is None:
            extra_cmdline = tmpl.extra_cmdline_str
        if name is None:
            name = tmpl.name_str

    if kernel_addr is None:
        kernel_addr = DEFAULT_KERNEL_ADDR
    if ramdisk_addr is None:
        ramdisk_addr = DEFAULT_RAMDISK_ADDR
    if tags_addr is None:
        tags_addr = DEFAULT_TAGS_ADDR
    if os_version is None:
        os_version = OS_VERSION_DEFAULT
    if cmdline is None:
        cmdline = ""
    if extra_cmdline is None:
        extra_cmdline = ""
    if name is None:
        name = ""

    if args.cmdline_file:
        cmdline = read_file(args.cmdline_file).decode("utf-8").strip()

    # ---- ramdisk ------------------------------------------------------
    ramdisk = b""
    if args.ramdisk:
        ramdisk = read_file(args.ramdisk)
    # cpio / gzip cpio / raw are all copied verbatim: the format is the
    # ramdisk's business, the header only stores its size and load address.

    # ---- header -------------------------------------------------------
    hdr = BootHeader(b"\x00" * HEADER_SIZE)
    hdr.magic = BOOT_MAGIC
    hdr.kernel_size = len(kernel_dtb)
    hdr.kernel_addr = kernel_addr
    hdr.ramdisk_size = len(ramdisk)
    hdr.ramdisk_addr = ramdisk_addr
    hdr.second_size = 0
    hdr.second_addr = 0
    hdr.tags_addr = tags_addr
    hdr.page_size = page
    hdr.header_version = 0
    hdr.os_version = os_version
    hdr.name = cmdline_field(name, MAX_NAME, "--name")
    hdr.cmdline = cmdline_field(cmdline, MAX_CMDLINE, "cmdline")
    hdr.extra_cmdline = cmdline_field(extra_cmdline, MAX_EXTRA_CMDLINE,
                                      "extra cmdline")

    # id[] = sha1(kernel, len(kernel), ramdisk, len(ramdisk), second, len) as in
    # AOSP mkbootimg; kept because some bootloaders compare it.
    sha = hashlib.sha1()
    sha.update(kernel_dtb)
    sha.update(struct.pack("<I", len(kernel_dtb)))
    sha.update(ramdisk)
    sha.update(struct.pack("<I", len(ramdisk)))
    sha.update(b"")
    sha.update(struct.pack("<I", 0))
    hdr.id = sha.digest() + b"\x00" * 12  # 32-byte field

    header_page = hdr.serialize()
    assert len(header_page) == page

    # ---- assemble -----------------------------------------------------
    out = bytearray()
    out += header_page
    out += kernel_dtb
    out += b"\x00" * (align(len(out), page) - len(out))
    ramdisk_off = len(out)
    out += ramdisk
    out += b"\x00" * (align(len(out), page) - len(out))

    write_file(args.output, bytes(out))

    # ---- report (re-parsed, so it reflects the bytes on disk) ----------
    print("packed  : %s" % os.path.abspath(args.output))
    print("size    : %d (%s)" % (len(out), human(len(out))))
    print("page    : %d" % page)
    pad = len(kernel_dtb) - len(kernel) - total_dtb
    print("kernel  : offset %d size %d (%s) addr 0x%08x"
          % (hdr.kernel_offset, len(kernel_dtb), human(len(kernel_dtb)),
             kernel_addr))
    if dtb_meta:
        print("  kernel_size = kernel %d + DTBs %d + align pad %d = %d"
              % (len(kernel), total_dtb, pad, len(kernel_dtb)))
        print("  kernel_size includes DTBs: YES (this is what LK needs to "
              "find them)")
    else:
        print("  kernel_size = kernel %d (no DTBs appended)"
              % len(kernel))
    for i, (path, off, size) in enumerate(dtb_meta, 1):
        print("  dtb #%d: %s -> kernel+%d..%d (%s)" % (i, path, off,
                                                       off + size,
                                                       human(size)))
    print("ramdisk : offset %d size %d (%s) addr 0x%08x"
          % (ramdisk_off, len(ramdisk), human(len(ramdisk)), ramdisk_addr))
    print("cmdline : %s" % (cmdline or "-"))

    # sanity: re-read what we just wrote
    check = BootHeader(read_file(args.output))
    ok = (
        check.magic == BOOT_MAGIC
        and check.kernel_size == hdr.kernel_size
        and check.ramdisk_size == hdr.ramdisk_size
        and check.kernel_offset == page
        and check.ramdisk_offset == ramdisk_off
    )
    print("verify  : %s" % ("OK" if ok else "FAILED"))
    if not ok:
        return 3
    if args.dump_after_write:
        print("-" * 60)
        return dump_image(args.output)
    return 0


# --------------------------------------------------------------------------
# cli
# --------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="mkboot.py",
        description="Pack or inspect Android boot images (header v0) for "
                    "Sony msm8998 yoshino devices.",
        epilog="Examples:\n"
               "  python mkboot.py --dump boot.img\n"
               "  python mkboot.py --dump boot.img --extract-dtb dtbs/\n"
               "  python mkboot.py -k Image.gz -d maple.dtb -r ramdisk.cpio.gz "
               "-c 'console=ttyMSM0' -o boot.img",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("image", nargs="?", help="boot image to inspect "
                                            "(--dump / --extract-dtb)")

    g = p.add_argument_group("inspect")
    g.add_argument("--dump", action="store_true",
                   help="parse IMAGE and print header, FDT offsets/sizes and "
                        "ramdisk offset/size")
    g.add_argument("--extract-dtb", metavar="DIR",
                   help="extract every FDT from IMAGE into DIR")

    pk = p.add_argument_group("pack")
    pk.add_argument("-k", "--kernel", help="kernel / kernel+dtb blob "
                                           "(Image, Image.gz, Image.gz-dtb)")
    pk.add_argument("-d", "--dtb", action="append", metavar="FILE",
                    help="DTB to append to the kernel blob (repeatable, or "
                         "comma separated); kernel_size is grown by its size")
    pk.add_argument("-r", "--ramdisk", help="ramdisk (cpio or gzip cpio)")
    pk.add_argument("-c", "--cmdline", help="kernel cmdline (max 511 bytes)")
    pk.add_argument("--cmdline-file", help="read cmdline from a file")
    pk.add_argument("--extra-cmdline", help="extra_cmdline field (max 1023)")
    pk.add_argument("--name", help="image name field (max 15 bytes)")
    pk.add_argument("-o", "--output", help="output boot.img path")
    pk.add_argument("--template", metavar="BOOT_IMG",
                    help="inherit addrs / page size / cmdline from an existing "
                         "boot image (explicit flags still win)")
    pk.add_argument("--kernel-addr", type=lambda v: int(v, 0),
                    help="default 0x8000")
    pk.add_argument("--ramdisk-addr", type=lambda v: int(v, 0),
                    help="default 0x1000000")
    pk.add_argument("--tags-addr", type=lambda v: int(v, 0),
                    help="default 0xf00000")
    pk.add_argument("--page-size", type=int, default=DEFAULT_PAGE_SIZE,
                    help="default 4096")
    pk.add_argument("--os-version", type=lambda v: int(v, 0),
                    help="os_version field, hex or decimal (default 0)")
    pk.add_argument("--dump-after-write", action="store_true",
                    help="print a full dump of the produced image")
    return p


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    # --template should win over the argparse default unless --page-size was
    # given explicitly; stash that fact for cmd_pack.
    args.page_size_explicit = any(
        a == "--page-size" or a.startswith("--page-size=")
        for a in (argv if argv is not None else sys.argv[1:])
    )

    image = args.image
    if args.dump or args.extract_dtb:
        if not image:
            parser.error("--dump/--extract-dtb need an IMAGE argument")
        return dump_image(image, args.extract_dtb)

    if not args.kernel:
        parser.error("packing needs --kernel (or use --dump IMAGE)")
    if not args.output:
        parser.error("packing needs --output")
    return cmd_pack(args)


if __name__ == "__main__":
    sys.exit(main())
