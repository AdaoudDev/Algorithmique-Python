import os
import random
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from deux_sat import noeud, graphe_implication, composantes_fortement_connexes, deux_sat
from sat import verifier_sat, sat_exhaustif, formule_aleatoire


class TestExercice13(unittest.TestCase):

    # 13.1

    def test_arcs_d_une_clause(self):
        # (x1 ou x2) donne non x1 -> x2 et non x2 -> x1
        g = graphe_implication([[1, 2]], 2)
        self.assertEqual(g[noeud(-1)], [noeud(2)])
        self.assertEqual(g[noeud(-2)], [noeud(1)])
        self.assertEqual(g[noeud(1)], [])
        self.assertEqual(g[noeud(2)], [])

    def test_clause_unitaire(self):
        # (x1) se lit (x1 ou x1) : non x1 -> x1
        g = graphe_implication([[1]], 1)
        self.assertEqual(g[noeud(-1)], [noeud(1)])

    # 13.2

    def test_cfc_cycle(self):
        g = [[1], [2], [0], [0]]
        comp = composantes_fortement_connexes(g)
        self.assertEqual(comp[0], comp[1])
        self.assertEqual(comp[1], comp[2])
        self.assertNotEqual(comp[3], comp[0])

    def test_cfc_ligne(self):
        # 0 -> 1 -> 2 : trois composantes, numérotées dans l'ordre topologique
        comp = composantes_fortement_connexes([[1], [2], []])
        self.assertLess(comp[0], comp[1])
        self.assertLess(comp[1], comp[2])

    def test_cfc_grand_chemin(self):
        # version itérative : pas de RecursionError
        n = 50000
        g = [[i + 1] for i in range(n - 1)] + [[]]
        comp = composantes_fortement_connexes(g)
        self.assertEqual(len(set(comp)), n)

    def test_deux_sat_satisfiable(self):
        formule = [[1, 2], [-1, 2], [-2, 3]]
        affectation = deux_sat(formule, 3)
        self.assertIsNotNone(affectation)
        self.assertTrue(verifier_sat(formule, affectation))

    def test_deux_sat_insatisfiable(self):
        formule = [[1, 2], [1, -2], [-1, 2], [-1, -2]]
        self.assertIsNone(deux_sat(formule, 2))

    def test_deux_sat_x_et_non_x(self):
        self.assertIsNone(deux_sat([[1], [-1]], 1))

    # 13.3

    def test_accord_avec_exhaustif(self):
        rng = random.Random(1)
        for graine in range(100):
            n = rng.randint(2, 7)
            formule = formule_aleatoire(n, rng.randint(1, 3 * n), 2, graine)
            affectation = deux_sat(formule, n)
            attendu, _ = sat_exhaustif(formule, n)
            self.assertEqual(affectation is None, attendu is None)
            if affectation is not None:
                self.assertTrue(verifier_sat(formule, affectation))


if __name__ == "__main__":
    unittest.main()
