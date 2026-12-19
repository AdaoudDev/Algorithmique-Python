from processus import Processus


class HirschbergSinclair(Processus):
    def __init__(self, pid, voisins, ident):
        super().__init__(pid, voisins)
        self.ident = ident
        self.phase = 0
        self.reponses = 0
        self.leader = None

    def autre_voisin(self, source):
        if self.voisins[0] == source:
            return self.voisins[1]
        return self.voisins[0]

    def lancer_phase(self):
        self.reponses = 0
        for v in self.voisins:
            self.envoyer(v, ("sonde", self.ident, self.phase, 1))

    def au_demarrage(self):
        self.lancer_phase()

    def a_la_reception(self, source, contenu):
        if contenu[0] == "sonde":
            _, j, k, d = contenu
            if j == self.ident:
                if not self.decide:
                    self.leader = self.ident
                    self.decider(self.ident)
            elif j > self.ident:
                if d < 2 ** k:
                    self.envoyer(self.autre_voisin(source), ("sonde", j, k, d + 1))
                else:
                    self.envoyer(source, ("reponse", j, k))
        else:
            _, j, k = contenu
            if j != self.ident:
                self.envoyer(self.autre_voisin(source), ("reponse", j, k))
            elif k == self.phase:
                self.reponses += 1
                if self.reponses == 2:
                    self.phase += 1
                    self.lancer_phase()
