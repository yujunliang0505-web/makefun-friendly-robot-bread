"""Friendly Robot Baking Bread - make.fun image entry.

Copies the bundled 1024x1024 artwork to the output location the
competition gate reads: /output/entry.png. When /output is not
writable (local runs), falls back to ./output/entry.png beside
this file so the entry can be verified anywhere.
"""

from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "assets" / "friendly-robot-baking-bread.png"
CANDIDATES = (Path("/output"), ROOT / "output")


def emit(source: Path, directories) -> Path:
    """Copy source into the first writable directory; return the path."""
    last_error = None
    for directory in directories:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.png"
            shutil.copyfile(source, target)
            return target
        except OSError as error:  # read-only or missing mount: try next
            last_error = error
    raise RuntimeError(f"no writable output directory: {last_error}")


def check_png(path: Path) -> None:
    """Fail loudly unless path is a PNG within the 1 MiB gate limit."""
    data = path.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError(f"{path} is not a PNG file")
    if len(data) > 1024 * 1024:
        raise ValueError(f"{path} is {len(data)} bytes, over the 1 MiB limit")


def main() -> int:
    if not SOURCE.is_file():
        print(f"missing artwork: {SOURCE}", file=sys.stderr)
        return 1
    check_png(SOURCE)
    written = emit(SOURCE, CANDIDATES)
    print(f"wrote {written} ({written.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
