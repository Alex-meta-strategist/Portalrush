"""Fabrique portalrush-carriere-agrandie.zip (même méthode que la carrière)."""
import zipfile, importlib.util
from pathlib import Path
_s = importlib.util.spec_from_file_location("p0", Path(__file__).resolve().parent.parent.parent / "chemins-carnaval/sources/paquet.py"); p0 = importlib.util.module_from_spec(_s); _s.loader.exec_module(p0)
NS = p0.NS = "carriere_agrandie"
FRAGILE = ("ladder", "lantern", "rail", "vine", "glow_lichen", "cave_vines", "hanging_roots", "lily_pad", "seagrass", "sea_pickle", "wall_torch", "short_", "fern", "moss_carpet", "red_bed", "blue_bed", "green_bed", "yellow_bed", "white_bed", "black_bed")
class M:
    def __init__(s, c): s.W = c.W; s.avant = c.avant
def fabriquer(c, cible):
    r = p0.fabriquer(M(c), cible); z = zipfile.ZipFile(cible); f = {n: z.read(n) for n in z.namelist()}; z.close()
    for n in f:
        if n.endswith((".mcfunction", "pack.mcmeta")):
            t = f[n].decode()
            for a, b in (("Les chemins du carnaval sont tracés.", "La carrière est agrandie."), ("Les chemins du carnaval ont été retirés.", "L'agrandissement de la carrière a été retiré."), ("les chemins du carnaval", "l'agrandissement de la carrière"), ("cette version des chemins", "cette version de l'agrandissement"), (f"schedule function {NS}:installer 60s", f"schedule function {NS}:installer 120s")): t = t.replace(a, b)
            f[n] = t.encode()
    n = f"data/{NS}/function/installer/fin.mcfunction"
    f[n] = ("\n".join(f"execute in minecraft:overworld run setblock {x} {y} {z} {b}" for (x, y, z), b in sorted(r[0].items(), key=lambda q: (q[0][1], q[0])) if b.startswith(FRAGILE)) + "\n" + "".join("execute in minecraft:overworld run setblock %d %d %d air\nexecute in minecraft:overworld run setblock %d %d %d %s{front_text:{messages:[%s]}}\n" % (*q, *q, r[0][q], ",".join('"%s"' % v for v in L)) for q, L in sorted(c.panneaux.items())) + f[n].decode()).encode()
    n = f"data/{NS}/function/retirer/fin.mcfunction"                          # l'eau a pu couler pendant le retrait : on vide la fosse et on assèche les escaliers
    O = "execute in minecraft:overworld run "; E = c.eau; X = sorted({x for x, y, z in E}); Z = sorted({z for x, y, z in E}); mil = (X[0] + X[-1]) // 2
    L = [O + f"fill {a} 236 {Z[0] - 1} {b} 244 {Z[-1] + 1} air replace water" for a, b in ((X[0] - 1, mil), (mil + 1, X[-1] + 1))]
    L += [O + "setblock %d %d %d %s" % (*q, v) for q in sorted(E) for v in ("air", c.L[c.V[q[1] + 64, q[2] + 320, q[0] + 688]]) if "waterlogged" in c.L[c.V[q[1] + 64, q[2] + 320, q[0] + 688]]]
    f[n] = ("\n".join(L) + "\n" + f[n].decode()).encode()
    with zipfile.ZipFile(cible, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as o:
        for n in sorted(f): o.writestr(zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)), f[n], zipfile.ZIP_DEFLATED)
    return r
