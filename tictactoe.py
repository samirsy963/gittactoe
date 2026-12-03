"""
Description : Apprendre Git
Auteurs : Gabriel De Lannes Guerreiro
 Samir Al Bndakji
Date : 03.12.2026
Version : 0.1.0
"""


def afficher_grille(grille):
    print(f" {grille[0]} | {grille[1]} | {grille[2]} ")
    print("---+---+---")
    print(f" {grille[3]} | {grille[4]} | {grille[5]} ")
    print("---+---+---")
    print(f" {grille[6]} | {grille[7]} | {grille[8]} ")

def demande_position(joueur):
    while True:

        saisie = input(f"Joueur {joueur} entrez un numéro de case de 1 à 9: ")

        saisie = saisie.lstrip().rstrip()

        if saisie in {"1", "2", "3", "4", "5", "6", "7", "8", "9"}:
            return saisie

        print("Erreur : veuillez entrer uniquement un chiffre de 1 à 9.")


def main():
    print("Bienvenue au Tic-Tac-Toe (2 joueurs) ! Alignez 3 symboles pour gagner.")
    grille = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
    joueur = 1

    is_game_playing=True

    while is_game_playing:
        afficher_grille(grille)
        selection = input(f"Joueur {joueur} entrez un numéro de case de 1 à 9: ")
        print(f"Vous avez sélectionné {selection}")
        if selection=="q":
            is_game_playing=False
        joueur = 2 if joueur == 1 else 1


if __name__ == "__main__":
    main()

