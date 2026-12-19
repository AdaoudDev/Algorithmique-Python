Ahmad Daoud (seul)

# Honnetetée IA 

J'ai utilisé de l'IA dans ce projet. Cependant, au début de la conversation, je lui ai indiqué de ne jamais généré de code dans le répo directement. Tout bout de code est passé par mois au moins et je n'ai jamais copié collé un fichier entier sans y pense, afin de ne pas nuire à la valeur académique que ce tp est censé me rapporter.

L'IA a également été utilisée pour trouver des fautes d'ortographe dans le README certaines fois.

# Projet Algorithmes et compléxités
Ce projet est développé dans le cadre du cours Algorithmes et Compléxités III de l'ESGI.

TOUTES LES MESURES SONT DANS src/mesures et leurs resultats dans /results

```bash
python3 -m unittest discover -s tests 
```
pour les tests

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
Le nombre de message, comme le cours l'indique, est de 2E où E = vertex/nb connexions. Chaque processus envoie 1 message à tous ses voisins, et en reçoit 1 de chaque voisin. Donc 1 arrête = 2 Messages donc 2 |E|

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

### Partie 3 Exercice 10

Écrivez stcon_bfs(n, succ, s, t). Complexité en temps et en espace ?

On fait un parcours en largeur depuis s avec un tableau vu et une file, et on répond vrai si on tombe sur t. Chaque sommet entre au plus une fois dans la file et chaque arc est regardé une fois, donc le temps est en O(n + m) avec m le nombre d'arcs. Pour l'espace, il faut le tableau vu et la file, donc O(n).

Écrivez stcon_devine(n, succ, s, t, choix), qui exécute une branche du calcul non déterministe : choix(courant, etape) désigne le successeur choisi. Quelles variables sont conservées ? Combien de bits ?

On part de s et à chaque étape choix(courant, etape) donne l'indice du successeur à prendre dans succ[courant]. Si l'indice n'existe pas, la branche échoue. On s'arrête au bout de n étapes, et on répond vrai si on est arrivé sur t.
On ne garde que deux variables : courant (un sommet entre 0 et n − 1) et etape (entre 0 et n). Le choix n'est pas stocké, c'est l'oracle qui le donne. Ça fait environ 2⌈log2 n⌉ bits, donc de l'espace logarithmique, c'est pour ça que STCON est dans NL.

Écrivez stcon_toutes_branches(n, succ, s, t), qui essaie toutes les suites de choix. Pourquoi n étapes suffisent-elles ? Combien de branches ?

On essaie toutes les suites de n indices entre 0 et d − 1, avec d le degré sortant maximal, et on lance stcon_devine avec chaque suite. On renvoie vrai dès qu'une branche arrive sur t, et le nombre de branches essayées.
n étapes suffisent parce que s'il existe un chemin de s à t, il existe aussi un chemin simple (on enlève les boucles). Un chemin simple ne passe jamais deux fois par le même sommet, donc il a au plus n − 1 arcs.
Le nombre de branches est d^n, donc exponentiel. Sur notre graphe sans chemin, d = n − 2, ce qui donne 4^6 = 4096, 5^7 = 78125 et 6^8 = 1679616 branches.

Écrivez savitch(n, succ, u, v, k) : existe-t-il un chemin de u à v de longueur au plus 2^k ? Passez par un sommet milieu w. Donnez la profondeur de récursion, l'espace et le temps.

Si k = 0, on regarde juste si u = v ou s'il y a un arc de u vers v. Sinon, on essaie chaque sommet w comme milieu : il y a un chemin de longueur au plus 2^k si savitch(u, w, k − 1) et savitch(w, v, k − 1) sont vrais. Pour STCON on appelle savitch avec k = ⌈log2 n⌉, car un chemin simple a moins de n arcs.
La profondeur de récursion est k = ⌈log2 n⌉. À chaque niveau on garde u, v, w et k, donc O(log n) bits. L'espace total est donc en O(log² n).
Pour le temps, chaque appel fait au plus 2n appels au niveau d'en dessous, donc au plus (2n)^k = n^O(log n) appels. Ce n'est pas polynomial, mais c'est beaucoup moins que d^n.

Vérifiez l'accord des trois méthodes sur 100 graphes aléatoires de 7 sommets. Mesurez ensuite les temps pour n = 6, 7 et 8 sur le graphe où t = n - 1 n'a aucun arc entrant et où les autres sommets sont tous reliés. Reliez les résultats à NL ⊆ P et au théorème de Savitch.

On a tiré 100 graphes orientés de 7 sommets avec la graine 1 (résultats dans results/exercice10.txt). 59 ont un chemin de s à t et 41 n'en ont pas, et les trois méthodes donnent la même réponse sur les 100 graphes.
Sur le graphe sans chemin :
- n = 6 : bfs 2 µs, toutes les branches 0,006 s (4096 branches), savitch 0,1 ms (564 appels)
- n = 7 : bfs 5 µs, toutes les branches 0,127 s (78125 branches), savitch 0,1 ms (862 appels)
- n = 8 : bfs 7 µs, toutes les branches 2,99 s (1679616 branches), savitch 0,2 ms (1250 appels)

Le bfs est en temps polynomial, donc STCON est dans P. Comme STCON est NL-complet, ça donne NL ⊆ P.
Essayer toutes les branches c'est la façon naïve de simuler le non déterminisme, et ça explose : le temps est multiplié par environ 20 à chaque fois qu'on ajoute un sommet.
Savitch simule aussi le non déterminisme de façon déterministe, mais en espace O(log² n). C'est le théorème de Savitch : NL ⊆ SPACE(log² n), et plus généralement NSPACE(s) ⊆ SPACE(s²). Ici Savitch est rapide parce que k = 3 pour n = 6, 7 et 8, et que le "et" s'arrête dès que la première moitié est fausse. La borne (2n)^k reste un pire cas.

### Partie 3 Exercice 11

Écrivez verifier_sat(formule, affectation). Complexité ?

Une affectation est une liste où la case x contient la valeur de la variable x (la case 0 ne sert pas). On parcourt les clauses, et pour chaque clause on cherche un littéral vrai : x est vrai si la variable x vaut vrai, -x est vrai si elle vaut faux. Dès qu'une clause n'a aucun littéral vrai, on répond faux.
Chaque littéral est lu au plus une fois, donc la complexité est en O(taille de la formule), c'est-à-dire linéaire dans le nombre total de littéraux.

Écrivez sat_exhaustif(formule, nb_vars), qui renvoie une affectation satisfaisante ou None, et le nombre d'affectations essayées.

On essaie les 2^n affectations possibles une par une, et on vérifie chacune avec verifier_sat. On renvoie la première qui marche avec le nombre d'essais, ou None et 2^n si aucune ne marche. Au pire le temps est donc en O(2^n × taille de la formule).

Mesurez la vérification d'une affectation pour 20 variables et 85 clauses. Mesurez la résolution exhaustive d'une formule insatisfiable à 12, 16 et 20 variables. Estimez le temps pour 40 variables.

Pour la vérification, on a tiré une formule de 20 variables et 85 clauses à 3 littéraux avec la graine 1 (résultats dans results/exercice11.txt). On a mesuré la moyenne sur 10000 vérifications :
- affectation au hasard : 1,3 µs (elle est fausse, on s'arrête à la première clause fausse)
- affectation satisfaisante : 13,4 µs (on lit les 85 clauses)

Pour la résolution, il faut une formule qui est sûre d'être insatisfiable. On prend 4n clauses aléatoires et on ajoute les 8 clauses possibles sur x1, x2 et x3 (toutes les combinaisons de signes). Aucune affectation ne peut toutes les rendre vraies, donc sat_exhaustif doit essayer les 2^n affectations :
- n = 12 : 4096 affectations, 0,008 s
- n = 16 : 65536 affectations, 0,125 s
- n = 20 : 1048576 affectations, 2,0 s

Chaque affectation coûte environ 1,9 µs, et le temps est multiplié par 2 à chaque variable en plus. Pour 40 variables on estime 2^40 × 1,9 µs ≈ 2,1 millions de secondes, soit environ 24 jours.

En quoi cette expérience illustre-t-elle la définition de NP par certificat ?

Un problème est dans NP s'il existe un certificat de taille polynomiale qu'on peut vérifier en temps polynomial. Pour SAT, le certificat c'est l'affectation : 20 bits ici, et on la vérifie en 13 µs.
Par contre sans certificat, il faut le trouver, et la seule méthode qu'on a c'est de parcourir les 2^n affectations. C'est 2 secondes pour 20 variables et environ 24 jours pour 40 variables. L'expérience montre bien la différence entre vérifier une solution (facile) et en trouver une (on ne sait pas le faire en temps polynomial), c'est toute la question P = NP.

### Partie 3 Exercice 12

Écrivez est_couverture(aretes, sommets). Pourquoi VERTEX COVER est-il dans NP ?

On parcourt toutes les arêtes, et pour chaque arête (u, v) on regarde si u ou v est dans l'ensemble de sommets. Si une arête n'a aucune extrémité dedans, ce n'est pas une couverture.
VERTEX COVER est dans NP parce qu'on a un certificat de taille polynomiale : l'ensemble des k sommets. Et on peut le vérifier en temps polynomial avec est_couverture, qui passe une seule fois sur chaque arête, donc en O(|E|).

Montrez que C est une clique de G si et seulement si V \ C est une couverture du complémentaire Ḡ.

On fait la preuve avec des équivalences, donc ça marche dans les deux sens :
- C est une clique de G
- ⇔ toute paire {u, v} de sommets de C est une arête de G
- ⇔ aucune arête de Ḡ n'a ses deux extrémités dans C (car les arêtes de Ḡ sont exactement les paires qui ne sont pas dans G)
- ⇔ toute arête de Ḡ a au moins une extrémité en dehors de C, c'est-à-dire dans V \ C
- ⇔ V \ C est une couverture de Ḡ

Comme |V \ C| = n − |C|, on obtient : G a une clique de taille k si et seulement si Ḡ a une couverture de taille n − k.
On l'a aussi vérifié dans les tests : sur 30 graphes aléatoires, on tire des ensembles C au hasard et "C est une clique de G" donne toujours la même réponse que "V \ C couvre Ḡ".

Écrivez reduction_clique_vc(n, aretes, k), qui renvoie (n, Ḡ, n − k). Complexité ?

On calcule le complémentaire en parcourant toutes les paires (u, v) avec u < v, et on garde celles qui ne sont pas des arêtes de G. On met les arêtes de G dans un ensemble pour tester en O(1) si une paire est une arête. Il y a n(n − 1)/2 paires, donc la réduction est en O(n²), donc polynomiale.

Écrivez les résolutions exhaustives a_une_clique et a_une_couverture. Vérifiez l'équivalence (G, k) ∈ CLIQUE ⇔ f(G, k) ∈ VERTEX COVER sur 300 instances aléatoires (n ≤ 7).

Les deux fonctions essaient tous les ensembles de k sommets (avec combinations) et regardent si l'un d'eux est une clique, ou une couverture.
On a tiré 300 instances avec la graine 1 (résultats dans results/exercice12.txt) : n entre 1 et 7, p tiré au hasard entre 0 et 1, et k entre 0 et n. Il y a entre 40 et 46 instances pour chaque n, 208 instances où la réponse est oui et 92 où c'est non. CLIQUE et VERTEX COVER après réduction donnent la même réponse sur les 300 instances.

CLIQUE est NP-complet. Que peut-on conclure pour VERTEX COVER ? Pourquoi la réduction doit-elle aller de CLIQUE vers VERTEX COVER et pas l'inverse ?

On a CLIQUE ≤p VERTEX COVER, donc si on savait résoudre VERTEX COVER en temps polynomial, on résoudrait aussi CLIQUE en temps polynomial (on fait la réduction puis on résout). VERTEX COVER est donc au moins aussi dur que CLIQUE, il est NP-difficile. Comme il est aussi dans NP (question 1), VERTEX COVER est NP-complet.
La réduction doit aller du problème qu'on sait difficile vers le nouveau problème. Dans l'autre sens, VERTEX COVER ≤p CLIQUE montrerait seulement que VERTEX COVER n'est pas plus dur que CLIQUE, et ça ne dit rien sur sa difficulté (un problème facile se réduit aussi à CLIQUE).

### Partie 3 Exercice 13

Pour une formule 2-CNF, la clause (a ∨ b) donne les arcs ¬a → b et ¬b → a. Écrivez la construction du graphe d'implication.

Le graphe a 2n sommets, un pour chaque littéral : x devient le sommet 2(x − 1) et ¬x le sommet 2(x − 1) + 1. Pour chaque clause (a ∨ b), on ajoute l'arc ¬a → b et l'arc ¬b → a. Ça veut dire "si a est faux alors b doit être vrai", et pareil dans l'autre sens. Une clause avec un seul littéral (a) se lit comme (a ∨ a), ce qui donne juste l'arc ¬a → a.

Calculez les composantes fortement connexes (Kosaraju ou Tarjan, version itérative). La formule est satisfiable si et seulement si aucune variable x n'est dans la même composante que ¬x. Déduisez une affectation de l'ordre topologique des composantes. Écrivez deux_sat(formule, nb_vars).

On a pris Kosaraju en version itérative (avec des piles, pour ne pas dépasser la limite de récursion de Python sur les grands graphes). On fait un premier parcours en profondeur pour avoir l'ordre de fin des sommets, puis un deuxième parcours sur le graphe inversé en prenant les sommets dans l'ordre de fin inverse. Chaque parcours du deuxième passage donne une composante, et les composantes sortent numérotées dans l'ordre topologique.
Si x et ¬x sont dans la même composante, il y a un chemin de x vers ¬x et de ¬x vers x, donc x ne peut être ni vrai ni faux, et la formule est insatisfiable. Sinon, on met x à vrai si la composante de x vient après celle de ¬x dans l'ordre topologique. Comme ça on ne va jamais d'un littéral vrai vers un littéral faux.
On a testé que la version itérative marche sur un chemin de 50000 sommets sans erreur de récursion.

Vérifiez l'accord avec sat_exhaustif sur 300 formules aléatoires et vérifiez chaque affectation renvoyée.

On a tiré 300 formules 2-CNF avec la graine 1 (résultats dans results/exercice13.txt), avec entre 2 et 10 variables et entre 1 et 3 × nb_vars clauses. Il y en a 222 satisfiables et 78 insatisfiables. deux_sat donne la même réponse que sat_exhaustif sur les 300 formules, et les 222 affectations renvoyées sont toutes correctes d'après verifier_sat.

Mesurez deux_sat pour 100 000 variables avec 50 000 puis 200 000 clauses. Comparez aux temps de l'exercice 11.

Avec la graine 1 :
- 50000 clauses : satisfiable (affectation vérifiée), 0,37 s
- 200000 clauses : insatisfiable, 0,70 s

Avec 4 fois plus de clauses le temps a seulement doublé, c'est normal car deux_sat est linéaire en O(n + m) : on construit le graphe puis on fait deux parcours. À l'exercice 11, sat_exhaustif mettait déjà 2 s pour 20 variables, et on estimait environ 24 jours pour 40 variables. Ici on traite 100000 variables en moins d'une seconde. La différence c'est que la recherche exhaustive est en 2^n, alors que 2-SAT est en temps linéaire.

2-SAT est NL-complet, 3-SAT est NP-complet. Pourquoi le graphe d'implication ne s'applique-t-il plus avec des clauses de trois littéraux ?

Avec deux littéraux, (a ∨ b) veut dire "si a est faux alors b est vrai" : une seule condition donne une seule conséquence, donc un arc entre deux littéraux. Avec trois littéraux, (a ∨ b ∨ c) veut dire "si a est faux alors b ou c est vrai", et "b ou c" n'est pas un littéral, donc pas un sommet. Pour avoir un littéral il faut deux conditions en même temps : ¬a ∧ ¬b → c. Un arc ne peut pas représenter une implication avec deux conditions, il faudrait des hyperarcs, et on perd la propriété des chemins qui permet de résoudre en temps linéaire.
C'est cohérent avec les classes : 2-SAT est NL-complet donc dans P, alors que 3-SAT est NP-complet, et si on trouvait un algorithme polynomial pour 3-SAT on aurait P = NP.
