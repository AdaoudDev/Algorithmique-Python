import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from reseau import Reseau
from graphes import graphe_connexe_aleatoire
from pif import PIF

GRAINES = range(10)
DELAI_MAX = 10


def lancer(g, valeurs, graine, erreur_cours):
    ps = {pid: PIF(pid, g[pid], valeurs[pid], erreur_cours) for pid in g}
    r = Reseau(ps, graine=graine, delai_max=DELAI_MAX)
    r.executer([0])
    return ps[0].decision, r.messages


def main():
    lignes = ["Exercice 5.2 - PIF sur 10 graphes aleatoires, racine 0",
              f"delai_max = {DELAI_MAX}, graines {list(GRAINES)} (taille, valeurs, graphe et reseau)",
              "valeurs tirees dans [1, 100]", "",
              "graine | n  | |E| | somme attendue | somme obtenue | max attendu | max obtenu | messages | 2|E| | somme avec erreur_cours"]
    for graine in GRAINES:
        rng = random.Random(graine)
        n = rng.randint(5, 30)
        m = rng.randint(n - 1, 2 * n)
        g = graphe_connexe_aleatoire(n, m, graine)
        valeurs = [rng.randint(1, 100) for _ in range(n)]
        (somme, maximum), messages = lancer(g, valeurs, graine, False)
        (somme_erreur, _), _ = lancer(g, valeurs, graine, True)
        lignes.append(f"{graine:<6} | {n:<2} | {m:<3} | {sum(valeurs):<14} | {somme:<13} | "
                      f"{max(valeurs):<11} | {maximum:<10} | {messages:<8} | {2 * m:<4} | {somme_erreur}")

    texte = "\n".join(lignes)
    print(texte)
    chemin = os.path.join(os.path.dirname(__file__), "..", "..", "results", "exercice5.txt")
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(texte + "\n")


if __name__ == "__main__":
    main()
