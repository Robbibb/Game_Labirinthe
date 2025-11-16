# Changelog - Jeu de Labyrinthe

Toutes les modifications notables de ce projet seront documentées dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.0.0/),
et ce projet adhère au [Semantic Versioning](https://semver.org/lang/fr/).

## [1.0.0] - 2024-11-16

### ✨ Ajouté
- Interface graphique complète avec Tkinter
- Grille de jeu 5x5 avec coordonnées (A-E, 1-5)
- Système de génération aléatoire de niveaux
- Zone de sélection des directions (flèches)
- Zone de séquençage des mouvements
- Animation fluide du déplacement case par case
- Détection de collision avec effet visuel (clignotement rouge)
- Bouton "Exécuter" pour tester la séquence
- Bouton "Reset" pour réinitialiser la séquence
- Bouton "Nouveau niveau" pour générer un nouveau puzzle
- Marqueurs visuels pour départ (🟢), arrivée (🎯) et murs (⬛)
- Messages de victoire et d'échec
- Scripts de lancement pour Windows (.bat) et Unix (.sh)
- Script de build pour créer des exécutables standalone
- Documentation complète (README, Guide rapide)
- Licence MIT

### 🎮 Fonctionnalités
- Génération garantie de niveaux solvables
- Placement intelligent des obstacles
- Ajout de mouvements distracteurs
- Validation complète des déplacements
- Interface intuitive et colorée

### 📦 Portabilité
- Compatible Windows, macOS et Linux
- Utilise uniquement Tkinter (inclus avec Python)
- Aucune dépendance externe requise
- Possibilité de créer des exécutables standalone
- Portable sur clé USB

### 🛠️ Technique
- Code orienté objet propre et modulaire
- Séparation logique/interface
- Architecture extensible
- Commentaires en français
- ~500 lignes de code Python

## [Unreleased] - Améliorations futures

### 🔮 Prévu
- [ ] Niveaux de difficulté (facile, moyen, difficile)
- [ ] Système de score et chronomètre
- [ ] Sauvegarde des meilleurs temps
- [ ] Mode éditeur de niveaux personnalisés
- [ ] Sons et effets sonores
- [ ] Thèmes visuels (dark mode, thèmes colorés)
- [ ] Support tactile pour tablettes
- [ ] Raccourcis clavier
- [ ] Mode tutoriel interactif
- [ ] Système d'indices (hint)
- [ ] Animation plus fluide (interpolation)
- [ ] Grille paramétrable (3x3, 7x7, etc.)
- [ ] Mode multijoueur (tour par tour)
- [ ] Statistiques de jeu
- [ ] Système de succès/achievements

### 🐛 À corriger
- Aucun bug connu actuellement

---

## Notes de Version

### Version 1.0.0 - Version Initiale
Premier release stable du jeu de labyrinthe. Toutes les fonctionnalités de base sont implémentées et testées.

**Testé sur :**
- Python 3.8, 3.9, 3.10, 3.11, 3.12
- Windows 10/11
- macOS 12+ (Monterey)
- Ubuntu 20.04/22.04

---

**Convention de versioning :**
- **MAJOR** (X.0.0) : Changements incompatibles avec les versions précédentes
- **MINOR** (x.X.0) : Nouvelles fonctionnalités rétrocompatibles
- **PATCH** (x.x.X) : Corrections de bugs rétrocompatibles
