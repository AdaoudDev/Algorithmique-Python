Ahmad Daoud

# Projet Algorithmes et compléxités
Ce projet est développé dans le cadre du cours Algorithmes et Compléxités III de l'ESGI.

## Contexte
Le sujet principal de ce répo est de compléter les exercices du TP mis en pdf en racine du projet. Il est divisé en Parties contenant des exercices portant sur le thème de l'agorithmique répartie et les algorithmes et notions correspondants

Ce fichier sera rempli au fur et à mesure par moi même pour répondre aux questions posées par le TP.

## Questions TP
### Partie 1, exercice 1
Deux événements d’horloges différentes sont-ils forcément liés causalement ?

Non, les évenements ayant des horloges différentes peuvent faire parties de deux différentes chaînes complètements différentes. Comme par exemple un processus A qui ping un processus B à H=7, et un processus C qui ping un processus D à H=8 mais les pings proviennent de deux chaînes d'évennements complètements séparés.

### Partie 1 Exercice 2
Vérifiez les trois propriétés d’une vague (terminaison, décision, dépendance). Quels événements précèdent causalement la décision ?
Les trois propriétés d'une vague sont : 
- Terminaison : Une vague se termine en temps fini.
- Décision : Une vague aboutit toujours à au moins une décision
- Dépendance : Une vague attend d'avoir au moins un évenement de tous les processus avant de prendre une décision
Les évènements qui précèdent la décision sont l'envoi du message à travers le réseau, et la réception + relais de chaque noeud du réseau à cette évennement avant l'effectuation de la décision

Notre vague_anneau.py répond à tout ces besoins. Elle n'envoie qu'un seul jeton, qui traverse tout le réseau. Étant un anneau, lorsque le message revient à l'initiateur, c'est à dire que tous le monde a pu y réagir. Donc on prend une décision.