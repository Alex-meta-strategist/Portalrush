"""Lit les blocs d'un monde (fichiers .mca) sans jamais les modifier."""
import gzip, struct, zlib
from pathlib import Path


def nbt(b):
    p = 0
    def lu(f):
        nonlocal p
        v = struct.unpack_from(f, b, p)[0]; p += struct.calcsize(f); return v
    def texte():
        nonlocal p
        n = lu(">H"); v = b[p:p + n].decode("utf-8", "replace"); p += n; return v
    def val(t):
        nonlocal p
        if t in (1, 2, 3, 4, 5, 6): return lu(">" + " bhiqfd"[t])
        if t == 7: n = lu(">i"); v = b[p:p + n]; p += n; return v
        if t == 8: return texte()
        if t == 9: k = lu(">b"); n = lu(">i"); return [val(k) for _ in range(n)]
        if t == 10:
            d = {}
            while True:
                k = lu(">b")
                if not k: return d
                n = texte(); d[n] = val(k)
        n = lu(">i"); c = "iq"[t - 11]; v = struct.unpack_from(f">{n}{c}", b, p); p += n * struct.calcsize(c); return v
    lu(">b"); texte(); return val(10)


class Monde:
    def __init__(self, dossier): self.d, self.c, self.r = Path(dossier), {}, {}

    def troncon(self, cx, cz):
        if (cx, cz) not in self.c:
            k = cx >> 5, cz >> 5
            if k not in self.r:
                f = self.d / f"r.{k[0]}.{k[1]}.mca"; self.r[k] = f.read_bytes() if f.exists() else b""
            D, s = self.r[k], {}
            o = struct.unpack_from(">I", D, 4 * ((cx & 31) + (cz & 31) * 32))[0] >> 8 if D else 0
            if o:
                n, t = struct.unpack_from(">IB", D, o * 4096); b = D[o * 4096 + 5:o * 4096 + 4 + n]
                s = {q["Y"]: q for q in nbt(gzip.decompress(b) if t == 1 else zlib.decompress(b) if t == 2 else b)["sections"]}
            self.c[cx, cz] = s
        return self.c[cx, cz]

    def etat(self, x, y, z):
        e = self.troncon(x >> 4, z >> 4).get(y >> 4, {}).get("block_states")
        if not e: return "air"
        p, d = e["palette"], e.get("data"); i = 0
        if d:
            n = max(4, (len(p) - 1).bit_length()); q, m = divmod((y & 15) << 8 | (z & 15) << 4 | x & 15, 64 // n); i = d[q] >> m * n & (1 << n) - 1
        b = p[i]
        if isinstance(b, str): return b.split(":")[-1]
        nom = (b.get("id") or b.get("Name") or b.get("")).split(":")[-1]; pr = b.get("properties") or b.get("Properties")
        return nom + ("[" + ",".join(f"{k}={v}" for k, v in sorted(pr.items())) + "]" if pr else "")

    def nom(self, x, y, z): return self.etat(x, y, z).split("[")[0]

    def lumiere(self, x, y, z, quoi="BlockLight"):
        s = self.troncon(x >> 4, z >> 4).get(y >> 4, {}).get(quoi)
        if s is None: return None
        i = (y & 15) << 8 | (z & 15) << 4 | x & 15; return (s[i >> 1] >> 4 * (i & 1)) & 15
