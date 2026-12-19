import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from reseau import Reseau
from graphes import arbre_aleatoire
from vague_arbre import VagueArbre


def lancer_vague(g, graine=1):
    ps = {pid: VagueArbre(pid, g[pid]) for pid in g}
    r = Reseau(ps, graine=graine, delai_max=10)
    r.executer(list(g))
    return ps, r


def decideurs(ps):
    return [pid for pid in ps if ps[pid].decide]


class TestExercice3(unittest.TestCase):

# Exercice 3

# 3.1
    def test_ligne(self):
        # 0 - 1 - 2 - 3 : les deux feuilles envoient en premier
        g = {0: [1], 1: [0, 2], 2: [1, 3], 3: [2]}
        ps, r = lancer_vague(g)
        self.assertEqual(r.messages, 4)
        self.assertEqual(len(decideurs(ps)), 2)

    def test_chacun_envoie_une_fois(self):
        g = arbre_aleatoire(20, 3)
        ps, r = lancer_vague(g)
        for pid in ps:
            self.assertIn(ps[pid].envoye_a, g[pid])

    def test_deux_sommets(self):
        g = {0: [1], 1: [0]}
        ps, r = lancer_vague(g)
        self.assertEqual(r.messages, 2)
        self.assertEqual(decideurs(ps), [0, 1])

# 3.2
    def test_n_messages(self):
        for n in [5, 20, 100]:
            for graine in [1, 2, 3]:
                ps, r = lancer_vague(arbre_aleatoire(n, graine), graine)
                self.assertEqual(r.messages, n)

# 3.3
    def test_deux_decideurs_voisins(self):
        for graine in range(10):
            g = arbre_aleatoire(20, graine)
            ps, r = lancer_vague(g, graine)
            d = decideurs(ps)
            self.assertEqual(len(d), 2)
            self.assertIn(d[1], g[d[0]])


if __name__ == "__main__":
    unittest.main()
