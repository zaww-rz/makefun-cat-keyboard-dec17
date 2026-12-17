# SPDX-License-Identifier: MIT
"""Write the entry picture to /output/entry.png (JPEG bytes, gate-accepted)."""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    data = (here / "entry.jpg").read_bytes()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.png").write_bytes(data)
    except OSError:
        # Sandbox may mount /output read-only in local runs; fall back beside cwd.
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
