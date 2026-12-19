import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from reseau import Reseau
from graphes import graphe_complet
from bully import Bully

DELAI_MAX = 10


def lancer_bully(n, pannes, detecteur, T=2 * DELAI_MAX, graine=1):
    g = graphe_complet(n)
    ps = {pid: Bully(pid, g[pid], T) for pid in g}
    r = Reseau(ps, graine=graine, delai_max=DELAI_MAX, pannes=pannes)
    r.executer([detecteur])
    return ps, r


def vivants(ps, pannes):
    return [ps[pid] for pid in ps if pid not in pannes]


class TestExercice7(unittest.TestCase):

# Exercice 7

# 7.1
    def test_nouveau_leader(self):
        ps, r = lancer_bully(6, [5], 0)
        for p in vivants(ps, [5]):
            self.assertEqual(p.leader, 4)

    def test_un_seul_coordinateur(self):
        ps, r = lancer_bully(8, [7], 2)
        coordinateurs = [p.pid for p in vivants(ps, [7]) if p.decision == p.pid]
        self.assertEqual(coordinateurs, [6])

    def test_sans_panne(self):
        ps, r = lancer_bully(5, [], 1)
        for p in ps.values():
            self.assertEqual(p.leader, 4)

# 7.2
    def test_T_trop_petit(self):
        # avec T = 1, aucun OK n'a le temps d'arriver : plusieurs processus se croient coordinateurs
        for graine in [1, 2, 3]:
            ps, r = lancer_bully(5, [4], 0, T=1, graine=graine)
            self.assertGreater(r.messages, 5 * 4)
        ps, r = lancer_bully(5, [4], 0, T=1, graine=1)
        self.assertEqual(ps[0].leader, 2)

# 7.3
    def test_detection_par_0(self):
        for n in [5, 10, 20]:
            for graine in [1, 2, 3]:
                ps, r = lancer_bully(n, [n - 1], 0, graine=graine)
                self.assertEqual(r.messages, n * (n - 1))

    def test_detection_par_n_moins_2(self):
        for n in [5, 10, 20]:
            ps, r = lancer_bully(n, [n - 1], n - 2)
            self.assertEqual(r.messages, n)

# 7.4
    def test_deux_pannes(self):
        for n in [5, 10, 20]:
            ps, r = lancer_bully(n, [n - 1, n - 2], 0)
            for p in vivants(ps, [n - 1, n - 2]):
                self.assertEqual(p.leader, n - 3)


if __name__ == "__main__":
    unittest.main()
