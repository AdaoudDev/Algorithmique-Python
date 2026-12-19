import random


def anneau_oriente(n):
    g = {}
    for i in range(n):
        g[i] = [(i + 1) % n]
    return g


def anneau_bidirectionnel(n):
    g = {}
    for i in range(n):
        suivant = (i + 1) % n
        precedent = (i - 1) % n
        if suivant == precedent:
            g[i] = [suivant]
        else:
            g[i] = [suivant, precedent]
    return g


def graphe_complet(n):
    g = {}
    for i in range(n):
        g[i] = [j for j in range(n) if j != i]
    return g


def ligne(n):
    g = {}
    for i in range(n):
        g[i] = [j for j in (i - 1, i + 1) if 0 <= j < n]
    return g


def arbre_aleatoire(n, graine):
    rng = random.Random(graine)
    g = {i: [] for i in range(n)}
    for i in range(1, n):
        j = rng.randrange(i)
        g[i].append(j)
        g[j].append(i)
    for i in g:
        g[i].sort()
    return g


def graphe_connexe_aleatoire(n, m, graine):
    if m < n - 1 or m > n * (n - 1) // 2:
        raise ValueError(f"impossible : {m} arêtes pour {n} sommets connexes")

    rng = random.Random(graine)
    g = arbre_aleatoire(n, rng.randrange(10**9))

    manquantes = []
    for i in range(n):
        for j in range(i + 1, n):
            if j not in g[i]:
                manquantes.append((i, j))

    for i, j in rng.sample(manquantes, m - (n - 1)):
        g[i].append(j)
        g[j].append(i)
    for i in g:
        g[i].sort()
    return g


def est_arbre_couvrant(g, racine, peres):
    if peres.get(racine) is not None:
        return False
    for p in g:
        if p == racine:
            continue
        if peres.get(p) not in g[p]:
            return False
        vus = set()
        courant = p
        while courant != racine:
            if courant in vus:
                return False
            vus.add(courant)
            courant = peres[courant]
    return True
