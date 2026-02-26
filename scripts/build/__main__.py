#!/usr/bin/env python3
# scripts/build/__main__.py
import sys
from InquirerPy import inquirer
from pathlib import Path

from common.config import SRC_DIR
from common.finder import find_tex_files
from common.cleaner import clean_directory
from .builder import build_tex

def main() -> None:
    tex_files = find_tex_files(SRC_DIR)
    if not tex_files:
        print(f"No .tex files found under {SRC_DIR}")
        sys.exit(1)

    selected_file = inquirer.select(
        message="Select a TeX file to build:",
        choices=[str(f.relative_to(SRC_DIR)) for f in tex_files],
        pointer="▶",
        instruction="Use arrow keys to select",
        default=str(tex_files[0].relative_to(SRC_DIR))
    ).execute()
    selected_file_path = SRC_DIR / selected_file

    build_mode = inquirer.select(
        message="Choose build mode:",
        choices=["build_only", "build_and_clean"],
        default="build_only"
    ).execute()

    confirm = inquirer.confirm(
        message=f"Proceed to build {selected_file}?",
        default=True
    ).execute()
    if not confirm:
        print("Build canceled.")
        sys.exit(0)

    build_tex(selected_file_path)

    if build_mode == "build_and_clean":
        clean_directory(selected_file_path.parent)
    else:
        clean_confirm = inquirer.confirm(
            message="Do you want to clean auxiliary files now?",
            default=False
        ).execute()
        if clean_confirm:
            clean_directory(selected_file_path.parent)
        else:
            print("Skipped cleaning.")

if __name__ == "__main__":
    main()