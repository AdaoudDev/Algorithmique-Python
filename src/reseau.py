import heapq
import random


class Reseau:
    def __init__(self, processus, graine, delai_max, pannes=None, delai=None):
        self.processus = processus
        self.graine = graine
        self.delai_max = delai_max
        self.delai = delai
        self.rng = random.Random(graine)

        self.file_evenements = [] 
        self.numero = 0
        self.temps = 0
        self.messages = 0
        self.pannes = set(pannes) if pannes else set()  # pid des processus en panne
        self.derniere_arrivee = {}

        for p in self.processus.values():
            p.reseau = self

    def ajouter_evenement(self, instant, type_evt, pid, donnees):
        heapq.heappush(self.file_evenements, (instant, self.numero, type_evt, pid, donnees))
        self.numero += 1

    def envoyer(self, src, dest, contenu, estampille):
        if self.delai is None:
            delai = self.rng.randint(1, self.delai_max)
        else:
            delai = self.delai(src, dest)
        arrivee = max(self.temps + delai, self.derniere_arrivee.get((src, dest), 0))
        self.derniere_arrivee[(src, dest)] = arrivee
        self.messages += 1
        self.ajouter_evenement(arrivee, "message", dest, (src, contenu, estampille))

    def armer_minuterie(self, pid, delai, etiquette):
        self.ajouter_evenement(self.temps + delai, "minuterie", pid, etiquette)

    def executer(self, initiateurs):
        for pid in initiateurs:
            self.ajouter_evenement(self.temps, "demarrage", pid, None)

        while self.file_evenements:
            instant, _, type_evt, pid, donnees = heapq.heappop(self.file_evenements)
            self.temps = instant

            # un processus en panne ne démarre pas et perd tout ce qui lui arrive
            if pid in self.pannes:
                continue

            p = self.processus[pid]
            if type_evt == "demarrage":
                p.au_demarrage()
            elif type_evt == "message":
                source, contenu, estampille = donnees
                p.recevoir(source, contenu, estampille)
            elif type_evt == "minuterie":
                p.a_la_minuterie(donnees)
