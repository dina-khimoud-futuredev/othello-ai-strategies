# ♟️ Othello AI Strategies : Agents Intelligents MinMax, Alpha-Beta, MCTS & UCT

Ce projet académique, réalisé dans le cadre du **module d'Intelligence Artificielle (L3 Informatique)**, a pour objectif d'implémenter, d'optimiser et de comparer plusieurs stratégies de recherche fondamentales pour construire des joueurs autonomes pour le jeu d'Othello (Reversi).

---

## 🚀 Fonctionnalités et Agents Implémentés

Le projet fournit une implémentation complète du jeu d'Othello ainsi que plusieurs agents IA, tous jouables via une interface graphique.

| Catégorie | Description | Statut |
| :--- | :--- | :--- |
| **Jeu de Base** | Implémentation complète des règles du jeu d’Othello. | ✔️ |
| **Agent MinMax** | Recherche complète jusqu’à une profondeur donnée. | ✔️ |
| **Agent Alpha-Beta** | Optimisation de MinMax (**élagage des branches inutiles**). | ✔️ |
| **Agent MCTS** | Exploration probabiliste basée sur des simulations (Monte Carlo Tree Search). | ✔️ |
| **Agent UCT** | Stratégie améliorée utilisant le score UCB pour équilibrer exploration/exploitation. | ✔️ |
| **Interface Graphique** | Visualisation du plateau et sélection d'agents (**Tkinter**). | ✔️ |
| **Analyse** | Génération automatique d’un graphique comparatif des performances. | ✔️ |

---

## 🧠 Algorithmes d’IA en Détail

Chacun de ces algorithmes est implémenté pour prendre des décisions optimales ou semi-optimales :

### 🔹 MinMax
Représente la recherche fondamentale dans l'arbre de jeu, explorant l'espace d'états jusqu'à une profondeur maximale définie.

### 🔹 Alpha-Beta Pruning
Une version optimisée de MinMax qui réduit significativement le facteur de branchement en **élaguant les sous-arbres** qui ne mèneront jamais à une meilleure solution.

### 🔹 MCTS (Monte Carlo Tree Search)
Une méthode de recherche arborescente stochastique qui utilise une exploration opportuniste basée sur des **simulations aléatoires** pour estimer la valeur des nœuds.

### 🔹 UCT (Upper Confidence Bound applied to Trees)
Une version avancée de MCTS qui utilise la formule **UCB** pour mieux équilibrer l'**Exploration** (tester de nouvelles stratégies) et l'**Exploitation** (privilégier les branches prometteuses).

---

## 📊 Analyse des Performances

Le projet est conçu pour évaluer l'efficacité des différentes stratégies.

L'analyse inclut la génération de graphiques (ex: `images/minmaxcourbe.png`) montrant l'impact des algorithmes sur :
* **Temps de calcul** (vitesse de prise de décision).
* **Nombre de nœuds explorés** (efficacité de l'élagage).
* **Impact de la profondeur de recherche** (pour MinMax et Alpha-Beta).

---

## 🖥️ Interface Utilisateur

L’interface graphique permet une interaction directe avec les agents IA implémentés :
* Affichage clair du plateau d'Othello.
* Sélection du type d’agent IA pour jouer contre un humain ou un autre agent.
* Observation des coups et des temps de réaction en temps réel.

> ⚠️ **Note Technique :** L'environnement d'exécution est **Python 3**. Pour l'interface graphique, j'ai utilisé le package **Tkinter**. 

### Exemple d’interface
![Capture de l’interface](images/interface.png)

---

## 📚 Compétences Techniques Démontrées

* **Intelligence Artificielle :** Maîtrise des algorithmes de recherche (MinMax, Alpha-Beta, MCTS, UCT) et théorie des jeux.
* **Python :** Conception d'une architecture modulaire, gestion d’événements et application des bonnes pratiques de codage.
* **Tkinter :** Conception et développement d'une interface graphique interactive.
* **Analyse de Performance :** Conception d'outils de mesure, traitement de données et visualisation de résultats (avec **Matplotlib**).