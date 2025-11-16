#!/bin/bash
# Script de lancement pour Mac et Linux
# Rendez ce fichier exécutable : chmod +x lancer.sh

echo "========================================"
echo "   Jeu de Labyrinthe - Lancement"
echo "========================================"
echo ""

# Vérifier si Python est installé
if ! command -v python3 &> /dev/null; then
    echo "ERREUR: Python 3 n'est pas installé"
    echo ""
    echo "Sur Mac: brew install python3"
    echo "Sur Ubuntu/Debian: sudo apt-get install python3"
    echo ""
    exit 1
fi

echo "Lancement du jeu..."
echo ""

# Lancer le jeu
python3 labyrinthe.py

exit_code=$?

if [ $exit_code -ne 0 ]; then
    echo ""
    echo "ERREUR: Le jeu s'est terminé avec une erreur (code: $exit_code)"
    echo ""
fi

exit $exit_code
