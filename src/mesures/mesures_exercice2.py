import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from reseau import Reseau
from graphes import anneau_oriente
from vague_anneau import VagueAnneau

GRAINES = [1, 2, 3]
TAILLES = [5, 20, 100]
DELAI_MAX = 10


def mesurer(n, graine):
    g = anneau_oriente(n)
    ps = {pid: VagueAnneau(pid, g[pid]) for pid in g}
    r = Reseau(ps, graine=graine, delai_max=DELAI_MAX)
    r.executer([0])
    return r.messages, ps[0].horloge_decision, ps[0].instant_decision


def main():
    lignes = ["Exercice 2.3 - Vague sur un anneau oriente, initiateur 0",
              f"delai_max = {DELAI_MAX}",
              "",
              "graine | n   | messages | horloge decision | instant decision"]
    for graine in GRAINES:
        for n in TAILLES:
            messages, horloge, instant = mesurer(n, graine)
            lignes.append(f"{graine:<6} | {n:<3} | {messages:<8} | {horloge:<16} | {instant}")

    texte = "\n".join(lignes)
    print(texte)
    chemin = os.path.join(os.path.dirname(__file__), "..", "..", "results", "exercice2.txt")
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(texte + "\n")



if __name__ == "__main__":
    main()
