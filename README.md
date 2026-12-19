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

### Partie 1 Exercice 3

Mesurez le nombre de messages sur des arbres aléatoires de 5, 20 et 100 sommets, pour plusieurs graines. Comparez à la valeur annoncée par le cours, puis à 2(n − 1), coût de l'écho sur un arbre. D'où vient l'écart ?

On a lancé la vague sur des arbres de 5, 20 et 100 sommets avec les graines 1 à 5 (résultats dans results/exercice3.txt). On obtient toujours n messages : 5, 20 et 100, peu importe la graine. C'est bien la valeur annoncée par le cours.
Par rapport à l'écho qui coûte 2(n − 1) messages, la vague arbre en envoie n − 2 de moins. L'écart vient du fait que dans notre vague chaque processus n'envoie qu'un seul message, donc n messages au total, alors que dans l'écho chaque arête est traversée deux fois, une fois à l'aller et une fois au retour.

Combien de procéssus décident
2 procéssus décident dans la vague à arbre. Ce sont les deux derniers points à s'envoyer des message dans le réseau et vu qu'il n'y a plus d'envoi à faire, ils déclarent que la vague est terminée et décident.

Que se passe-t-il si le réseau contient un cycle ?
Si un arbre contient un cycle et qu'on lance la vague arbre dessus, cela va faire que les derniers points ne répondent plus car ils ont au moins 2 voisins qui n'auront pas répondu entre eux. Cela fait une attente infinie, car ils s'attendent entre eux pour répondre, et l vague ne répond plus à la première caractéristique de durée où elle doit se terminer en temps fini.

### Partie 1 Exercice 4

4.3 : Comparez à 2|E|.
Le nombre de message, comme le cours l'indique, est de 2E ou E = vertex/nb messages. Chaque processus envoie 1 message à tous ses voisins, et en reçoit 1 de chaque voisin. Donc 1 arrête = 2 Messages donc 2 |E|

Changez la graine. L’arbre couvrant change-t-il ? Le nombre de messages ?
L'arbre couvrant change avec la graine. L'ordre des messages changent, mais arrivé à la fin de l'algorithme, le nombre total de messages reste comme indiqué, 2|E|.

Relevez l’horloge de Lamport de la décision et comparez-la au nombre de messages. Pourquoi
est-elle plus petite ?
L'horloge de lamport semble être majoritairement fortement inférieure au nombre de messages. Cela est dû au fait que beaucoup de messages sont envoyés en parallèle entre plusieurs procéssus et donc sont concurrents.