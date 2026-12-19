from processus import Processus


class PIF(Processus):
    def __init__(self, pid, voisins, valeur, erreur_cours=False):
        super().__init__(pid, voisins)
        self.valeur = valeur
        self.erreur_cours = erreur_cours
        self.racine = False
        self.parent = None
        self.recus = 0
        self.somme = valeur
        self.maximum = valeur
        self.ack_envoye = False

    def attendus(self):
        if self.erreur_cours and not self.racine:
            return len(self.voisins) - 1
        return len(self.voisins)

    def au_demarrage(self):
        self.racine = True
        for v in self.voisins:
            self.envoyer(v, ("msg",))
        self.verifier()

    def a_la_reception(self, source, contenu):
        if contenu[0] == "msg" and self.parent is None and not self.racine:
            self.parent = source
            for v in self.voisins:
                if v != source:
                    self.envoyer(v, ("msg",))
        if contenu[0] == "ack" and not self.ack_envoye:
            self.somme += contenu[1]
            self.maximum = max(self.maximum, contenu[2])
        self.recus += 1
        self.verifier()

    def verifier(self):
        if self.recus < self.attendus():
            return
        if self.racine and not self.decide:
            self.decider((self.somme, self.maximum))
        elif not self.racine and not self.ack_envoye:
            self.ack_envoye = True
            self.envoyer(self.parent, ("ack", self.somme, self.maximum))
            
