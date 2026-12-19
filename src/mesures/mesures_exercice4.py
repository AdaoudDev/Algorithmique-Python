import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from reseau import Reseau
from graphes import graphe_connexe_aleatoire
from echo import Echo

GRAPHES = [(10, 15), (50, 120), (100, 300)]
GRAINE_GRAPHE = 1
GRAINES = [1, 2, 3, 4, 5]
DELAI_MAX = 10


def mesurer(g, graine):
    ps = {pid: Echo(pid, g[pid]) for pid in g}
    r = Reseau(ps, graine=graine, delai_max=DELAI_MAX)
    r.executer([0])
    peres = {pid: ps[pid].pere for pid in ps}
    return r.messages, ps[0].horloge_decision, peres


def main():
    lignes = ["Exercice 4 - Vague d'echo, initiateur 0",
              f"delai_max = {DELAI_MAX}, graphe genere avec la graine {GRAINE_GRAPHE}, reseau avec les graines {GRAINES}", "",
              "n   | |E| | graine | messages | 2|E| | horloge decision | meme arbre qu'avec la graine 1"]
    for n, m in GRAPHES:
        g = graphe_connexe_aleatoire(n, m, GRAINE_GRAPHE)
        arbre_graine_1 = None
        for graine in GRAINES:
            messages, horloge, peres = mesurer(g, graine)
            if arbre_graine_1 is None:
                arbre_graine_1 = peres
            meme = peres == arbre_graine_1
            lignes.append(f"{n:<3} | {m:<3} | {graine:<6} | {messages:<8} | {2 * m:<4} | {horloge:<16} | {meme}")

    texte = "\n".join(lignes)
    print(texte)
    chemin = os.path.join(os.path.dirname(__file__), "..", "..", "results", "exercice4.txt")
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(texte + "\n")


if __name__ == "__main__":
    main()
