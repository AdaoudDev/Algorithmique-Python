import random
from collections import deque
from itertools import product


def stcon_bfs(n, succ, s, t):
    vu = [False] * n
    vu[s] = True
    file = deque([s])
    while file:
        u = file.popleft()
        if u == t:
            return True
        for v in succ[u]:
            if not vu[v]:
                vu[v] = True
                file.append(v)
    return False


def stcon_devine(n, succ, s, t, choix):
    courant = s
    for etape in range(n):
        if courant == t:
            return True
        i = choix(courant, etape)
        if i < 0 or i >= len(succ[courant]):
            return False
        courant = succ[courant][i]
    return courant == t


def degre_max(n, succ):
    return max([len(succ[u]) for u in range(n)] + [1])


def stcon_toutes_branches(n, succ, s, t):
    essais = 0
    for suite in product(range(degre_max(n, succ)), repeat=n):
        essais += 1
        if stcon_devine(n, succ, s, t, lambda courant, etape: suite[etape]):
            return True, essais
    return False, essais


def savitch(n, succ, u, v, k):
    if k == 0:
        return u == v or v in succ[u]
    for w in range(n):
        if savitch(n, succ, u, w, k - 1) and savitch(n, succ, w, v, k - 1):
            return True
    return False


def profondeur_savitch(n):
    return max(0, (n - 1).bit_length())


def stcon_savitch(n, succ, s, t):
    return savitch(n, succ, s, t, profondeur_savitch(n))


def graphe_oriente_aleatoire(n, p, graine):
    rng = random.Random(graine)
    succ = []
    for u in range(n):
        succ.append([v for v in range(n) if v != u and rng.random() < p])
    return succ


def graphe_sans_chemin(n):
    succ = []
    for u in range(n - 1):
        succ.append([v for v in range(n - 1) if v != u])
    succ.append([])
    return succ
