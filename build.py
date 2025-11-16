#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de build pour créer des exécutables standalone du jeu de labyrinthe.
Compatible Windows, Mac et Linux.
"""

import os
import sys
import platform
import subprocess


def print_header(message):
    """Affiche un en-tête formaté."""
    print("\n" + "=" * 60)
    print(f"  {message}")
    print("=" * 60 + "\n")


def check_pyinstaller():
    """Vérifie si PyInstaller est installé."""
    try:
        import PyInstaller
        print("✓ PyInstaller est installé")
        return True
    except ImportError:
        print("✗ PyInstaller n'est pas installé")
        print("\nPour l'installer, exécutez :")
        print("  pip install pyinstaller")
        print("  ou")
        print("  pip3 install pyinstaller")
        return False


def build_executable():
    """Crée l'exécutable pour la plateforme actuelle."""
    system = platform.system()
    print(f"Système détecté : {system}")
    print(f"Architecture : {platform.machine()}")

    # Nom de l'exécutable
    app_name = "Labyrinthe"

    # Commande PyInstaller de base
    command = [
        "pyinstaller",
        "--onefile",           # Un seul fichier
        "--windowed",          # Pas de console
        "--name", app_name,    # Nom de l'exécutable
        "--clean",             # Nettoyer avant de build
        "labyrinthe.py"        # Fichier source
    ]

    # Options spécifiques par plateforme
    if system == "Darwin":  # Mac
        print("\n🍎 Création de l'application Mac...")
        # Ajouter une icône si disponible
        # command.extend(["--icon", "icon.icns"])
    elif system == "Windows":
        print("\n🪟 Création de l'exécutable Windows...")
        # Ajouter une icône si disponible
        # command.extend(["--icon", "icon.ico"])
    else:  # Linux
        print("\n🐧 Création de l'exécutable Linux...")

    print("\nCommande PyInstaller :")
    print(" ".join(command))
    print()

    # Exécuter PyInstaller
    try:
        result = subprocess.run(command, check=True, capture_output=False)

        print_header("✅ BUILD RÉUSSI !")

        # Afficher l'emplacement de l'exécutable
        if system == "Darwin":
            print(f"Application créée : dist/{app_name}.app")
            print(f"\nPour lancer : open dist/{app_name}.app")
        elif system == "Windows":
            print(f"Exécutable créé : dist\\{app_name}.exe")
            print(f"\nPour lancer : .\\dist\\{app_name}.exe")
        else:
            print(f"Exécutable créé : dist/{app_name}")
            print(f"\nPour lancer : ./dist/{app_name}")

        print("\n💡 L'exécutable est standalone et peut être copié sur une clé USB !")

        return True

    except subprocess.CalledProcessError as e:
        print_header("❌ ERREUR LORS DU BUILD")
        print(f"Code d'erreur : {e.returncode}")
        return False
    except Exception as e:
        print_header("❌ ERREUR")
        print(f"Erreur inattendue : {e}")
        return False


def clean_build_files():
    """Nettoie les fichiers de build temporaires."""
    import shutil

    dirs_to_clean = ["build", "__pycache__"]
    files_to_clean = ["*.spec"]

    print("\n🧹 Nettoyage des fichiers temporaires...")

    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            try:
                shutil.rmtree(dir_name)
                print(f"  ✓ Supprimé : {dir_name}/")
            except Exception as e:
                print(f"  ✗ Erreur lors de la suppression de {dir_name}: {e}")

    # Nettoyer les fichiers .spec
    for file in os.listdir("."):
        if file.endswith(".spec"):
            try:
                os.remove(file)
                print(f"  ✓ Supprimé : {file}")
            except Exception as e:
                print(f"  ✗ Erreur lors de la suppression de {file}: {e}")


def main():
    """Point d'entrée principal."""
    print_header("🎮 BUILD DU JEU DE LABYRINTHE")

    # Vérifier que le fichier source existe
    if not os.path.exists("labyrinthe.py"):
        print("❌ Erreur : labyrinthe.py introuvable !")
        print("Assurez-vous d'exécuter ce script depuis le dossier du projet.")
        sys.exit(1)

    # Vérifier PyInstaller
    if not check_pyinstaller():
        sys.exit(1)

    print("\n📦 Début du build...")

    # Créer l'exécutable
    success = build_executable()

    if success:
        # Proposer de nettoyer
        response = input("\n🧹 Voulez-vous nettoyer les fichiers temporaires ? (o/N) : ")
        if response.lower() in ['o', 'y', 'oui', 'yes']:
            clean_build_files()
            print("\n✓ Nettoyage terminé !")

        print("\n" + "=" * 60)
        print("  ✨ BUILD TERMINÉ AVEC SUCCÈS !")
        print("=" * 60)
        print("\nVotre jeu est prêt à être distribué ! 🎉")
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
