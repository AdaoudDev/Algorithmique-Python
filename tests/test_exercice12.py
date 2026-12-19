import os
import random
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from clique_vc import (est_couverture, est_clique, complementaire, reduction_clique_vc,
                       a_une_clique, a_une_couverture, aretes_aleatoires)

TRIANGLE_PLUS_UN = [(0, 1), (0, 2), (1, 2), (2, 3)]


class TestExercice12(unittest.TestCase):

    # 12.1

    def test_couverture(self):
        self.assertTrue(est_couverture(TRIANGLE_PLUS_UN, {0, 2}))
        self.assertTrue(est_couverture(TRIANGLE_PLUS_UN, {1, 2}))
        self.assertFalse(est_couverture(TRIANGLE_PLUS_UN, {0, 1}))

    def test_couverture_sans_arete(self):
        self.assertTrue(est_couverture([], set()))

    # 12.2

    def test_clique_et_couverture_du_complementaire(self):
        # C est une clique de G si et seulement si V \ C couvre le complémentaire
        rng = random.Random(1)
        for graine in range(30):
            n = rng.randint(2, 6)
            aretes = aretes_aleatoires(n, 0.5, graine)
            comp = complementaire(n, aretes)
            for taille in range(n + 1):
                for _ in range(5):
                    c = set(rng.sample(range(n), taille))
                    reste = set(range(n)) - c
                    self.assertEqual(est_clique(aretes, c), est_couverture(comp, reste))

    # 12.3

    def test_complementaire(self):
        self.assertEqual(complementaire(4, TRIANGLE_PLUS_UN), [(0, 3), (1, 3)])
        self.assertEqual(complementaire(3, []), [(0, 1), (0, 2), (1, 2)])

    def test_reduction(self):
        n, comp, k2 = reduction_clique_vc(4, TRIANGLE_PLUS_UN, 3)
        self.assertEqual(n, 4)
        self.assertEqual(comp, [(0, 3), (1, 3)])
        self.assertEqual(k2, 1)

    # 12.4

    def test_a_une_clique(self):
        self.assertTrue(a_une_clique(4, TRIANGLE_PLUS_UN, 3))
        self.assertFalse(a_une_clique(4, TRIANGLE_PLUS_UN, 4))
        self.assertFalse(a_une_clique(4, TRIANGLE_PLUS_UN, 5))

    def test_a_une_couverture(self):
        self.assertTrue(a_une_couverture(4, TRIANGLE_PLUS_UN, 2))
        self.assertFalse(a_une_couverture(4, TRIANGLE_PLUS_UN, 1))

    def test_equivalence(self):
        rng = random.Random(2)
        for graine in range(100):
            n = rng.randint(1, 6)
            k = rng.randint(0, n)
            aretes = aretes_aleatoires(n, rng.random(), graine)
            self.assertEqual(a_une_clique(n, aretes, k),
                             a_une_couverture(*reduction_clique_vc(n, aretes, k)))


if __name__ == "__main__":
    unittest.main()
