#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist.

Writes the wordless scene image bundled beside this file to
/output/entry.png. Standard library only, no network, deterministic.
"""
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "scene.png"
    if not source.is_file():
        raise FileNotFoundError(f"missing bundled scene: {source}")
    data = source.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("bundled scene is not a PNG")
    if len(data) > 1024 * 1024:
        raise ValueError(f"bundled scene exceeds 1 MiB: {len(data)} bytes")
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output)


if __name__ == "__main__":
    main()
