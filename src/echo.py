from processus import Processus


class Echo(Processus):
    def __init__(self, pid, voisins):
        super().__init__(pid, voisins)
        self.initiateur = False
        self.pere = None
        self.recus = 0

    def au_demarrage(self):
        self.initiateur = True
        for v in self.voisins:
            self.envoyer(v, "echo")
        self.verifier()

    def a_la_reception(self, source, contenu):
        self.recus += 1
        if not self.initiateur and self.pere is None:
            self.pere = source
            for v in self.voisins:
                if v != source:
                    self.envoyer(v, "echo")
        self.verifier()

    def verifier(self):
        if self.recus < len(self.voisins) or self.decide:
            return
        if self.initiateur:
            self.decider("echo")
        else:
            self.envoyer(self.pere, "echo")
