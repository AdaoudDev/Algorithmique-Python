from processus import Processus


class Bully(Processus):
    def __init__(self, pid, voisins, T):
        super().__init__(pid, voisins)
        self.T = T
        self.leader = None
        self.en_election = False
        self.ok_recu = False
        self.numero_election = 0

    def au_demarrage(self):
        self.lancer_election()

    def lancer_election(self):
        self.en_election = True
        self.ok_recu = False
        self.numero_election += 1
        superieurs = [v for v in self.voisins if v > self.pid]
        if not superieurs:
            self.devenir_coordinateur()
            return
        for v in superieurs:
            self.envoyer(v, ("ELECTION",))
        self.armer_minuterie(self.T, ("attente_ok", self.numero_election))

    def devenir_coordinateur(self):
        self.en_election = False
        self.leader = self.pid
        self.decider(self.pid)
        for v in self.voisins:
            self.envoyer(v, ("COORDINATOR", self.pid))

    def a_la_reception(self, source, contenu):
        genre = contenu[0]
        if genre == "ELECTION":
            self.envoyer(source, ("OK",))
            if not self.en_election and self.leader != self.pid:
                self.lancer_election()
        elif genre == "OK" and self.en_election and not self.ok_recu:
            self.ok_recu = True
            self.armer_minuterie(2 * self.T, ("attente_coordinator", self.numero_election))
        elif genre == "COORDINATOR":
            self.en_election = False
            self.leader = contenu[1]
            self.decider(contenu[1])

    def a_la_minuterie(self, etiquette):
        genre, numero = etiquette
        if numero != self.numero_election or not self.en_election:
            return
        if genre == "attente_ok" and not self.ok_recu:
            self.devenir_coordinateur()
        elif genre == "attente_coordinator":
            self.lancer_election()
