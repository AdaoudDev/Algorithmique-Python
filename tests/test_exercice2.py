import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from reseau import Reseau
from graphes import anneau_oriente
from vague_anneau import VagueAnneau


def lancer_vague(n, initiateur=0, graine=1):
    g = anneau_oriente(n)
    ps = {pid: VagueAnneau(pid, g[pid]) for pid in g}
    r = Reseau(ps, graine=graine, delai_max=10)
    r.executer([initiateur])
    return ps, r


class TestExercice2(unittest.TestCase):

# Exercice 2

# 2.1
    def test_initiateur_decide(self):
        ps, r = lancer_vague(5)
        self.assertTrue(ps[0].decide)
        self.assertEqual(ps[0].decision, "jeton")

    def test_seul_initiateur_decide(self):
        ps, r = lancer_vague(5)
        for pid in range(1, 5):
            self.assertFalse(ps[pid].decide)

    def test_tout_le_monde_recoit(self):
        ps, r = lancer_vague(20)
        for p in ps.values():
            self.assertTrue(p.a_recu)

    def test_n_messages(self):
        for n in [5, 20, 100]:
            ps, r = lancer_vague(n)
            self.assertEqual(r.messages, n)

    def test_autre_initiateur(self):
        ps, r = lancer_vague(10, initiateur=4)
        self.assertTrue(ps[4].decide)
        self.assertFalse(ps[0].decide)
        self.assertEqual(r.messages, 10)


if __name__ == "__main__":
    unittest.main()
