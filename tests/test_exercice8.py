import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from reseau import Reseau
from processus import Processus
from graphes import graphe_complet, ligne
from echo_extinction import EchoExtinction


def gauche_rapide(src, dst):
    return 1 if dst < src else 1000


def lancer(g, initiateurs, graine=1, delai=None):
    ps = {pid: EchoExtinction(pid, g[pid]) for pid in g}
    r = Reseau(ps, graine=graine, delai_max=10, delai=delai)
    r.executer(initiateurs)
    return ps, r


def nb_aretes(g):
    return sum(len(v) for v in g.values()) // 2


class TestExercice8(unittest.TestCase):

# Exercice 8

# 8.1
    def test_le_max_est_leader(self):
        g = graphe_complet(10)
        ps, r = lancer(g, list(g))
        self.assertTrue(ps[9].decide)
        for pid in range(9):
            self.assertFalse(ps[pid].decide)

    def test_tout_le_monde_dans_la_vague_max(self):
        g = ligne(15)
        ps, r = lancer(g, list(g), graine=4)
        for p in ps.values():
            self.assertEqual(p.vague, 14)

    def test_vague_isolee(self):
        # un seul initiateur : c'est un écho normal, 2|E| messages
        g = graphe_complet(10)
        ps, r = lancer(g, [3])
        self.assertTrue(ps[3].decide)
        self.assertEqual(r.messages, 2 * nb_aretes(g))

# 8.2
    def test_complet_au_moins_2E(self):
        for n in [10, 20, 40]:
            g = graphe_complet(n)
            ps, r = lancer(g, list(g))
            self.assertGreaterEqual(r.messages, 2 * nb_aretes(g))

# 8.3
    def test_parametre_delai(self):
        recus = []

        class Note(Processus):
            def au_demarrage(self):
                for v in self.voisins:
                    self.envoyer(v, "x")

            def a_la_reception(self, source, contenu):
                recus.append((self.reseau.temps, source, self.pid))

        ps = {0: Note(0, [1]), 1: Note(1, [0])}
        Reseau(ps, graine=1, delai_max=10, delai=gauche_rapide).executer([0, 1])
        self.assertEqual(sorted(recus), [(1, 1, 0), (1000, 0, 1)])

    def test_ligne_pire_cas(self):
        for n in [10, 20]:
            g = ligne(n)
            ps, r = lancer(g, list(g), delai=gauche_rapide)
            self.assertTrue(ps[n - 1].decide)
            self.assertGreater(r.messages, 2 * nb_aretes(g))


if __name__ == "__main__":
    unittest.main()
