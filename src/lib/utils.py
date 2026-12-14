import random

class Utils:
    def __init__(self):
        self.graine = random.randint(0, 1000000)

    def horloge_lamport(self, c1, c2):
        """
        Fait une comparaison de c1 par rapport à c2 selon l'algorithme de Lamport.

        Args:
            c1 timestamp1
            c2 timestamp2

        Returns:
            int: la valeur de l'horloge après la comparaison
        """
        return max(c1, c2) + 1
    def delai_message(self, delai_max, graine):
        """
        Génère un délai aléatoire pour la livraison d'un message.

        Args:
            delai_max (int): le délai maximum en millisecondes
            graine (int): la graine pour le générateur de nombres aléatoires

        Returns:
            int: un délai aléatoire compris entre 0 et delai_max
        """
        import random
        random.seed(graine)
        return random.randint(0, delai_max)