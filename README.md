# 🎮 Jeu de Labyrinthe - Puzzle Game

Un jeu de puzzle amusant où vous devez trouver le bon chemin pour atteindre la sortie en évitant les obstacles !

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📋 Description

Le jeu présente un damier de 5x5 cases. Votre objectif est de guider un pion du point de départ (🟢) vers l'arrivée (🎯) en sélectionnant la bonne séquence de mouvements, tout en évitant les murs.

### Caractéristiques

- ✅ **Interface graphique intuitive** avec Tkinter
- ✅ **Génération aléatoire** de niveaux
- ✅ **Animations fluides** des déplacements
- ✅ **Feedback visuel** (clignotement rouge en cas de collision)
- ✅ **Portable** - Aucune installation requise
- ✅ **Multiplateforme** - Fonctionne sur Windows, Mac et Linux
- ✅ **Léger** - Moins de 500 Ko

## 🎯 Comment Jouer

### Les 3 Zones de Jeu

1. **Zone 1 - Plateau de Jeu**
   - Grille de 5x5 cases (A-E, 1-5)
   - 🟢 Point de départ (vert)
   - 🎯 Point d'arrivée (rouge)
   - ⬛ Murs (obstacles)

2. **Zone 2 - Séquence de Mouvements**
   - Affiche les directions que vous avez sélectionnées
   - Cliquez sur une flèche pour la retirer
   - L'ordre des flèches = l'ordre d'exécution

3. **Zone 3 - Directions Disponibles**
   - Boutons avec flèches : ↑ ↓ ← →
   - Cliquez pour ajouter une direction à votre séquence
   - Les flèches utilisées deviennent grises

### Contrôles

- **▶ Exécuter** : Lance la simulation de vos mouvements
- **🔄 Reset** : Réinitialise votre séquence
- **🎲 Nouveau niveau** : Génère un nouveau puzzle

### Règles

1. Sélectionnez les flèches dans l'ordre pour créer votre chemin
2. Cliquez sur "Exécuter" pour tester votre séquence
3. Le pion se déplace case par case
4. Si le pion touche un mur : ❌ Clignotement rouge + Reset automatique
5. Si vous atteignez l'arrivée : ✅ Victoire !

## 🚀 Installation et Lancement

### Prérequis

- **Python 3.8 ou supérieur**
- Tkinter (inclus avec Python sur Windows et Mac)

### Option 1 : Exécution avec Python

```bash
# Cloner ou télécharger le projet
cd Game_Labirinthe

# Lancer le jeu
python labyrinthe.py
```

Ou sur Mac/Linux :
```bash
python3 labyrinthe.py
```

### Option 2 : Créer un Exécutable Standalone

Pour créer une version portable sans Python :

```bash
# Installer PyInstaller
pip install pyinstaller

# Générer l'exécutable
python build.py
```

L'exécutable sera créé dans le dossier `dist/`

#### Sur Windows
```bash
# Créer l'exécutable Windows
pyinstaller --onefile --windowed --name "Labyrinthe" labyrinthe.py
```

L'exécutable `Labyrinthe.exe` sera dans `dist/`

#### Sur Mac
```bash
# Créer l'application Mac
pyinstaller --onefile --windowed --name "Labyrinthe" labyrinthe.py
```

L'application `Labyrinthe.app` sera dans `dist/`

### Option 3 : Version Portable sur Clé USB

1. Installez **Python portable** sur votre clé USB :
   - Windows : [WinPython](https://winpython.github.io/)
   - Mac : Copiez Python.framework

2. Copiez le fichier `labyrinthe.py` sur la clé

3. Créez un fichier de lancement :

**Sur Windows** (`lancer.bat`) :
```batch
@echo off
python labyrinthe.py
pause
```

**Sur Mac/Linux** (`lancer.sh`) :
```bash
#!/bin/bash
python3 labyrinthe.py
```

## 📦 Structure du Projet

```
Game_Labirinthe/
│
├── labyrinthe.py      # Fichier principal du jeu
├── README.md          # Ce fichier
├── requirements.txt   # Dépendances Python (vide - Tkinter est inclus)
├── build.py           # Script pour créer les exécutables
└── dist/              # Dossier des exécutables générés
```

## 🛠️ Technologies Utilisées

- **Python 3.8+** - Langage de programmation
- **Tkinter** - Interface graphique (inclus avec Python)
- **PyInstaller** - Création d'exécutables (optionnel)

## 🎨 Captures d'Écran

Le jeu comprend :
- Une grille colorée avec des cases alternées
- Des marqueurs visuels clairs (🟢 🎯 ⬛)
- Des boutons de direction colorés
- Des animations fluides

## 🧩 Architecture du Code

### Classes Principales

1. **`Direction`** (Enum)
   - Gère les 4 directions : UP, DOWN, LEFT, RIGHT
   - Contient les symboles et deltas de mouvement

2. **`LevelGenerator`**
   - Génère des niveaux aléatoires jouables
   - Crée un chemin solution
   - Place des obstacles sans bloquer le chemin

3. **`GameLogic`**
   - Gère la logique du jeu
   - Validation des mouvements
   - Simulation des déplacements

4. **`GameGUI`**
   - Interface graphique complète
   - Gestion des événements
   - Animations

## 🔧 Personnalisation

Vous pouvez modifier facilement :

```python
# Dans la classe GameGUI
CELL_SIZE = 80          # Taille des cases (en pixels)
GRID_SIZE = 5           # Taille de la grille (5x5 par défaut)
animation_speed = 300   # Vitesse d'animation (en ms)

# Dans la méthode generate_level()
num_moves = 6           # Nombre de mouvements pour la solution
num_walls = 5           # Nombre d'obstacles
```

## 🐛 Dépannage

### Le jeu ne se lance pas

- Vérifiez que Python 3.8+ est installé : `python --version`
- Sur Linux, installez Tkinter : `sudo apt-get install python3-tk`

### L'exécutable ne fonctionne pas

- Réessayez de le générer avec PyInstaller
- Vérifiez les permissions d'exécution sur Mac/Linux : `chmod +x Labyrinthe`

### Erreur "ModuleNotFoundError"

- Tkinter est manquant. Réinstallez Python avec le support Tkinter

## 📝 Améliorations Futures

- [ ] Niveaux de difficulté (facile, moyen, difficile)
- [ ] Système de score et chronomètre
- [ ] Sauvegarde des meilleurs temps
- [ ] Mode éditeur de niveaux
- [ ] Sons et effets sonores
- [ ] Thèmes visuels personnalisables
- [ ] Support tactile pour tablettes

## 👨‍💻 Développement

Pour contribuer ou modifier le jeu :

1. Le code est entièrement commenté en français
2. Structure orientée objet claire
3. Séparation logique/interface
4. Facile à étendre

## 📄 Licence

Ce projet est sous licence MIT. Vous êtes libre de l'utiliser, le modifier et le distribuer.

## 🙏 Remerciements

Créé avec Python et Tkinter - Simple, efficace et multiplateforme !

---

**Amusez-vous bien ! 🎮**
