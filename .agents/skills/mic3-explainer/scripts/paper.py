"""Package explicitly named LaTeX inputs and build the review PDF from the ZIP."""

import argparse
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", type=Path, help="directory with main.tex and mic3.sty")
    parser.add_argument("output", type=Path, help="new directory for the archive, PDF and proofs")
    parser.add_argument("inputs", nargs="*", help="additional relative files, e.g. figures/method.png")
    args = parser.parse_args()
    root = args.paper.resolve()
    files = {}
    for name in ["main.tex", "mic3.sty", *args.inputs]:
        path = Path(name)
        if path.is_absolute() or ".." in path.parts or not (root / path).resolve().is_relative_to(root):
            parser.error(f"Expected a relative file inside {root}: {name}")
        if not (root / path).is_file():
            parser.error(f"Missing source file: {name}")
        files[path] = root / path

    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    archive = out / "source.zip"
    with ZipFile(archive, "x", ZIP_DEFLATED) as package:
        for name, path in files.items():
            package.write(path, name)
    with tempfile.TemporaryDirectory() as tmp:
        with ZipFile(archive) as package:
            package.extractall(tmp)
        subprocess.run(["tectonic", "--keep-logs", "main.tex"], cwd=tmp, check=True)
        for name in ("main.pdf", "main.log"):
            shutil.copyfile(Path(tmp) / name, out / name)

    pdf = out / "main.pdf"
    info = subprocess.check_output(["pdfinfo", str(pdf)], text=True, env={**os.environ, "LC_ALL": "C"})
    pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M)[1])
    subprocess.run(["pdftoppm", "-scale-to", "1350", "-png", str(pdf), str(out / "page")], check=True)
    for line in (out / "main.log").read_text(errors="replace").splitlines():
        if "Overfull" in line or "Missing character" in line:
            print(line)
    body = subprocess.check_output(["pdftotext", str(pdf), "-"], text=True)
    if "owner writes" in body or "TODO" in body:
        print("Owner slots remain. Label this as a scaffold.")
    print(f"{pages} pages. Inspect the PNGs in {out}")
    if pages != 2:
        print("Check the requested length and column layout.")


if __name__ == "__main__":
    main()
