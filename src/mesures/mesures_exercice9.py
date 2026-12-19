import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from espace_log import est_palindrome_logspace, bits_de_travail, bits_par_indice

GRAINE = 1
NB_MOTS = 10000


def main():
    rng = random.Random(GRAINE)
    lignes = ["Exercice 9 : palindrome en espace logarithmique", ""]

    lignes.append("9.1 comparaison avec mot == mot[::-1] (graine %d)" % GRAINE)
    accords = 0
    palindromes = 0
    for k in range(NB_MOTS):
        n = rng.randint(0, 12)
        if k % 2 == 0:
            mot = "".join(rng.choice("ab") for _ in range(n))
        else:
            moitie = "".join(rng.choice("ab") for _ in range(n // 2))
            mot = moitie + rng.choice(["", "a", "b"]) + moitie[::-1]
        a = est_palindrome_logspace(mot)
        b = mot == mot[::-1]
        if a == b:
            accords += 1
        if b:
            palindromes += 1
    lignes.append("mots testes : %d (dont %d palindromes)" % (NB_MOTS, palindromes))
    lignes.append("memes reponses : %d / %d" % (accords, NB_MOTS))
    lignes.append("")

    lignes.append("9.2 bits de travail pour les deux indices")
    for n in [10, 1000, 10 ** 6]:
        lignes.append("n = %d : %d bits par indice, %d bits au total" % (n, bits_par_indice(n), bits_de_travail(n)))

    texte = "\n".join(lignes) + "\n"
    print(texte)
    chemin = os.path.join(os.path.dirname(__file__), "..", "..", "results", "exercice9.txt")
    with open(chemin, "w") as f:
        f.write(texte)


if __name__ == "__main__":
    main()
