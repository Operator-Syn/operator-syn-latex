from pathlib import Path
from typing import List

def find_tex_files(base_dir: Path) -> List[Path]:
    """Return a sorted list of all .tex files under base_dir."""
    return sorted(base_dir.rglob("*.tex"))

def find_tex_dirs(base_dir: Path) -> List[Path]:
    """Return a sorted list of directories containing .tex files."""
    return sorted({f.parent for f in base_dir.rglob("*.tex")})