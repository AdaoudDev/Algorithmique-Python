import os
import random
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from reseau import Reseau
from graphes import graphe_connexe_aleatoire
from pif import PIF


def lancer_pif(g, valeurs, graine=1, erreur_cours=False):
    ps = {pid: PIF(pid, g[pid], valeurs[pid], erreur_cours) for pid in g}
    r = Reseau(ps, graine=graine, delai_max=10)
    r.executer([0])
    return ps, r


def nb_aretes(g):
    return sum(len(v) for v in g.values()) // 2


class TestExercice5(unittest.TestCase):

# Exercice 5

# 5.1
    def test_ligne(self):
        g = {0: [1], 1: [0, 2], 2: [1]}
        ps, r = lancer_pif(g, [1, 2, 3])
        self.assertEqual(ps[0].decision, (6, 3))
        self.assertEqual(r.messages, 4)

    def test_seule_la_racine_decide(self):
        g = graphe_connexe_aleatoire(15, 25, 1)
        ps, r = lancer_pif(g, list(range(15)))
        self.assertTrue(ps[0].decide)
        for pid in range(1, 15):
            self.assertFalse(ps[pid].decide)

# 5.2
    def test_10_graphes(self):
        for graine in range(10):
            rng = random.Random(graine)
            n = rng.randint(5, 30)
            m = rng.randint(n - 1, 2 * n)
            g = graphe_connexe_aleatoire(n, m, graine)
            valeurs = [rng.randint(1, 100) for _ in range(n)]
            ps, r = lancer_pif(g, valeurs, graine)
            self.assertEqual(ps[0].decision, (sum(valeurs), max(valeurs)))
            self.assertEqual(r.messages, 2 * nb_aretes(g))

# 5.3
    def test_erreur_cours_contre_exemple(self):
        # 1 a 2 voisins : il n'attend qu'un message, celui de 0, et oublie la valeur de 2
        g = {0: [1], 1: [0, 2], 2: [1]}
        ps, r = lancer_pif(g, [1, 2, 3], erreur_cours=True)
        self.assertEqual(ps[0].decision, (3, 2))

    def test_sans_erreur_meme_graphe(self):
        g = {0: [1], 1: [0, 2], 2: [1]}
        ps, r = lancer_pif(g, [1, 2, 3], erreur_cours=False)
        self.assertEqual(ps[0].decision, (6, 3))


if __name__ == "__main__":
    unittest.main()
