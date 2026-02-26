#!/usr/bin/env python3
import sys
from InquirerPy import inquirer
from pathlib import Path

from common.config import SRC_DIR
from common.finder import find_tex_dirs
from common.cleaner import clean_directory

def main() -> None:
    tex_dirs = find_tex_dirs(SRC_DIR)
    if not tex_dirs:
        print(f"No .tex files found under {SRC_DIR}")
        sys.exit(1)

    selected_dir = inquirer.select(
        message="Select directory to clean auxiliary files:",
        choices=[str(d.relative_to(SRC_DIR)) for d in tex_dirs],
        pointer="▶",
        instruction="Use arrow keys to select",
        default=str(tex_dirs[0].relative_to(SRC_DIR))
    ).execute()

    clean_directory(SRC_DIR / selected_dir)

if __name__ == "__main__":
    main()