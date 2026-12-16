from processus import Processus


class VagueAnneau(Processus):
    def __init__(self, pid, voisins):
        super().__init__(pid, voisins)
        self.initiateur = False
        self.a_recu = False

    def au_demarrage(self):
        self.initiateur = True
        self.envoyer(self.voisins[0], "jeton")

    def a_la_reception(self, source, contenu):
        self.a_recu = True
        if self.initiateur:
            self.decider(contenu)
        else:
            self.envoyer(self.voisins[0], contenu)
