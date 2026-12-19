import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from reseau import Reseau
from graphes import arbre_aleatoire
from vague_arbre import VagueArbre

GRAINES = [1, 2, 3, 4, 5]
TAILLES = [5, 20, 100]
DELAI_MAX = 10


def mesurer(n, graine):
    g = arbre_aleatoire(n, graine)
    ps = {pid: VagueArbre(pid, g[pid]) for pid in g}
    r = Reseau(ps, graine=graine, delai_max=DELAI_MAX)
    r.executer(list(g))
    decideurs = [pid for pid in ps if ps[pid].decide]
    voisins = len(decideurs) == 2 and decideurs[1] in g[decideurs[0]]
    return r.messages, decideurs, voisins


def main():
    lignes = ["Exercice 3.2 - Vague sur un arbre aleatoire, tous initiateurs",
              f"delai_max = {DELAI_MAX}, l'arbre et le reseau utilisent la meme graine", "",
              "graine | n   | messages | 2(n-1) | decideurs | voisins"]
    for graine in GRAINES:
        for n in TAILLES:
            messages, decideurs, voisins = mesurer(n, graine)
            lignes.append(f"{graine:<6} | {n:<3} | {messages:<8} | {2 * (n - 1):<6} | {str(decideurs):<9} | {voisins}")

    texte = "\n".join(lignes)
    print(texte)
    chemin = os.path.join(os.path.dirname(__file__), "..", "..", "results", "exercice3.txt")
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(texte + "\n")


if __name__ == "__main__":
    main()
