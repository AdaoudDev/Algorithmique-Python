import math
import os
import random
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from reseau import Reseau
from graphes import anneau_bidirectionnel
from hirschberg_sinclair import HirschbergSinclair


def lancer_hs(idents, graine=1):
    n = len(idents)
    g = anneau_bidirectionnel(n)
    ps = {pid: HirschbergSinclair(pid, g[pid], idents[pid]) for pid in g}
    r = Reseau(ps, graine=graine, delai_max=10)
    r.executer(list(range(n)))
    return ps, r


def permutation(n, graine):
    idents = list(range(n))
    random.Random(graine).shuffle(idents)
    return idents


class TestBonus(unittest.TestCase):

# Bonus

    def test_le_max_est_elu(self):
        idents = [3, 7, 1, 9, 4, 0, 8, 2]
        ps, r = lancer_hs(idents)
        elus = [p.ident for p in ps.values() if p.decide]
        self.assertEqual(elus, [9])

    def test_permutations(self):
        for graine in range(10):
            idents = permutation(16, graine)
            ps, r = lancer_hs(idents, graine)
            elus = [p.ident for p in ps.values() if p.decide]
            self.assertEqual(elus, [15])

    def test_sous_la_borne(self):
        for n in [16, 64, 256]:
            ps, r = lancer_hs(permutation(n, 1))
            self.assertLessEqual(r.messages, 8 * n * math.log2(n))

    def test_n_pas_puissance_de_2(self):
        ps, r = lancer_hs(permutation(13, 2))
        elus = [p.ident for p in ps.values() if p.decide]
        self.assertEqual(elus, [12])


if __name__ == "__main__":
    unittest.main()
