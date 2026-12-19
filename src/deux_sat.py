def noeud(litteral):
    if litteral > 0:
        return 2 * (litteral - 1)
    return 2 * (-litteral - 1) + 1


def graphe_implication(formule, nb_vars):
    g = [[] for _ in range(2 * nb_vars)]
    for clause in formule:
        a = clause[0]
        b = clause[-1]
        g[noeud(-a)].append(noeud(b))
        if a != b:
            g[noeud(-b)].append(noeud(a))
    return g


def ordre_de_fin(g):
    vu = [False] * len(g)
    ordre = []
    for depart in range(len(g)):
        if vu[depart]:
            continue
        vu[depart] = True
        pile = [(depart, 0)]
        while pile:
            u, i = pile[-1]
            if i < len(g[u]):
                pile[-1] = (u, i + 1)
                v = g[u][i]
                if not vu[v]:
                    vu[v] = True
                    pile.append((v, 0))
            else:
                pile.pop()
                ordre.append(u)
    return ordre


def composantes_fortement_connexes(g):
    inverse = [[] for _ in range(len(g))]
    for u in range(len(g)):
        for v in g[u]:
            inverse[v].append(u)
    comp = [-1] * len(g)
    numero = 0
    for depart in reversed(ordre_de_fin(g)):
        if comp[depart] != -1:
            continue
        comp[depart] = numero
        pile = [depart]
        while pile:
            u = pile.pop()
            for v in inverse[u]:
                if comp[v] == -1:
                    comp[v] = numero
                    pile.append(v)
        numero += 1
    return comp


def deux_sat(formule, nb_vars):
    comp = composantes_fortement_connexes(graphe_implication(formule, nb_vars))
    affectation = [None]
    for x in range(1, nb_vars + 1):
        if comp[noeud(x)] == comp[noeud(-x)]:
            return None
        affectation.append(comp[noeud(x)] > comp[noeud(-x)])
    return affectation
