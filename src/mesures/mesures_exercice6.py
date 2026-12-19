import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from reseau import Reseau
from graphes import anneau_oriente
from chang_roberts import ChangRoberts

TAILLES = [10, 50, 100]
NB_PERMUTATIONS = 200
GRAINE_PERMUTATIONS = 1
GRAINE_RESEAU = 1
DELAI_MAX = 10


def messages_election(idents):
    n = len(idents)
    g = anneau_oriente(n)
    ps = {pid: ChangRoberts(pid, g[pid], idents[pid]) for pid in g}
    r = Reseau(ps, graine=GRAINE_RESEAU, delai_max=DELAI_MAX)
    r.executer(list(range(n)))
    return sum(p.messages_election for p in ps.values())


def harmonique(n):
    return sum(1 / k for k in range(1, n + 1))


def main():
    lignes = ["Exercice 6.2 - Chang-Roberts sur un anneau oriente, tous initiateurs",
              f"delai_max = {DELAI_MAX}, graine du reseau {GRAINE_RESEAU}, "
              f"{NB_PERMUTATIONS} permutations tirees avec la graine {GRAINE_PERMUTATIONS}",
              "seuls les messages d'election sont comptes (l'annonce ajoute n messages)", "",
              "n   | croissant | 2n-1 | decroissant | n(n+1)/2 | moyenne permutations | n ln n  | n H_n"]
    rng = random.Random(GRAINE_PERMUTATIONS)
    for n in TAILLES:
        croissant = messages_election(list(range(n)))
        decroissant = messages_election(list(range(n - 1, -1, -1)))
        total = 0
        for _ in range(NB_PERMUTATIONS):
            idents = list(range(n))
            rng.shuffle(idents)
            total += messages_election(idents)
        moyenne = total / NB_PERMUTATIONS
        lignes.append(f"{n:<3} | {croissant:<9} | {2 * n - 1:<4} | {decroissant:<11} | {n * (n + 1) // 2:<8} | "
                      f"{moyenne:<20.1f} | {n * math.log(n):<7.1f} | {n * harmonique(n):.1f}")

    texte = "\n".join(lignes)
    print(texte)
    chemin = os.path.join(os.path.dirname(__file__), "..", "..", "results", "exercice6.txt")
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(texte + "\n")


if __name__ == "__main__":
    main()
