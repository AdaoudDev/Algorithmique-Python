from processus import Processus


class ChangRoberts(Processus):
    def __init__(self, pid, voisins, ident):
        super().__init__(pid, voisins)
        self.ident = ident
        self.participant = False
        self.leader = None
        self.messages_election = 0

    def suivant(self):
        return self.voisins[0]

    def envoyer_election(self, x):
        self.messages_election += 1
        self.envoyer(self.suivant(), ("election", x))

    def au_demarrage(self):
        if not self.participant:
            self.participant = True
            self.envoyer_election(self.ident)

    def a_la_reception(self, source, contenu):
        genre, x = contenu
        if genre == "election":
            if x > self.ident:
                self.participant = True
                self.envoyer_election(x)
            elif x < self.ident and not self.participant:
                self.participant = True
                self.envoyer_election(self.ident)
            elif x == self.ident:
                self.leader = x
                self.decider(x)
                self.envoyer(self.suivant(), ("leader", x))
        elif genre == "leader" and x != self.ident:
            self.leader = x
            self.decider(x)
            self.envoyer(self.suivant(), ("leader", x))
