"""Fabrique portalrush-carriere.zip (même méthode que les chemins du carnaval)."""
import hashlib, json, sys, zipfile, importlib.util
from pathlib import Path
_s = importlib.util.spec_from_file_location("p0", Path(__file__).resolve().parent.parent.parent / "chemins-carnaval/sources/paquet.py"); p0 = importlib.util.module_from_spec(_s); _s.loader.exec_module(p0)
p0.NS = "carriere"
class M:
    def __init__(s, c): s.W = c.W; s.avant = c.avant
def fabriquer(c, cible):
    r = p0.fabriquer(M(c), cible)
    z = zipfile.ZipFile(cible); f = {n: z.read(n) for n in z.namelist()}; z.close()
    for n in f:
        if n.endswith((".mcfunction", "pack.mcmeta")):
            t = f[n].decode()
            for a, b in (("Les chemins du carnaval sont tracés.", "La carrière est en place."), ("Les chemins du carnaval ont été retirés.", "La carrière a été retirée."), ("les chemins du carnaval", "la carrière"), ("cette version des chemins", "cette version de la carrière"), ("schedule function carriere:installer 60s", "schedule function carriere:installer 90s")): t = t.replace(a, b)
            f[n] = t.encode()
    n = "data/carriere/function/installer/fin.mcfunction"                       # les échelles posées avant leur mur, d'un tronçon à l'autre, sont remises
    f[n] = ("\n".join(f"execute in minecraft:overworld run setblock {x} {y} {z} {b}" for (x, y, z), b in sorted(r[0].items()) if b.startswith(("ladder", "lantern", "rail"))) + "\n" + f[n].decode()).encode()
    with zipfile.ZipFile(cible, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as o:
        for n in sorted(f): o.writestr(zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)), f[n], zipfile.ZIP_DEFLATED)
    return r
