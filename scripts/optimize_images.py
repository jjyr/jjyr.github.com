# /// script
# dependencies = ["pillow>=11"]
# ///
"""Losslessly optimize PNG scanlines or JPEG entropy coding."""

import argparse
import io
import struct
import subprocess
import tempfile
import zlib
from itertools import groupby
from pathlib import Path

from changed_files import changed


def png_candidate(data):
    # Only the IDAT compression changes. The filter bytes, samples, palette,
    # profiles, EXIF and ancillary chunks remain exactly as written.
    signature = b"\x89PNG\r\n\x1a\n"
    if not data.startswith(signature):
        raise ValueError("invalid PNG signature")
    chunks = []
    pos = len(signature)
    while pos < len(data):
        size = int.from_bytes(data[pos:pos + 4], "big")
        chunk = data[pos:pos + size + 12]
        if len(chunk) != size + 12 or zlib.crc32(chunk[4:-4]) != int.from_bytes(chunk[-4:], "big"):
            raise ValueError("invalid PNG chunk")
        chunks.append(chunk)
        pos += len(chunk)

    output = bytearray(signature)
    for image_data, group in groupby(chunks, lambda c: c[4:8] == b"IDAT"):
        pieces = list(group)
        if not image_data:
            output.extend(b"".join(pieces))
            continue
        scanlines = zlib.decompress(b"".join(c[8:-4] for c in pieces))
        compressed = zlib.compress(scanlines, 9)
        if zlib.decompress(compressed) != scanlines:
            raise ValueError("PNG scanlines changed")
        payload = b"IDAT" + compressed
        output.extend(struct.pack(">I", len(compressed)) + payload + struct.pack(">I", zlib.crc32(payload)))
    return bytes(output)


def jpeg_candidate(path, data):
    from PIL import Image

    with Image.open(io.BytesIO(data)) as image:
        flags = ["-progressive"] if image.info.get("progressive") else []
    candidate = subprocess.check_output(["jpegtran", "-copy", "all", "-optimize", *flags, str(path)])
    if len(candidate) >= len(data):
        return data
    with Image.open(io.BytesIO(data)) as original, Image.open(io.BytesIO(candidate)) as optimized:
        # APP markers include EXIF orientation, ICC profiles and Adobe color transforms.
        if (original.format != "JPEG" or original.size != optimized.size
                or original.mode != optimized.mode or original.applist != optimized.applist
                or original.tobytes() != optimized.tobytes()):
            return data
    return candidate


def optimize(path):
    data = path.read_bytes()
    candidate = png_candidate(data) if path.suffix.lower() == ".png" else jpeg_candidate(path, data)
    if len(candidate) < len(data):
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
            tmp.write(candidate)
        staged = Path(tmp.name)
        staged.chmod(path.stat().st_mode)
        staged.replace(path)
        print(f"{path}: {len(data)} -> {len(candidate)} bytes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--since", default="HEAD")
    parser.add_argument("--force", action="store_true", help="include unchanged images")
    args = parser.parse_args()
    paths = Path("static/images").rglob("*") if args.force else changed(args.since, "static/images")
    if args.files:
        paths = args.files if args.force else set(paths).intersection(args.files)
    for path in sorted(paths):
        if path.is_file() and not path.is_symlink() and path.suffix.lower() in {".jpeg", ".jpg", ".png"}:
            optimize(path)
