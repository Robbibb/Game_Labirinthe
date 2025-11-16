# 🚀 Guide Rapide - Jeu de Labyrinthe

## Lancement en 30 secondes

### Sur Windows

1. Double-cliquez sur `lancer.bat`

   **OU**

2. Ouvrez un terminal et tapez :
   ```cmd
   python labyrinthe.py
   ```

### Sur Mac / Linux

1. Ouvrez un terminal dans le dossier du jeu

2. Tapez :
   ```bash
   python3 labyrinthe.py
   ```

   **OU** (si le script est exécutable) :
   ```bash
   ./lancer.sh
   ```

---

## 🎮 Comment Jouer en 3 Étapes

### Étape 1 : Observez le plateau
- 🟢 = Votre point de départ
- 🎯 = Votre objectif
- ⬛ = Murs (obstacles à éviter)

### Étape 2 : Créez votre chemin
- Cliquez sur les flèches en bas (Zone 3) pour construire votre séquence
- Les flèches apparaissent dans l'ordre au milieu (Zone 2)
- Pour retirer une flèche : cliquez dessus dans la Zone 2

### Étape 3 : Testez !
- Cliquez sur **▶ Exécuter**
- Regardez votre pion se déplacer
- Si vous touchez un mur : ❌ Recommencez !
- Si vous atteignez le but : ✅ Bravo !

---

## 🔧 Astuces

### Pour recommencer
- **🔄 Reset** : Efface votre séquence actuelle
- **🎲 Nouveau niveau** : Génère un nouveau puzzle

### Stratégie gagnante
1. Comptez le nombre de cases entre le départ et l'arrivée
2. Identifiez les obstacles sur le chemin
3. Trouvez un chemin alternatif
4. Construisez votre séquence étape par étape

### Nombre de flèches
Le jeu vous donne toujours le bon nombre de flèches (+ quelques extras pour vous tromper 😉)

---

## ⚡ Raccourcis Clavier

*Note : Version actuelle = clic souris uniquement*

Améliorations futures :
- Touches fléchées pour ajouter des directions
- Espace pour exécuter
- R pour reset

---

## 🐛 Problèmes Courants

### "Python n'est pas reconnu..."
➜ Installez Python depuis [python.org](https://www.python.org/downloads/)

### La fenêtre ne s'affiche pas
➜ Sur Linux : `sudo apt-get install python3-tk`

### Le jeu se ferme immédiatement
➜ Lancez depuis un terminal pour voir les erreurs

---

## 📦 Version Portable (Clé USB)

### Méthode 1 : Avec Python
1. Copiez tout le dossier sur votre clé USB
2. Assurez-vous que Python est installé sur l'ordinateur cible
3. Lancez `lancer.bat` (Windows) ou `lancer.sh` (Mac/Linux)

### Méthode 2 : Exécutable Standalone
1. Générez l'exécutable avec `python build.py`
2. Copiez uniquement le fichier dans `dist/` sur votre clé USB
3. Double-cliquez pour jouer (aucune installation requise !)

---

## 🎯 Objectifs du Jeu

- **Niveau Facile** : 4-5 mouvements, peu d'obstacles
- **Niveau Moyen** : 6-7 mouvements, obstacles stratégiques
- **Niveau Difficile** : 8+ mouvements, labyrinthe complexe

*(Actuellement, les niveaux sont générés aléatoirement)*

---

## 💡 Le Saviez-Vous ?

- Le jeu génère des niveaux **toujours solvables**
- Chaque partie est **unique**
- Le code fait moins de **500 lignes** de Python pur
- **Aucune connexion Internet** requise
- Compatible **Windows 7+, macOS 10.12+, Linux**

---

**Amusez-vous bien ! 🎉**

Si vous avez des questions, consultez le README.md complet.
