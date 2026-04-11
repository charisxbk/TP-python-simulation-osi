# TP Python - Simulation du modèle OSI

Projet réalisé en Python dans le cadre du module de Programmation pour la cybersécurité.

L'application simule le transit des données dans les 7 couches du modèle OSI, en montrant :
- l'encapsulation lors de l'envoi
- la décapsulation lors de la réception

---

## 🎯 Objectif du projet

Le but de ce projet est de rendre le modèle OSI plus concret et compréhensible.

L'utilisateur saisit un message et observe :
- l'évolution du message à chaque couche
- l'ajout des en-têtes lors de l'encapsulation
- la conversion en bits à la couche physique
- le transit entre émetteur et récepteur
- la suppression des en-têtes lors de la décapsulation

---

## ⚙️ Fonctionnalités

- Interface graphique avec `tkinter`
- Simulation des 7 couches OSI
- Émetteur et récepteur simulés
- Affichage du paquet courant
- Affichage du flux binaire
- Journal des transformations
- Vitesse de simulation réglable

---

## 🛠️ Technologies utilisées

- Python 3
- Tkinter
- `main.py` : programme principal de simulation
- `rapport.tex` : rapport LaTeX
- `rapport.pdf` : version PDF du rapport
- `.gitignore` : fichiers ignorés par Git

---

## ▶️ Lancer le projet

Assurez-vous d’avoir Python 3 installé :

```bash
python3 main.py