import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from clique_vc import reduction_clique_vc, a_une_clique, a_une_couverture, aretes_aleatoires

GRAINE = 1
NB_INSTANCES = 300


def main():
    rng = random.Random(GRAINE)
    lignes = ["Exercice 12 : reduction de CLIQUE a VERTEX COVER", ""]
    lignes.append("12.4 equivalence sur %d instances aleatoires, n entre 1 et 7 (graine %d)" % (NB_INSTANCES, GRAINE))
    lignes.append("p tire au hasard dans [0, 1], k tire au hasard entre 0 et n")

    accords = 0
    oui = 0
    par_n = {}
    for _ in range(NB_INSTANCES):
        n = rng.randint(1, 7)
        k = rng.randint(0, n)
        aretes = aretes_aleatoires(n, rng.random(), rng.randrange(10 ** 6))
        clique = a_une_clique(n, aretes, k)
        couverture = a_une_couverture(*reduction_clique_vc(n, aretes, k))
        if clique == couverture:
            accords += 1
        if clique:
            oui += 1
        par_n[n] = par_n.get(n, 0) + 1

    lignes.append("instances par n : " + ", ".join("n = %d : %d" % (n, par_n[n]) for n in sorted(par_n)))
    lignes.append("reponse oui : %d, reponse non : %d" % (oui, NB_INSTANCES - oui))
    lignes.append("CLIQUE et VERTEX COVER donnent la meme reponse : %d / %d" % (accords, NB_INSTANCES))

    texte = "\n".join(lignes) + "\n"
    print(texte)
    chemin = os.path.join(os.path.dirname(__file__), "..", "..", "results", "exercice12.txt")
    with open(chemin, "w") as f:
        f.write(texte)


if __name__ == "__main__":
    main()
