# TP Python - Simulation du modele OSI
# TP Python - Simulation du modèle OSI

Projet realise en Python dans le cadre du module de Programmation pour la cybersécurité.  
L'application simule le transit des donnees dans les 7 couches du modele OSI, en montrant visuellement l'encapsulation lors de l'envoi et la decapsulation lors de la reception.
Projet réalisé en Python dans le cadre du module de Programmation pour la cybersécurité.  
L'application simule le transit des données dans les 7 couches du modèle OSI, en montrant visuellement l'encapsulation lors de l'envoi et la décapsulation lors de la réception.

## Objectif du projet

Le but de ce projet est de rendre le modele OSI plus concret et plus facile a comprendre.  
Le but de ce projet est de rendre le modèle OSI plus concret et plus facile à comprendre.  
L'utilisateur saisit un message, lance la simulation, puis observe :

- l'evolution du message a chaque couche ;
- l'ajout des en-tetes pendant l'encapsulation ;
- la conversion du paquet en bits a la couche physique ;
- le transit entre l'emetteur et le recepteur ;
- le retrait des en-tetes pendant la decapsulation.
- l'évolution du message à chaque couche ;
- l'ajout des en-têtes pendant l'encapsulation ;
- la conversion du paquet en bits à la couche physique ;
- le transit entre l'émetteur et le récepteur ;
- le retrait des en-têtes pendant la décapsulation.

## Fonctionnalites
## Fonctionnalités

- interface graphique realisee avec `tkinter`
- visualisation des 7 couches du modele OSI
- simulation de l'emetteur et du recepteur
- interface graphique réalisée avec `tkinter`
- visualisation des 7 couches du modèle OSI
- simulation de l'émetteur et du récepteur
- affichage du paquet courant
- affichage du flux binaire
- journal des transformations du message
- vitesse de simulation reglable
- vitesse de simulation réglable

## Technologies utilisees
## Technologies utilisées

- Python 3
- Tkinter
- `main.py` : programme principal de simulation
- `rapport.tex` : rapport du projet en LaTeX
- `rapport.pdf` : version PDF du rapport
- `.gitignore` : fichiers a ignorer dans Git
- `.gitignore` : fichiers à ignorer dans Git

## Lancer le projet

Assurez-vous d'avoir Python 3 installe, puis executez :
Assurez-vous d'avoir Python 3 installé, puis exécutez :

```bash
python3 main.py
Bonjour, ceci est un message HTTP.
```

La simulation ajoute progressivement des en-tetes symboliques :
La simulation ajoute progressivement des en-têtes symboliques :

```text
[HTTP]
[ETH]
```

Puis le paquet est converti en bits au niveau physique, avant d'etre reconstitue et decapsule cote recepteur.
Puis le paquet est converti en bits au niveau physique, avant d'être reconstitué et décapsulé côté récepteur.

## Contenu pedagogique
## Contenu pédagogique

Cette simulation permet d'illustrer :

- le role de chaque couche OSI ;
- la difference entre encapsulation et decapsulation ;
- la transformation d'un message applicatif en donnees transmises ;
- l'interet d'un modele en couches dans les communications reseau.
- le rôle de chaque couche OSI ;
- la différence entre encapsulation et décapsulation ;
- la transformation d'un message applicatif en données transmises ;
- l'intérêt d'un modèle en couches dans les communications réseau.

## Git et GitHub

Le projet est versionne avec Git et publie sur GitHub.  
Depot :
Le projet est versionné avec Git et publié sur GitHub.  
Dépôt :

```text
https://github.com/charisxbk/TP-python-simulation-osi

## Auteur(s)

- A completer
- À compléter

## Remarque

La simulation reste volontairement simplifiee pour privilegier la comprehension du modele OSI.  
Les protocoles affiches (`HTTP`, `TLS`, `TCP`, `IP`, `ETH`) sont ici utilises comme representation pedagogique et non comme implementation reseau reelle.
La simulation reste volontairement simplifiée pour privilégier la compréhension du modèle OSI.  
Les protocoles affichés (`HTTP`, `TLS`, `TCP`, `IP`, `ETH`) sont ici utilisés comme représentation pédagogique et non comme implémentation réseau réelle.