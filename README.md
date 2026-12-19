Ahmad Daoud (seul)

# Honnetetée IA 

J'ai utilisé de l'IA dans ce projet. Cependant, au début de la conversation, je lui ai indiqué de ne jamais généré de code dans le répo directement. Tout bout de code est passé par mois au moins et je n'ai jamais copié collé un fichier entier sans y pense, afin de ne pas nuire à la valeur académique que ce tp est censé me rapporter.

L'IA a également été utilisée pour trouver des fautes d'ortographe dans le README certaines fois.

# Projet Algorithmes et compléxités
Ce projet est développé dans le cadre du cours Algorithmes et Compléxités III de l'ESGI.

TOUTES LES MESURES SONT DANS src/mesures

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
### Partie 2 Exercice 5

Sur 10 graphes aléatoires, vérifiez que la racine obtient la somme et le maximum exacts et que le nombre de messages vaut 2|E|.

Après plusieurs lancement, à chaque fois la racine obtient la bonne somme et le bon maximum, et le nombre de messages vaut exactement 2|E|. C'est comme pour l'écho : chaque processus envoie un seul message à chacun de ses voisins, soit un msg, soit un ack vers son parent. Donc 1 arête = 2 messages.


Combien de messages un non-racine attend-il, message du parent compris ? Ajoutez un paramètre erreur_cours=True qui reproduit ce comportement et exhibez un contre-exemple. Que fait une feuille avec ce code ?

Avec ce code, un non-racine attend acks_needed - 1 messages, donc voisins - 1 messages en comptant celui du parent. Il devrait en attendre deg, un par voisin, donc il lui en manque toujours un.
Contre-exemple : un réseau A - B - C avec les valeurs 1, 2 et 3. Le processus B a 2 voisins donc il n'attend qu'un seul message. Le msg de son parent A suffit, il renvoie direct son ack avec la somme 2 sans attendre l'ack de C. Sur nos 10 graphes, avec erreur_cours=True la somme est fausse à chaque fois
Une feuille n'a qu'un voisin, donc elle attend 0 message. La boucle while ne s'exécute jamais : elle n'attend même pas le msg de son parent, son parent reste à None et elle envoie son ack à personne. Dans notre simulateur une feuille ne peut agir que quand elle reçoit un message, donc elle est réveillée par le msg de son parent et répond normalement. L'erreur se voit donc sur les processus qui ont au moins 2 voisins.


Pourquoi le PIF permet-il de détecter la terminaison de la diffusion, et pas le PI seul ?

Le PI envoie le message à tout le réseau et s'arrête ici. Le PIF prend une étape de plus, de renvoyer un ACK au père dès la réception du message de tous les autres voisins. Ce qui fait que éventuellement, l'initiateur recevra tous les ACK de ces voisins qui auront reçus les ACK de leurs voisins etc... et pourra décider et savoir que le PIF à été envoyé à tout le réseau.

### Partie 2 Exercice 6

Retrouvez par le calcul les valeurs des deux premiers cas. Comparez la moyenne à n ln n et à nHn.

Croissant : chaque identifiant k arrive chez le voisin suivant qui a k + 1, donc il est jeté direct. Ça fait 1 message pour chacun des n - 1 premiers. Le maximum lui fait tout le tour, donc n messages. Au total (n - 1) + n = 2n - 1, soit 19, 99 et 199.
Décroissant : le processus en position i a l'identifiant n - 1 - i. Tous ceux qu'il croise après ont un identifiant plus petit jusqu'à la position 0 qui a le maximum, donc son message fait i + 1 sauts. Au total 1 + 2 + ... + n = n(n + 1)/2, soit 55, 1275 et 5050.
Moyenne : on trouve presque exactement nHn (29,3, 225,0 et 518,7), à environ 1 % près. C'est un peu au-dessus de n ln n (23,0, 195,6 et 460,5) car Hn ≈ ln n + 0,577, donc il y a environ 0,577 x n d'écart. Ça s'explique parce qu'un identifiant fait k sauts seulement s'il est le plus grand des k processus qu'il traverse, ce qui arrive avec une probabilité 1/k. En additionnant on retombe sur nHn.


Pourquoi aucun algorithme déterministe ne peut-il élire un leader sur un anneau anonyme ?

Sur un anneau anonyme, l'impossibilité d'élire un seul leader de manière reproduisable (déterministe), où à chaque éxecution on reçoit le même résultat, vient du fait que les processus n'ont pas une manière d'élire un leader sans pouvoir les différencier sur le réseau. Afin de combattre cela, les processus reçoivent un ID unique qui sera utilisé pour les identifiés, et ensuite pour élire un leader commun.


### Partie 2 Exercice 7

Quelle valeur de T garantit qu'un processus vivant a le temps de répondre ? Quelle hypothèse sur le réseau cela suppose-t-il ?
Il faut T ≥ 2 x delai_max. Le ELECTION met au pire delai_max pour arriver, et le OK met au pire delai_max pour revenir, donc un aller-retour prend au plus 2 x delai_max. 

Ça suppose que le réseau est synchrone : les délais des messages sont bornés et on connaît cette borne à l'avance. Sinon on ne peut jamais savoir si un processus est en panne ou juste lent.


Le leader n - 1 est en panne. Mesurez les messages quand la panne est détectée par le processus 0, puis par le processus n - 2, pour n = 5, 10 et 20. Retrouvez les formules.
On a lancé Bully sur un réseau complet avec delai_max = 10, T = 20 et les graines 1 à 3 (résultats dans results/exercice7.txt). Les messages envoyés au processus en panne sont comptés. On obtient les mêmes valeurs pour toutes les graines :
- détection par 0 : 20, 90 et 380 messages
- détection par n - 2 : 5, 10 et 20 messages

Détection par 0 :
- ELECTION : chaque processus vivant i envoie un ELECTION à tous ceux au-dessus de lui, donc n - 1 - i messages. Au total (n - 1) + (n - 2) + ... + 1 = n(n - 1)/2.
- OK : chaque processus vivant i ≥ 1 répond OK aux i processus en dessous de lui (n - 1 en panne ne répond pas). Au total 1 + 2 + ... + (n - 2) = (n - 1)(n - 2)/2.
- COORDINATOR : n - 2 gagne et l'envoie aux n - 1 autres.
Au total n(n - 1)/2 + (n - 1)(n - 2)/2 + (n - 1) = n(n - 1), soit 20, 90 et 380.

Détection par n - 2 : il envoie un seul ELECTION à n - 1 qui ne répond pas, puis il envoie COORDINATOR aux n - 1 autres. Au total 1 + (n - 1) = n, soit 5, 10 et 20.

Recommencez avec deux pannes (n - 1 et n - 2), détection par le processus 0.
Avec n - 1 et n - 2 en panne, c'est n - 3 qui gagne. On obtient 16, 81 et 361 messages, toujours pareil pour toutes les graines.
- ELECTION : pareil que avant mais n - 2 ne relance pas d'élection, donc il manque son message vers n - 1 : n(n - 1)/2 - 1.
- OK : seuls les processus de 1 à n - 3 répondent : 1 + 2 + ... + (n - 3) = (n - 2)(n - 3)/2.
- COORDINATOR : n - 3 l'envoie aux n - 1 autres.
Au total n(n - 1)/2 - 1 + (n - 2)(n - 3)/2 + (n - 1) = (n - 1)², soit 16, 81 et 361.

### Partie 2 Exercice 8

Sur un graphe complet de 10, 20 et 40 processus, tous initiateurs, mesurez les messages et comparez à 2|E|.
On a lancé EchoExtinction sur des graphes complets avec tous les processus initiateurs, delai_max = 10 et les graines 1 à 3 (résultats dans results/exercice8.txt). Le leader élu est toujours le plus grand identifiant (9, 19 et 39).
- n = 10 : entre 227 et 275 messages, pour 2|E| = 90
- n = 20 : entre 1479 et 1785 messages, pour 2|E| = 380
- n = 40 : entre 8059 et 8553 messages, pour 2|E| = 1560
On envoie donc environ 3 à 5 fois 2|E|. 2|E| c'est le coût d'un seul écho, mais ici toutes les vagues démarrent en même temps et les petites vagues ont le temps de se propager un peu avant d'être éteintes par une vague plus grande. Le nombre de messages change avec la graine car ça dépend de l'ordre dans lequel les vagues arrivent chez chaque processus.

Le cours annonce O(n·|E|) messages au pire. Construisez le cas suivant : ligne 0 − 1 − ... − (n − 1), tous initiateurs à l'instant 0, délai 1 vers la gauche et 1000 vers la droite. Ajoutez au simulateur un paramètre delai(src, dst). Mesurez pour n = 10, 20, 40 et 80. Quel est l'ordre de grandeur ? La borne du cours est-elle atteinte ? Que vaut le coût d'une vague isolée ?
On a ajouté un paramètre delai au Reseau : si on lui donne une fonction delai(src, dst), elle remplace le tirage aléatoire. Ici delai vaut 1 si dst < src et 1000 sinon, donc il n'y a plus de hasard.
- n = 10 : 71 messages
- n = 20 : 246 messages
- n = 40 : 896 messages
- n = 80 : 3396 messages
Ça suit exactement (n² + 5n − 8)/2, donc l'ordre de grandeur est n². Vu que sur une ligne |E| = n − 1, n² c'est à peu près n·|E|, donc la borne du cours est atteinte en ordre de grandeur, avec une constante d'environ 1/2 (le rapport messages / (n·|E|) passe de 0,79 à 0,54 et tend vers 1/2).
Ça vient du fait que vers la gauche les vagues arrivent dans l'ordre croissant : le processus j reçoit d'abord la vague j + 1, puis j + 2, etc. Chaque nouvelle vague est plus grande que la précédente donc il la rejoint à chaque fois et la propage. Chaque vague w fait donc w sauts avant de s'éteindre, et 1 + 2 + ... + (n − 1) ≈ n²/2.
Une vague isolée (un seul initiateur) coûte 2|E| = 2(n − 1) messages, soit 18, 38, 78 et 158. C'est juste un écho normal, donc linéaire en n.

### Partie 2 Bonus

Implémentez HirschbergSinclair et mesurez les messages pour n = 16, 64 et 256 (permutation aléatoire des identifiants). Comparez à 8 n log2 n et à Chang-Roberts, en moyenne et dans le pire cas.
On a lancé Hirschberg-Sinclair sur un anneau bidirectionnel avec tous les processus initiateurs, delai_max = 10, graine du réseau 1 et 50 permutations tirées avec la graine 1 (résultats dans results/bonus.txt). Pour HS on compte tous les messages (sondes + réponses), pour Chang-Roberts seulement les messages d'élection. Le plus grand identifiant est toujours élu.
- n = 16 : HS moyenne 207, max observé 242, borne 8 n log2 n = 512. CR moyenne 52, pire cas 136
- n = 64 : HS moyenne 1233, max observé 1373, borne 3072. CR moyenne 296, pire cas 2080
- n = 256 : HS moyenne 6475, max observé 6920, borne 16384. CR moyenne 1539, pire cas 32896

HS reste toujours sous la borne 8 n log2 n, on est à environ 40 % de la borne en moyenne.
En moyenne, Chang-Roberts est meilleur : il envoie environ 4 fois moins de messages. CR coûte en moyenne n x Hn ≈ n ln n, alors que HS fait des allers-retours de sondes à chaque phase, donc la constante devant n log n est plus grande.
Dans le pire cas par contre, HS est bien meilleur quand n grandit. Le pire cas de CR c'est les identifiants décroissants, qui coûtent n(n + 1)/2 donc c'est quadratique, alors que HS reste en O(n log n). Pour n = 256, ça fait 32896 messages pour CR contre 6920 au plus pour HS. Pour n = 16 par contre, le pire cas de CR (136) est encore plus petit que la moyenne de HS, donc HS n'est intéressant que pour des grands anneaux.
Le max observé de HS c'est le maximum sur nos 50 permutations et les deux ordres triés, ce n'est pas forcément le vrai pire cas. La garantie qu'on a, c'est la borne 8 n log2 n.

### Partie 3 Exercice 9

Écrivez est_palindrome_logspace(mot) qui n'utilise que deux indices. Comparez à mot == mot[::-1] sur des mots aléatoires.

On utilise deux indices : i qui part du début et j qui part de la fin. Tant que i < j, on compare mot[i] et mot[j], si c'est différent on répond faux, sinon on avance i et on recule j. On ne fait que lire l'entrée, on ne crée aucune nouvelle chaîne.
On a comparé avec mot == mot[::-1] sur 10000 mots aléatoires sur l'alphabet {a, b} avec la graine 1 (résultats dans results/exercice9.txt). Un mot sur deux est construit exprès pour être un palindrome, pour ne pas avoir que des mots qui ne le sont pas. Au total il y a 6534 palindromes, et les deux versions donnent la même réponse sur les 10000 mots.

Écrivez bits_de_travail(n), nombre de bits nécessaires pour les deux indices. Donnez sa valeur pour n = 10, 1000 et 10^6.

Un indice va de 0 à n − 1, donc il lui faut ⌈log2 n⌉ bits. Avec deux indices ça fait 2⌈log2 n⌉ bits :
- n = 10 : 4 bits par indice, donc 8 bits
- n = 1000 : 10 bits par indice, donc 20 bits
- n = 10^6 : 20 bits par indice, donc 40 bits

Quand on multiplie n par 1000, on ajoute seulement 10 bits par indice. L'espace de travail est bien en O(log n).

Pourquoi la version mot[::-1] n'est-elle pas en espace logarithmique ?

Parce que mot[::-1] crée une copie complète du mot à l'envers. Cette copie n'est pas dans l'entrée (qui est en lecture seule) mais dans l'espace de travail, et elle fait n caractères. Donc cette version utilise un espace en O(n), linéaire et pas logarithmique. Pour n = 10^6, ça fait environ 8 millions de bits (un octet par caractère) contre 40 bits pour notre version avec deux indices.
