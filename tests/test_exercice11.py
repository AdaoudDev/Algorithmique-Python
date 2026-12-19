import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from sat import verifier_sat, sat_exhaustif, formule_aleatoire, formule_insatisfiable


class TestExercice11(unittest.TestCase):

    # 11.1

    def test_verifier_vrai(self):
        # (x1 ou non x2) et (x2 ou x3)
        formule = [[1, -2], [2, 3]]
        self.assertTrue(verifier_sat(formule, [None, True, True, False]))
        self.assertTrue(verifier_sat(formule, [None, False, False, True]))

    def test_verifier_faux(self):
        formule = [[1, -2], [2, 3]]
        self.assertFalse(verifier_sat(formule, [None, False, True, False]))
        self.assertFalse(verifier_sat(formule, [None, True, False, False]))

    def test_formule_vide(self):
        self.assertTrue(verifier_sat([], [None, True]))

    def test_clause_vide(self):
        self.assertFalse(verifier_sat([[]], [None, True]))

    # 11.2

    def test_exhaustif_trouve(self):
        formule = [[1, -2], [2, 3], [-1, -3]]
        affectation, essais = sat_exhaustif(formule, 3)
        self.assertIsNotNone(affectation)
        self.assertTrue(verifier_sat(formule, affectation))
        self.assertLessEqual(essais, 8)

    def test_exhaustif_insatisfiable(self):
        # x1 et non x1
        affectation, essais = sat_exhaustif([[1], [-1]], 3)
        self.assertIsNone(affectation)
        self.assertEqual(essais, 8)

    def test_formule_insatisfiable(self):
        for n in [3, 5, 8]:
            affectation, essais = sat_exhaustif(formule_insatisfiable(n, 1), n)
            self.assertIsNone(affectation)
            self.assertEqual(essais, 2 ** n)

    def test_formules_aleatoires(self):
        for graine in range(20):
            formule = formule_aleatoire(6, 20, 3, graine)
            affectation, essais = sat_exhaustif(formule, 6)
            if affectation is not None:
                self.assertTrue(verifier_sat(formule, affectation))
            else:
                self.assertEqual(essais, 2 ** 6)

    def test_formule_aleatoire_forme(self):
        formule = formule_aleatoire(20, 85, 3, 1)
        self.assertEqual(len(formule), 85)
        for clause in formule:
            self.assertEqual(len(clause), 3)
            self.assertEqual(len(set(abs(x) for x in clause)), 3)


if __name__ == "__main__":
    unittest.main()
