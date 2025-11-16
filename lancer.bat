@echo off
REM Script de lancement pour Windows
REM Double-cliquez sur ce fichier pour lancer le jeu

echo ========================================
echo    Jeu de Labyrinthe - Lancement
echo ========================================
echo.

REM Vérifier si Python est installé
python --version >nul 2>&1
if errorlevel 1 (
    echo ERREUR: Python n'est pas installe ou n'est pas dans le PATH
    echo.
    echo Telecharger Python depuis: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo Lancement du jeu...
echo.
python labyrinthe.py

if errorlevel 1 (
    echo.
    echo ERREUR: Le jeu s'est termine avec une erreur
    echo.
    pause
)

exit /b 0
