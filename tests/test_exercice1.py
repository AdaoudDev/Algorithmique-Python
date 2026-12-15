import os
import random
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from processus import Processus
from reseau import Reseau


# Processus qui envoie "ping" à ses voisins au démarrage
# et qui garde la liste des messages reçus
class Ping(Processus):
    def __init__(self, pid, voisins):
        super().__init__(pid, voisins)
        self.recus = []

    def au_demarrage(self):
        for v in self.voisins:
            self.envoyer(v, "ping")

    def a_la_reception(self, source, contenu):
        self.recus.append((self.reseau.temps, source, contenu))


class TestExercice1(unittest.TestCase):

# Exercice 1 

# 1.1
    def test_creation(self):
        p = Processus(3, [1, 2])
        self.assertEqual(p.pid, 3)
        self.assertEqual(p.voisins, [1, 2])

    def test_envoyer_non_voisin(self):
        p = Processus(0, [1, 2])
        with self.assertRaises(ValueError):
            p.envoyer(5, "bonjour")

# 1.2
    def test_un_message(self):
        a = Ping(0, [1])
        b = Ping(1, [0])
        r = Reseau({0: a, 1: b}, graine=1, delai_max=5)
        r.executer([0])

        self.assertEqual(r.messages, 1)
        self.assertEqual(len(b.recus), 1)
        temps, source, contenu = b.recus[0]
        self.assertEqual(source, 0)
        self.assertEqual(contenu, "ping")
        self.assertTrue(1 <= temps <= 5)

    def test_graphe_complet(self):
        # tout le monde envoie à tout le monde : n * (n - 1) messages
        n = random.Random(0).randint(3, 10)
        ps = {}
        for i in range(n):
            ps[i] = Ping(i, [j for j in range(n) if j != i])
        r = Reseau(ps, graine=0, delai_max=10)
        r.executer(range(n))

        self.assertEqual(r.messages, n * (n - 1))
        for p in ps.values():
            self.assertEqual(len(p.recus), n - 1)

    def test_minuterie(self):
        class Reveil(Processus):
            def au_demarrage(self):
                self.armer_minuterie(5, "debout")

            def a_la_minuterie(self, etiquette):
                self.decider(etiquette)

        p = Reveil(0, [])
        Reseau({0: p}, graine=1, delai_max=5).executer([0])

        self.assertTrue(p.decide)
        self.assertEqual(p.decision, "debout")
        self.assertEqual(p.instant_decision, 5)

    def test_meme_graine(self):
        resultats = []
        for _ in range(2):
            ps = {i: Ping(i, [j for j in range(4) if j != i]) for i in range(4)}
            Reseau(ps, graine=3, delai_max=10).executer(range(4))
            resultats.append([p.recus for p in ps.values()])

        self.assertEqual(resultats[0], resultats[1])

# 1.3
    def test_fifo_20_messages(self):
        # 0 envoie 20 messages numérotés à 1 : ils doivent arriver dans l'ordre
        class Emetteur(Processus):
            def au_demarrage(self):
                for i in range(20):
                    self.envoyer(1, i)

        for graine in range(10):
            a = Emetteur(0, [1])
            b = Ping(1, [0])
            Reseau({0: a, 1: b}, graine=graine, delai_max=10).executer([0])

            contenus = [contenu for temps, source, contenu in b.recus]
            self.assertEqual(contenus, list(range(20)))

# 1.4
    def test_lamport_reception(self):
        p = Processus(0, [1])
        p.horloge = 10
        p.recevoir(1, "x", 3)    # estampille plus petite : 10 + 1
        self.assertEqual(p.horloge, 11)
        p.recevoir(1, "x", 20)   # estampille plus grande : 20 + 1
        self.assertEqual(p.horloge, 21)

    def test_lamport_chaine_causale(self):
        # un jeton passe de 0 à 9 sur une ligne ; on note l'horloge
        # à chaque événement de la chaîne (envoi, réception, décision)
        chaine = []

        class Jeton(Processus):
            def au_demarrage(self):
                self.envoyer(self.pid + 1, "jeton")
                chaine.append(self.horloge)

            def a_la_reception(self, source, contenu):
                chaine.append(self.horloge)
                if self.pid < 9:
                    self.envoyer(self.pid + 1, "jeton")
                    chaine.append(self.horloge)
                else:
                    self.decider("fin")
                    chaine.append(self.horloge)

        ps = {}
        for i in range(10):
            ps[i] = Jeton(i, [i + 1] if i < 9 else [])
        Reseau(ps, graine=1, delai_max=10).executer([0])

        for k in range(len(chaine) - 1):
            self.assertLess(chaine[k], chaine[k + 1])
        self.assertEqual(ps[9].horloge_decision, chaine[-1])

# 1.5
    def test_panne_ne_demarre_pas(self):
        a = Ping(0, [1])
        b = Ping(1, [0])
        r = Reseau({0: a, 1: b}, graine=1, delai_max=5, pannes={0})
        r.executer([0])
        self.assertEqual(r.messages, 0)

    def test_panne_perd_les_messages(self):
        a = Ping(0, [1, 2])
        b = Ping(1, [0])
        c = Ping(2, [0])
        r = Reseau({0: a, 1: b, 2: c}, graine=1, delai_max=5, pannes={2})
        r.executer([0])
        self.assertEqual(r.messages, 2)
        self.assertEqual(len(b.recus), 1)
        self.assertEqual(c.recus, [])


if __name__ == "__main__":
    unittest.main()
