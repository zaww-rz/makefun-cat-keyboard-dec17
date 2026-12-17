# SPDX-License-Identifier: MIT
"""Stdlib-only gate checks: JPEG structure, dimensions, size, identical output."""

import os
import struct
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.jpg"
MAX_BYTES = 1_048_576


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    assert data[:2] == b"\xff\xd8", "missing JPEG SOI"
    assert data[-2:] == b"\xff\xd9", "missing JPEG EOI"
    i = 2
    while i < len(data) - 1:
        assert data[i] == 0xFF, f"expected marker at {i}"
        marker = data[i + 1]
        if marker in (0xC0, 0xC2):  # SOF0 / SOF2
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        if marker == 0xDA:  # SOS: scan data begins, no SOF found
            break
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + length
    raise AssertionError("no SOF marker found")


def test_entry_is_valid_gate_image() -> None:
    data = ENTRY.read_bytes()
    assert 0 < len(data) <= MAX_BYTES
    assert jpeg_dimensions(data) == (1024, 1024)


def test_main_writes_identical_bytes(tmp_path: Path) -> None:
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(tmp_path))
    subprocess.run(
        [sys.executable, "-P", "-s", str(HERE / "main.py")],
        check=True,
        env=env,
        cwd=tmp_path,
    )
    assert (tmp_path / "entry.png").read_bytes() == ENTRY.read_bytes()
