#!/usr/bin/env python3
"""Write the entry image for the make.fun bounty
"One Image: A Friendly Robot Trying to Bake Bread" (v3).

The image: a tiny earnest kitchen robot, cheeks and apron dusted
with flour, hoists a giant lopsided sourdough boule overhead. One
side of the loaf balloons up in a tall golden scored dome while
the other slumps down in a heavy drooping lobe, tilting the whole
loaf and squashing the robot's chef hat sideways. The robot
strains under the weight -- body leaning, one little foot lifted
off the counter mid-wobble -- yet beams up at its bread with big
teal eyes and the proudest "ta-da" grin. One clean,
family-friendly gag, readable even as a small thumbnail: giant
tilted loaf, tiny proud robot.

Gate notes: the final artwork ships beside this script as
``entry.png`` (1024x1024 PNG, well under the 1 MiB limit;
quantized to 256 colours so the file stays lean for the
smaller-file tie-break without hurting the picture). This program
copies that file byte-for-byte to ``$MAKEFUN_OUTPUT_DIR/entry.png``
(default ``/output/entry.png``), so the output is deterministic
and byte-identical on every run. Only the Python standard
library is used.
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB gate limit
# sha256 of the v3 artwork shipped as entry.png (384466 bytes).
EXPECTED_SHA256 = (
    "55881c8f75a8fc1d9d26d9be3132c6da9a3af921d2cba2cccaf9b29f90e5996c"
)


def validate_png(path: Path) -> None:
    """Check the source artwork before copying it.

    Verifies the PNG signature, the 1024x1024 dimensions from the
    IHDR chunk, and that the file stays within the 1 MiB size
    limit. Raises SystemExit with a clear message if anything is
    off, so a broken or swapped asset fails loudly instead of
    producing a bad entry.
    """
    if not path.is_file():
        raise SystemExit(f"error: entry image not found: {path}")
    size = path.stat().st_size
    if size > MAX_BYTES:
        raise SystemExit(
            f"error: entry.png is {size} bytes, over the 1 MiB limit"
        )
    with path.open("rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise SystemExit("error: entry.png is not a valid PNG file")
    # IHDR is the first chunk: width and height are big-endian
    # uint32 values at bytes 16-24 of the file.
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise SystemExit(
            f"error: entry.png is {width}x{height}, "
            f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    # Pin the exact v3 artwork: a swapped or re-encoded asset with
    # the right dimensions must still fail here.
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(
            f"error: entry.png sha256 is {digest}, "
            f"expected {EXPECTED_SHA256}"
        )


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    validate_png(source)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    # Confirm the copy landed byte-identical before reporting
    # success, so a truncated write cannot pass silently.
    written = hashlib.sha256(destination.read_bytes()).hexdigest()
    if written != EXPECTED_SHA256:
        raise SystemExit(
            f"error: written entry.png sha256 is {written}, "
            f"expected {EXPECTED_SHA256}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
