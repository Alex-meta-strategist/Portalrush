#!/usr/bin/env python3
"""Photographie les armes des îles pour l'hôtel des ventes.   python icones_armes.py <dossier scripts du skill> <dossier des dépôts>"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, sys.argv[1])
import modele
R = {}
for d in sorted(Path(sys.argv[2]).glob("Portalrush-*")):
    ile = d.name.split("-", 1)[1]
    for f in sorted((d / "blockbench/armes").glob("*.bbmodel")):
        m = modele.charger(f)
        meilleure = None
        for yaw in (0, 30, 60, 90, 120, 150):       # le profil le plus lisible : celui qui montre le plus de surface
            im = modele.dessiner(m, yaw=yaw + 8, pitch=8, taille=512)
            n = (np.array(im)[:, :, 3] > 0).sum()
            if meilleure is None or n > meilleure[0]: meilleure = (n, im)
        im = meilleure[1]; im = im.crop(im.getbbox())
        if im.height > im.width * 1.35: im = im.rotate(-45, expand=True, resample=Image.BICUBIC); im = im.crop(im.getbbox())
        elif im.width > im.height * 1.35: im = im.rotate(45, expand=True, resample=Image.BICUBIC); im = im.crop(im.getbbox())
        k = 60 / max(im.size); im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
        c = Image.new("RGBA", (64, 64)); c.alpha_composite(im, ((64 - im.width) // 2, (64 - im.height) // 2))
        bord = Image.new("RGBA", (64, 64), (26, 12, 22, 255)); bord.putalpha(c.getchannel("A").filter(ImageFilter.MaxFilter(3)))
        bord.alpha_composite(c); bord.save(f"donnees/icones/{ile}_{f.stem}.png"); R[f"{ile}:armes/{f.stem}"] = f"{ile}_{f.stem}.png"
json.dump(R, open("donnees/icones.json", "w"), indent=0)
p = Image.new("RGBA", (8 * 132, 3 * 132), (240, 225, 190, 255))
for n, v in enumerate(R.values()): p.alpha_composite(Image.open("donnees/icones/" + v).resize((128, 128), Image.NEAREST), (n % 8 * 132, n // 8 * 132))
p.save("/tmp/armes.png")
