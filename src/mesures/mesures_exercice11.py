import os
import random
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from sat import verifier_sat, sat_exhaustif, formule_aleatoire, formule_insatisfiable

GRAINE = 1
REPETITIONS = 10000


def main():
    lignes = ["Exercice 11 : SAT", ""]

    lignes.append("11.3 verification d'une affectation : 20 variables, 85 clauses (graine %d)" % GRAINE)
    formule = formule_aleatoire(20, 85, 3, GRAINE)
    rng = random.Random(GRAINE)
    au_hasard = [None] + [rng.random() < 0.5 for _ in range(20)]
    certificat, _ = sat_exhaustif(formule, 20)
    for nom, affectation in [("affectation au hasard", au_hasard), ("affectation satisfaisante (on lit les 85 clauses)", certificat)]:
        debut = time.perf_counter()
        for _ in range(REPETITIONS):
            verifier_sat(formule, affectation)
        duree = (time.perf_counter() - debut) / REPETITIONS
        lignes.append("%s : %s, %.2f microsecondes (moyenne sur %d)" % (nom, verifier_sat(formule, affectation), duree * 1e6, REPETITIONS))
    lignes.append("")

    lignes.append("11.3 resolution exhaustive d'une formule insatisfiable (graine %d)" % GRAINE)
    lignes.append("formule : 4n clauses aleatoires a 3 litteraux + les 8 clauses sur x1, x2, x3")
    par_affectation = 0
    for n in [12, 16, 20]:
        f = formule_insatisfiable(n, GRAINE)
        debut = time.perf_counter()
        resultat, essais = sat_exhaustif(f, n)
        duree = time.perf_counter() - debut
        par_affectation = duree / essais
        lignes.append("n = %d : %s, %d affectations essayees, %.3f s, %.2f microsecondes par affectation"
                      % (n, resultat, essais, duree, par_affectation * 1e6))
    estimation = par_affectation * 2 ** 40
    lignes.append("")
    lignes.append("estimation pour 40 variables : 2^40 x %.2f microsecondes = %.0f s, soit environ %.0f jours"
                  % (par_affectation * 1e6, estimation, estimation / 86400))

    texte = "\n".join(lignes) + "\n"
    print(texte)
    chemin = os.path.join(os.path.dirname(__file__), "..", "..", "results", "exercice11.txt")
    with open(chemin, "w") as f:
        f.write(texte)


if __name__ == "__main__":
    main()
