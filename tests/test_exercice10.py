import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from stcon import (stcon_bfs, stcon_devine, stcon_toutes_branches, savitch,
                   stcon_savitch, graphe_oriente_aleatoire, graphe_sans_chemin)

CHEMIN = [[1], [2], [3], []]


class TestExercice10(unittest.TestCase):

    # 10.1

    def test_bfs_chemin(self):
        self.assertTrue(stcon_bfs(4, CHEMIN, 0, 3))
        self.assertTrue(stcon_bfs(4, CHEMIN, 2, 2))

    def test_bfs_sens_des_arcs(self):
        # le graphe est orienté : on ne peut pas revenir en arrière
        self.assertFalse(stcon_bfs(4, CHEMIN, 3, 0))

    def test_bfs_cycle(self):
        succ = [[1], [2], [0], []]
        self.assertFalse(stcon_bfs(4, succ, 0, 3))

    # 10.2

    def test_devine_bonne_branche(self):
        self.assertTrue(stcon_devine(4, CHEMIN, 0, 3, lambda courant, etape: 0))

    def test_devine_mauvaise_branche(self):
        # 0 -> 1 -> 3 existe, mais la branche qui choisit 2 ne trouve pas t
        succ = [[1], [2, 3], [2], []]
        self.assertTrue(stcon_devine(4, succ, 0, 3, lambda courant, etape: 1 if courant == 1 else 0))
        self.assertFalse(stcon_devine(4, succ, 0, 3, lambda courant, etape: 0))

    def test_devine_choix_impossible(self):
        self.assertFalse(stcon_devine(4, CHEMIN, 0, 3, lambda courant, etape: 5))

    # 10.3

    def test_toutes_branches(self):
        succ = [[1], [2, 3], [2], []]
        self.assertTrue(stcon_toutes_branches(4, succ, 0, 3)[0])
        self.assertFalse(stcon_toutes_branches(4, succ, 3, 0)[0])

    def test_nombre_de_branches(self):
        # pas de chemin : on essaie toutes les suites, soit d^n
        trouve, essais = stcon_toutes_branches(5, graphe_sans_chemin(5), 0, 4)
        self.assertFalse(trouve)
        self.assertEqual(essais, 3 ** 5)

    # 10.4

    def test_savitch_longueur(self):
        # le chemin 0 -> 3 a 3 arcs : il faut 2^k >= 3, donc k = 2
        self.assertFalse(savitch(4, CHEMIN, 0, 3, 1))
        self.assertTrue(savitch(4, CHEMIN, 0, 3, 2))

    def test_savitch_k_0(self):
        self.assertTrue(savitch(4, CHEMIN, 0, 0, 0))
        self.assertTrue(savitch(4, CHEMIN, 0, 1, 0))
        self.assertFalse(savitch(4, CHEMIN, 0, 2, 0))

    # 10.5

    def test_accord_trois_methodes(self):
        for graine in range(20):
            succ = graphe_oriente_aleatoire(5, 0.3, graine)
            for t in range(5):
                attendu = stcon_bfs(5, succ, 0, t)
                self.assertEqual(stcon_toutes_branches(5, succ, 0, t)[0], attendu)
                self.assertEqual(stcon_savitch(5, succ, 0, t), attendu)

    def test_graphe_sans_chemin(self):
        succ = graphe_sans_chemin(6)
        self.assertFalse(stcon_bfs(6, succ, 0, 5))
        self.assertFalse(stcon_savitch(6, succ, 0, 5))
        self.assertTrue(stcon_bfs(6, succ, 0, 4))


if __name__ == "__main__":
    unittest.main()
