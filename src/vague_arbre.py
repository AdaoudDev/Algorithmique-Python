from processus import Processus


class VagueArbre(Processus):
    def __init__(self, pid, voisins):
        super().__init__(pid, voisins)
        self.recu_de = set()
        self.envoye_a = None

    def au_demarrage(self):
        self.verifier()

    def a_la_reception(self, source, contenu):
        self.recu_de.add(source)
        self.verifier()

    def verifier(self):
        manquants = [v for v in self.voisins if v not in self.recu_de]
        if self.envoye_a is None and len(manquants) == 1:
            self.envoye_a = manquants[0]
            self.envoyer(self.envoye_a, "vague")
        if not self.decide and len(manquants) == 0:
            self.decider("vague")
