import os
import random
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from espace_log import est_palindrome_logspace, bits_de_travail


class TestExercice9(unittest.TestCase):

    # 9.1

    def test_exemples(self):
        self.assertTrue(est_palindrome_logspace("kayak"))
        self.assertTrue(est_palindrome_logspace("abba"))
        self.assertFalse(est_palindrome_logspace("abca"))
        self.assertFalse(est_palindrome_logspace("ab"))

    def test_mot_vide_et_une_lettre(self):
        self.assertTrue(est_palindrome_logspace(""))
        self.assertTrue(est_palindrome_logspace("a"))

    def test_mots_aleatoires(self):
        # même réponse que mot == mot[::-1] sur 1000 mots courts
        rng = random.Random(1)
        for _ in range(1000):
            n = rng.randint(0, 8)
            mot = "".join(rng.choice("ab") for _ in range(n))
            self.assertEqual(est_palindrome_logspace(mot), mot == mot[::-1])

    def test_palindromes_aleatoires(self):
        rng = random.Random(2)
        for _ in range(100):
            moitie = "".join(rng.choice("abc") for _ in range(rng.randint(0, 20)))
            milieu = rng.choice(["", "a", "b"])
            mot = moitie + milieu + moitie[::-1]
            self.assertTrue(est_palindrome_logspace(mot))

    # 9.2

    def test_bits_de_travail(self):
        self.assertEqual(bits_de_travail(10), 8)
        self.assertEqual(bits_de_travail(1000), 20)
        self.assertEqual(bits_de_travail(10 ** 6), 40)

    def test_bits_puissance_de_2(self):
        # n = 16 : les indices vont de 0 à 15, donc 4 bits chacun
        self.assertEqual(bits_de_travail(16), 8)
        self.assertEqual(bits_de_travail(17), 10)


if __name__ == "__main__":
    unittest.main()
