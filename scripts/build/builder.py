# scripts/build/builder.py
import subprocess
import sys
from pathlib import Path
from rich.console import Console

console = Console()

def build_tex(file_path: Path) -> None:
    """Run latexmk to build a .tex file."""
    try:
        console.print(f"Building {file_path}...")
        subprocess.run(
            ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", str(file_path)],
            check=True,
            cwd=file_path.parent
        )
        console.print(f"Build successful: {file_path.with_suffix('.pdf')}")
    except subprocess.CalledProcessError as e:
        console.print(f"Build failed for {file_path}")
        sys.exit(e.returncode)