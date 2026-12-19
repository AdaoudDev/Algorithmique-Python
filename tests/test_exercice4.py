import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from reseau import Reseau
from graphes import graphe_connexe_aleatoire, est_arbre_couvrant
from echo import Echo


def lancer_echo(g, graine=1, initiateur=0):
    ps = {pid: Echo(pid, g[pid]) for pid in g}
    r = Reseau(ps, graine=graine, delai_max=10)
    r.executer([initiateur])
    return ps, r


def peres(ps):
    return {pid: ps[pid].pere for pid in ps}


def nb_aretes(g):
    return sum(len(v) for v in g.values()) // 2


class TestExercice4(unittest.TestCase):

# Exercice 4

# 4.1
    def test_seul_initiateur_decide(self):
        g = graphe_connexe_aleatoire(10, 15, 1)
        ps, r = lancer_echo(g)
        self.assertTrue(ps[0].decide)
        for pid in range(1, 10):
            self.assertFalse(ps[pid].decide)

    def test_triangle(self):
        g = {0: [1, 2], 1: [0, 2], 2: [0, 1]}
        ps, r = lancer_echo(g)
        self.assertTrue(ps[0].decide)
        self.assertEqual(r.messages, 6)

    def test_autre_initiateur(self):
        g = graphe_connexe_aleatoire(20, 40, 2)
        ps, r = lancer_echo(g, initiateur=7)
        self.assertTrue(ps[7].decide)
        self.assertIsNone(ps[7].pere)

# 4.2
    def test_arbre_couvrant(self):
        for graine in range(10):
            g = graphe_connexe_aleatoire(30, 60, graine)
            ps, r = lancer_echo(g, graine)
            self.assertTrue(est_arbre_couvrant(g, 0, peres(ps)))

    def test_pas_arbre_couvrant(self):
        # cas 1 : 1 et 2 sont pères l'un de l'autre, cas 2 : le père de 2 n'est pas son voisin
        g = {0: [1, 2], 1: [0, 2], 2: [0, 1]}
        self.assertFalse(est_arbre_couvrant(g, 0, {0: None, 1: 2, 2: 1}))
        self.assertFalse(est_arbre_couvrant(g, 0, {0: None, 1: 0, 2: 3}))
        self.assertTrue(est_arbre_couvrant(g, 0, {0: None, 1: 0, 2: 1}))

# 4.3
    def test_2E_messages(self):
        for n, m in [(10, 15), (50, 120), (100, 300)]:
            g = graphe_connexe_aleatoire(n, m, 1)
            ps, r = lancer_echo(g)
            self.assertEqual(r.messages, 2 * nb_aretes(g))

# 4.5
    def test_horloge_plus_petite(self):
        g = graphe_connexe_aleatoire(50, 120, 1)
        ps, r = lancer_echo(g)
        self.assertLess(ps[0].horloge_decision, r.messages)


if __name__ == "__main__":
    unittest.main()
