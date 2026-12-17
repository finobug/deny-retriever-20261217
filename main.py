#!/usr/bin/env python3
"""Deny everything: golden retriever in exploded cushion fluff.

Copies the bundled 1024x1024 entry.png to the output directory.
Standard library only, deterministic.
"""
import os
import shutil


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(
        os.path.join(here, "entry.png"),
        os.path.join(out, "entry.png"),
    )
    assert os.path.getsize(os.path.join(out, "entry.png")) < 1048576


if __name__ == "__main__":
    main()
