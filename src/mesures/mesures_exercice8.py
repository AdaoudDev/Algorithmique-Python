import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from reseau import Reseau
from graphes import graphe_complet, ligne
from echo_extinction import EchoExtinction

GRAINES = [1, 2, 3]
DELAI_MAX = 10


def gauche_rapide(src, dst):
    return 1 if dst < src else 1000


def lancer(g, initiateurs, graine, delai=None):
    ps = {pid: EchoExtinction(pid, g[pid]) for pid in g}
    r = Reseau(ps, graine=graine, delai_max=DELAI_MAX, delai=delai)
    r.executer(initiateurs)
    leader = [pid for pid in ps if ps[pid].decide]
    return r.messages, leader


def main():
    lignes = ["Exercice 8.2 - Election par echo avec extinction, graphe complet, tous initiateurs",
              f"delai_max = {DELAI_MAX}, graines {GRAINES}", "",
              "n  | |E| | graine | messages | 2|E| | leader"]
    for n in [10, 20, 40]:
        g = graphe_complet(n)
        m = n * (n - 1) // 2
        for graine in GRAINES:
            messages, leader = lancer(g, list(g), graine)
            lignes.append(f"{n:<2} | {m:<3} | {graine:<6} | {messages:<8} | {2 * m:<4} | {leader}")

    lignes += ["", "Exercice 8.3 - Ligne 0 - 1 - ... - (n-1), tous initiateurs a t = 0",
               "delai 1 vers la gauche, 1000 vers la droite (aucun tirage aleatoire)", "",
               "n  | |E| | messages | 2|E| | vague isolee | n x |E| | n^2/2 | leader"]
    for n in [10, 20, 40, 80]:
        g = ligne(n)
        m = n - 1
        messages, leader = lancer(g, list(g), 1, gauche_rapide)
        isolee, _ = lancer(g, [n - 1], 1, gauche_rapide)
        lignes.append(f"{n:<2} | {m:<3} | {messages:<8} | {2 * m:<4} | {isolee:<12} | {n * m:<7} | {n * n // 2:<5} | {leader}")

    texte = "\n".join(lignes)
    print(texte)
    chemin = os.path.join(os.path.dirname(__file__), "..", "..", "results", "exercice8.txt")
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(texte + "\n")


if __name__ == "__main__":
    main()
