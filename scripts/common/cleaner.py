import subprocess
import sys
from pathlib import Path
from rich.console import Console

console = Console()

def clean_directory(tex_dir: Path) -> None:
    """Run latexmk -c in the specified directory."""
    try:
        console.print(f"Cleaning {tex_dir}...")
        subprocess.run(["latexmk", "-c"], check=True, cwd=tex_dir)
        console.print(f"Clean completed for {tex_dir}")
    except subprocess.CalledProcessError as e:
        console.print(f"Clean failed in {tex_dir}")
        sys.exit(e.returncode)