"""Golden retriever yang menyangkal semuanya.

Menyalin gambar entry.png yang berada di direktori yang sama
dengan berkas ini menuju direktori keluaran pilihan lingkungan.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    di_sini = Path(__file__).resolve().parent
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(di_sini / "entry.png", folder / "entry.png")
    assert (folder / "entry.png").is_file()


if __name__ == "__main__":
    main()
