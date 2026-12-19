def est_palindrome_logspace(mot):
    i = 0
    j = len(mot) - 1
    while i < j:
        if mot[i] != mot[j]:
            return False
        i += 1
        j -= 1
    return True


def bits_par_indice(n):
    return max(1, (n - 1).bit_length())


def bits_de_travail(n):
    return 2 * bits_par_indice(n)
