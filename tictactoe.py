#!/usr/bin/env python3
"""
Description : Jeu de tic-tac-toe en ligne de commande pour deux joueurs.
Auteurs     : Samir Al Bndakji, Gabriel De Lannes Guerreiro
Date        : 2026-12-03
Version     : 0.4.0
"""

MAX_COUPS = 9

ALIGNEMENTS_PAR_CASE = {
    0: [(0, 1, 2), (0, 3, 6), (0, 4, 8)],
    1: [(0, 1, 2), (1, 4, 7)],
    2: [(0, 1, 2), (2, 5, 8), (2, 4, 6)],
    3: [(3, 4, 5), (0, 3, 6)],
    4: [(3, 4, 5), (1, 4, 7), (0, 4, 8), (2, 4, 6)],
    5: [(3, 4, 5), (2, 5, 8)],
    6: [(6, 7, 8), (0, 3, 6), (2, 4, 6)],
    7: [(6, 7, 8), (1, 4, 7)],
    8: [(6, 7, 8), (2, 5, 8), (0, 4, 8)],
}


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


def verifie_victoire(grille, symbole, dernier_index):
    for a, b, c in ALIGNEMENTS_PAR_CASE[dernier_index]:
        if grille[a] == symbole and grille[b] == symbole and grille[c] == symbole:
            return True
    return False


def main():
    print("Bienvenue au Tic-Tac-Toe (2 joueurs) ! Alignez 3 symboles pour gagner.")
    grille = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
    joueur = 1
    coups = 0

    while True:
        afficher_grille(grille)
        symbole = "X" if joueur == 1 else "0"
        index = demande_position(joueur, grille)
        grille[index] = symbole
        coups += 1

        if verifie_victoire(grille, symbole, index):
            afficher_grille(grille)
            print(f"Le joueur {joueur} a gagné")
            break

        if coups == MAX_COUPS:
            afficher_grille(grille)
            print("Match nul")
            break

        joueur = 2 if joueur == 1 else 1


if __name__ == "__main__":
    main()