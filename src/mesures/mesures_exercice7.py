import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from reseau import Reseau
from graphes import graphe_complet
from bully import Bully

TAILLES = [5, 10, 20]
GRAINES = [1, 2, 3]
DELAI_MAX = 10
T = 2 * DELAI_MAX


def mesurer(n, pannes, detecteur, graine):
    g = graphe_complet(n)
    ps = {pid: Bully(pid, g[pid], T) for pid in g}
    r = Reseau(ps, graine=graine, delai_max=DELAI_MAX, pannes=pannes)
    r.executer([detecteur])
    return r.messages, ps[detecteur].leader


def main():
    lignes = ["Exercice 7 - Bully sur un reseau complet",
              f"delai_max = {DELAI_MAX}, T = {T}, graines {GRAINES}",
              "les messages envoyes a un processus en panne sont comptes", "",
              "cas                         | n  | graine | messages | leader elu"]
    cas = [("panne n-1, detection par 0", lambda n: ([n - 1], 0)),
           ("panne n-1, detection par n-2", lambda n: ([n - 1], n - 2)),
           ("pannes n-1 et n-2, par 0", lambda n: ([n - 1, n - 2], 0))]
    for nom, parametres in cas:
        for n in TAILLES:
            pannes, detecteur = parametres(n)
            for graine in GRAINES:
                messages, leader = mesurer(n, pannes, detecteur, graine)
                lignes.append(f"{nom:<27} | {n:<2} | {graine:<6} | {messages:<8} | {leader}")

    texte = "\n".join(lignes)
    print(texte)
    chemin = os.path.join(os.path.dirname(__file__), "..", "..", "results", "exercice7.txt")
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(texte + "\n")


if __name__ == "__main__":
    main()
