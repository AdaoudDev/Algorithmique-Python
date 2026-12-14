class Processus:
    def __init__(self, pid, voisins):
        self.pid = pid
        self.voisins = list(voisins)
        self.horloge = 0
        self.reseau = None
        self.decision = None
        self.decide = False
        self.instant_decision = None

    def envoyer(self, dest, contenu):
        # todo
        if dest not in self.voisins:
            raise ValueError(f"Le destinataire {dest} n'est pas un voisin du processus {self.pid}.")
        self.reseau.envoyer(self.pid, dest, contenu)
    def decider(self, valeur):
        self.decide = True
        self.decision = valeur
        self.instant_decision = self.reseau.temps
    def armer_minuterie(self, delai, etiquette):
        self.reseau.armer_minuterie(self.pid, delai, etiquette)



    def recevoir(self, expediteur, contenu):
        self.a_la_reception(expediteur, contenu)
    def a_la_reception(self, source, contenu):
        # todo réactions
        pass
    def a_la_minuterie(self, etiquette):
        pass
    def au_demarrage(self):
        # todo réactions
        pass