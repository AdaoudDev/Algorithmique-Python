import os
import random
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import stcon
from stcon import (stcon_bfs, stcon_toutes_branches, stcon_savitch, profondeur_savitch,
                   graphe_oriente_aleatoire, graphe_sans_chemin)

GRAINE = 1
NB_GRAPHES = 100


def chrono(f):
    debut = time.perf_counter()
    resultat = f()
    return resultat, time.perf_counter() - debut


def compter_appels_savitch(n, succ, s, t):
    original = stcon.savitch
    appels = [0]

    def compteur(n, succ, u, v, k):
        appels[0] += 1
        return original(n, succ, u, v, k)

    stcon.savitch = compteur
    stcon_savitch(n, succ, s, t)
    stcon.savitch = original
    return appels[0]


def main():
    rng = random.Random(GRAINE)
    lignes = ["Exercice 10 : STCON", ""]

    lignes.append("10.5 accord des trois methodes sur %d graphes de 7 sommets (graine %d)" % (NB_GRAPHES, GRAINE))
    accords = 0
    oui = 0
    for k in range(NB_GRAPHES):
        p = rng.choice([0.1, 0.2, 0.3])
        succ = graphe_oriente_aleatoire(7, p, rng.randrange(10 ** 6))
        s = rng.randrange(7)
        t = rng.randrange(7)
        a = stcon_bfs(7, succ, s, t)
        b = stcon_toutes_branches(7, succ, s, t)[0]
        c = stcon_savitch(7, succ, s, t)
        if a == b == c:
            accords += 1
        if a:
            oui += 1
    lignes.append("graphes avec un chemin : %d, sans chemin : %d" % (oui, NB_GRAPHES - oui))
    lignes.append("les trois methodes sont d'accord : %d / %d" % (accords, NB_GRAPHES))
    lignes.append("")

    lignes.append("10.5 temps sur le graphe ou t = n - 1 n'a aucun arc entrant (s = 0)")
    for n in [6, 7, 8]:
        succ = graphe_sans_chemin(n)
        t = n - 1
        r1, t1 = chrono(lambda: stcon_bfs(n, succ, 0, t))
        (r2, essais), t2 = chrono(lambda: stcon_toutes_branches(n, succ, 0, t))
        r3, t3 = chrono(lambda: stcon_savitch(n, succ, 0, t))
        lignes.append("n = %d" % n)
        lignes.append("  bfs : %s en %.6f s" % (r1, t1))
        lignes.append("  toutes les branches : %s en %.3f s (%d branches)" % (r2, t2, essais))
        appels = compter_appels_savitch(n, succ, 0, t)
        lignes.append("  savitch : %s en %.4f s (k = %d, %d appels)" % (r3, t3, profondeur_savitch(n), appels))

    texte = "\n".join(lignes) + "\n"
    print(texte)
    chemin = os.path.join(os.path.dirname(__file__), "..", "..", "results", "exercice10.txt")
    with open(chemin, "w") as f:
        f.write(texte)


if __name__ == "__main__":
    main()
