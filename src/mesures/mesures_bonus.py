import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from reseau import Reseau
from graphes import anneau_bidirectionnel, anneau_oriente
from hirschberg_sinclair import HirschbergSinclair
from chang_roberts import ChangRoberts

TAILLES = [16, 64, 256]
NB_PERMUTATIONS = 50
GRAINE_PERMUTATIONS = 1
GRAINE_RESEAU = 1
DELAI_MAX = 10


def messages_hs(idents):
    n = len(idents)
    g = anneau_bidirectionnel(n)
    ps = {pid: HirschbergSinclair(pid, g[pid], idents[pid]) for pid in g}
    r = Reseau(ps, graine=GRAINE_RESEAU, delai_max=DELAI_MAX)
    r.executer(list(range(n)))
    return r.messages


def messages_cr(idents):
    n = len(idents)
    g = anneau_oriente(n)
    ps = {pid: ChangRoberts(pid, g[pid], idents[pid]) for pid in g}
    r = Reseau(ps, graine=GRAINE_RESEAU, delai_max=DELAI_MAX)
    r.executer(list(range(n)))
    return sum(p.messages_election for p in ps.values())


def main():
    lignes = ["Bonus - Hirschberg-Sinclair sur un anneau bidirectionnel, tous initiateurs",
              f"delai_max = {DELAI_MAX}, graine du reseau {GRAINE_RESEAU}, "
              f"{NB_PERMUTATIONS} permutations tirees avec la graine {GRAINE_PERMUTATIONS}",
              "HS : tous les messages (sondes + reponses), CR : messages d'election seulement", "",
              "n   | HS moyenne | HS max | HS croissant | HS decroissant | 8 n log2 n | CR moyenne | CR pire n(n+1)/2"]
    rng = random.Random(GRAINE_PERMUTATIONS)
    for n in TAILLES:
        hs, cr = [], []
        for _ in range(NB_PERMUTATIONS):
            idents = list(range(n))
            rng.shuffle(idents)
            hs.append(messages_hs(idents))
            cr.append(messages_cr(idents))
        croissant = messages_hs(list(range(n)))
        decroissant = messages_hs(list(range(n - 1, -1, -1)))
        cr_pire = messages_cr(list(range(n - 1, -1, -1)))
        lignes.append(f"{n:<3} | {sum(hs) / len(hs):<10.1f} | {max(hs):<6} | {croissant:<12} | {decroissant:<14} | "
                      f"{8 * n * math.log2(n):<10.0f} | {sum(cr) / len(cr):<10.1f} | {cr_pire}")

    texte = "\n".join(lignes)
    print(texte)
    chemin = os.path.join(os.path.dirname(__file__), "..", "..", "results", "bonus.txt")
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(texte + "\n")


if __name__ == "__main__":
    main()
