import random
from itertools import combinations


def est_couverture(aretes, sommets):
    for u, v in aretes:
        if u not in sommets and v not in sommets:
            return False
    return True


def est_clique(aretes, sommets):
    ensemble = set(aretes)
    for u, v in combinations(sorted(sommets), 2):
        if (u, v) not in ensemble and (v, u) not in ensemble:
            return False
    return True


def complementaire(n, aretes):
    ensemble = set(aretes)
    resultat = []
    for u, v in combinations(range(n), 2):
        if (u, v) not in ensemble and (v, u) not in ensemble:
            resultat.append((u, v))
    return resultat


def reduction_clique_vc(n, aretes, k):
    return n, complementaire(n, aretes), n - k


def a_une_clique(n, aretes, k):
    if k < 0 or k > n:
        return False
    for sommets in combinations(range(n), k):
        if est_clique(aretes, sommets):
            return True
    return False


def a_une_couverture(n, aretes, k):
    if k < 0 or k > n:
        return False
    for sommets in combinations(range(n), k):
        if est_couverture(aretes, set(sommets)):
            return True
    return False


def aretes_aleatoires(n, p, graine):
    rng = random.Random(graine)
    return [(u, v) for u, v in combinations(range(n), 2) if rng.random() < p]
