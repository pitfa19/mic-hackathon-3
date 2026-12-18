"""Rebuild ownership lists without changing the stable task paths."""
import subprocess
import sys
from pathlib import Path


if __name__ == "__main__":
    subprocess.run([sys.executable, "-B", "tools/board.py"], cwd=Path(__file__).resolve().parents[1], check=True)
