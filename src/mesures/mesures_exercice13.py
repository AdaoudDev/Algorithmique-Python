import os
import random
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from deux_sat import deux_sat
from sat import verifier_sat, sat_exhaustif, formule_aleatoire

GRAINE = 1
NB_FORMULES = 300


def main():
    rng = random.Random(GRAINE)
    lignes = ["Exercice 13 : 2-SAT", ""]

    lignes.append("13.3 accord avec sat_exhaustif sur %d formules 2-CNF aleatoires (graine %d)" % (NB_FORMULES, GRAINE))
    lignes.append("nb_vars entre 2 et 10, nb_clauses entre 1 et 3 x nb_vars")
    accords = 0
    satisfiables = 0
    affectations_ok = 0
    for _ in range(NB_FORMULES):
        n = rng.randint(2, 10)
        formule = formule_aleatoire(n, rng.randint(1, 3 * n), 2, rng.randrange(10 ** 6))
        affectation = deux_sat(formule, n)
        attendu, _ = sat_exhaustif(formule, n)
        if (affectation is None) == (attendu is None):
            accords += 1
        if affectation is not None:
            satisfiables += 1
            if verifier_sat(formule, affectation):
                affectations_ok += 1
    lignes.append("satisfiables : %d, insatisfiables : %d" % (satisfiables, NB_FORMULES - satisfiables))
    lignes.append("meme reponse que sat_exhaustif : %d / %d" % (accords, NB_FORMULES))
    lignes.append("affectations renvoyees correctes (verifier_sat) : %d / %d" % (affectations_ok, satisfiables))
    lignes.append("")

    lignes.append("13.4 deux_sat sur 100000 variables (graine %d)" % GRAINE)
    for nb_clauses in [50000, 200000]:
        formule = formule_aleatoire(100000, nb_clauses, 2, GRAINE)
        debut = time.perf_counter()
        affectation = deux_sat(formule, 100000)
        duree = time.perf_counter() - debut
        if affectation is None:
            resultat = "insatisfiable"
        else:
            resultat = "satisfiable, affectation correcte : %s" % verifier_sat(formule, affectation)
        lignes.append("%d clauses : %s, %.3f s" % (nb_clauses, resultat, duree))

    texte = "\n".join(lignes) + "\n"
    print(texte)
    chemin = os.path.join(os.path.dirname(__file__), "..", "..", "results", "exercice13.txt")
    with open(chemin, "w") as f:
        f.write(texte)


if __name__ == "__main__":
    main()
