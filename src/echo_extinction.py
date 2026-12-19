from processus import Processus


class EchoExtinction(Processus):
    def __init__(self, pid, voisins):
        super().__init__(pid, voisins)
        self.vague = -1
        self.pere = None
        self.recus = 0
        self.leader = None

    def au_demarrage(self):
        if self.pid > self.vague:
            self.vague = self.pid
            self.pere = None
            self.recus = 0
            for v in self.voisins:
                self.envoyer(v, self.pid)
            self.verifier()

    def a_la_reception(self, source, contenu):
        w = contenu
        if w > self.vague:
            self.vague = w
            self.pere = source
            self.recus = 1
            for v in self.voisins:
                if v != source:
                    self.envoyer(v, w)
            self.verifier()
        elif w == self.vague:
            self.recus += 1
            self.verifier()

    def verifier(self):
        if self.recus < len(self.voisins):
            return
        if self.vague == self.pid:
            self.leader = self.pid
            self.decider(self.pid)
        else:
            self.envoyer(self.pere, self.vague)
