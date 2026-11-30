"""Schlanke Kopie eines Repo-Stands: ohne .git und Bilder; Bildordner als Symlinks auf die Basis (nur lesen)."""
import shutil, sys
from pathlib import Path
base, dest = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
assert not dest.exists(), dest
def ignore(d, names):
    p = Path(d)
    skip = {".git"} if p == base else set()
    if p.name == "bilder":
        skip |= {n for n in names if (p / n).is_dir()}
    return skip
shutil.copytree(base, dest, ignore=ignore)
for b in base.glob("*/bilder"):
    for sub in ("facebook-linkedin-4x5", "story-9x16"):
        (dest / b.relative_to(base) / sub).symlink_to(b / sub)
print(dest)
