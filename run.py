#!/usr/bin/env python3
import sys
from pathlib import Path
from InquirerPy import inquirer

# Add scripts folder to Python path so we can import modules directly
SCRIPTS_DIR = Path(__file__).parent / "scripts"
sys.path.append(str(SCRIPTS_DIR))

# type: ignore
from build.__main__ import main as build_main  # type: ignore
from clean.__main__ import main as clean_main  # type: ignore

def main():
    try:
        # Let the user choose which operation to run
        choice = inquirer.select(
            message="Choose operation:",
            choices=["Build TeX file", "Clean TeX directories"],
            pointer="▶",
            instruction="Use arrow keys to select"
        ).execute()
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(0)

    if choice == "Build TeX file":
        build_main()
    elif choice == "Clean TeX directories":
        clean_main()
    else:
        print("Invalid choice")
        sys.exit(1)

if __name__ == "__main__":
    main()