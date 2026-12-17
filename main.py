#!/usr/bin/env python3
"""Golden retriever sitting proudly in exploded sofa cushion fluff, denying everything. Stdlib only; copies entry.png to /output/entry.png."""
import os, shutil

def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(os.path.join(here, "entry.png"), os.path.join(out, "entry.png"))

if __name__ == "__main__":
    main()
