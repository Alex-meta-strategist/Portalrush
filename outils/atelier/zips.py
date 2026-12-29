"""Emballe tous les packs de plusieurs dossiers en .zip, prêts à copier dans le jeu.

    python zips.py sortie ../Portalrush ../Portalrush-pierrame

Écrit sortie/datapacks/*.zip et sortie/resourcepacks/*.zip. Mêmes fichiers en entrée = mêmes zips en sortie.
"""
import sys
import zipfile
from pathlib import Path


def emballer(sortie, dossiers):
    faits = []
    for p in sorted(q.parent for d in dossiers for q in Path(d).rglob("pack.mcmeta")):
        genre = "resourcepacks" if (p / "assets").exists() else "datapacks"
        cible = Path(sortie) / genre / f"{p.name}.zip"
        cible.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(cible, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for f in sorted(q for q in p.rglob("*") if q.is_file()):
                i = zipfile.ZipInfo(f.relative_to(p).as_posix(), (2026, 1, 1, 0, 0, 0))
                i.compress_type, i.external_attr = zipfile.ZIP_DEFLATED, 0o644 << 16
                z.writestr(i, f.read_bytes())
        faits.append(cible)
        print(f"{cible}  {cible.stat().st_size // 1024} Ko")
    return faits


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    emballer(sys.argv[1], sys.argv[2:])
