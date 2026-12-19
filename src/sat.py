import random
from itertools import product


def verifier_sat(formule, affectation):
    for clause in formule:
        ok = False
        for litteral in clause:
            valeur = affectation[abs(litteral)]
            if (litteral > 0 and valeur) or (litteral < 0 and not valeur):
                ok = True
                break
        if not ok:
            return False
    return True


def sat_exhaustif(formule, nb_vars):
    essais = 0
    for valeurs in product([False, True], repeat=nb_vars):
        essais += 1
        affectation = [None] + list(valeurs)
        if verifier_sat(formule, affectation):
            return affectation, essais
    return None, essais


def formule_aleatoire(nb_vars, nb_clauses, taille, graine):
    rng = random.Random(graine)
    formule = []
    for _ in range(nb_clauses):
        variables = rng.sample(range(1, nb_vars + 1), taille)
        formule.append([x if rng.random() < 0.5 else -x for x in variables])
    return formule


def formule_insatisfiable(nb_vars, graine):
    formule = formule_aleatoire(nb_vars, 4 * nb_vars, 3, graine)
    for a, b, c in product([1, -1], repeat=3):
        formule.append([a * 1, b * 2, c * 3])
    return formule
