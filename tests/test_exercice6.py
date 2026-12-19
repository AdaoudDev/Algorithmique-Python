import os
import random
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from reseau import Reseau
from graphes import anneau_oriente
from chang_roberts import ChangRoberts


def lancer_election(idents, graine=1, initiateurs=None):
    n = len(idents)
    g = anneau_oriente(n)
    ps = {pid: ChangRoberts(pid, g[pid], idents[pid]) for pid in g}
    r = Reseau(ps, graine=graine, delai_max=10)
    r.executer(list(range(n)) if initiateurs is None else initiateurs)
    election = sum(p.messages_election for p in ps.values())
    return ps, r, election


class TestExercice6(unittest.TestCase):

# Exercice 6

# 6.1
    def test_le_max_est_elu(self):
        idents = [3, 7, 1, 9, 4]
        ps, r, election = lancer_election(idents)
        for p in ps.values():
            self.assertEqual(p.leader, 9)
            self.assertTrue(p.decide)

    def test_annonce_n_messages(self):
        idents = list(range(10))
        random.Random(1).shuffle(idents)
        ps, r, election = lancer_election(idents)
        self.assertEqual(r.messages - election, 10)

    def test_un_seul_initiateur(self):
        idents = [5, 2, 8, 6, 1, 3]
        ps, r, election = lancer_election(idents, initiateurs=[4])
        for p in ps.values():
            self.assertEqual(p.leader, 8)

# 6.2
    def test_croissant(self):
        for n in [10, 50, 100]:
            ps, r, election = lancer_election(list(range(n)))
            self.assertEqual(election, 2 * n - 1)

    def test_decroissant(self):
        for n in [10, 50, 100]:
            ps, r, election = lancer_election(list(range(n - 1, -1, -1)))
            self.assertEqual(election, n * (n + 1) // 2)

    def test_permutation_entre_les_deux(self):
        for graine in range(20):
            idents = list(range(30))
            random.Random(graine).shuffle(idents)
            ps, r, election = lancer_election(idents, graine)
            self.assertGreaterEqual(election, 2 * 30 - 1)
            self.assertLessEqual(election, 30 * 31 // 2)


if __name__ == "__main__":
    unittest.main()
