#!/usr/bin/env python3
"""
Description : Jeu de tic-tac-toe en ligne de commande pour deux joueurs.
Auteurs     : Samir Al Bndakji, Gabriel De Lannes Guerreiro
Date        : 2026-12-03
Version     : 0.2.0
"""


def afficher_grille(grille):
    print(f" {grille[0]} | {grille[1]} | {grille[2]} ")
    print("---+---+---")
    print(f" {grille[3]} | {grille[4]} | {grille[5]} ")
    print("---+---+---")
    print(f" {grille[6]} | {grille[7]} | {grille[8]} ")


def demande_position(joueur, grille):
    while True:
        saisie = input(f"Joueur {joueur} entrez un numéro de case de 1 à 9: ")
        saisie = saisie.lstrip().rstrip()
        if saisie in {"1", "2", "3", "4", "5", "6", "7", "8", "9"}:
            index = int(saisie) - 1
            if grille[index] not in {"X", "0"}:
                return index
            print("Erreur : cette case est déjà occupée.")
        else:
            print("Erreur : veuillez entrer un chiffre valide entre 1 et 9.")


def verifie_victoire(grille, symbole):
    combinaisons = [
        # Lignes
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        # Colonnes
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        # Diagonales
        (0, 4, 8),
        (2, 4, 6),
    ]
    for a, b, c in combinaisons:
        if grille[a] == symbole and grille[b] == symbole and grille[c] == symbole:
            return True
    return False


def grille_pleine(grille):
    for case in grille:
        if case not in {"X", "0"}:
            return False
    return True


def main():
    print("Bienvenue au Tic-Tac-Toe (2 joueurs) ! Alignez 3 symboles pour gagner.")
    grille = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
    joueur = 1

    while True:
        afficher_grille(grille)
        symbole = "X" if joueur == 1 else "0"
        index = demande_position(joueur, grille)
        grille[index] = symbole

        if verifie_victoire(grille, symbole):
            afficher_grille(grille)
            print(f"Le joueur {joueur} a gagné")
            break

        if grille_pleine(grille):
            afficher_grille(grille)
            print("Match nul")
            break

        joueur = 2 if joueur == 1 else 1


if __name__ == "__main__":
    main()