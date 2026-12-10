# Tic-Tac-Toe - Notes et réponses

## Partie 7 : Créer une branche
- Au début avec `git branch`, on voit juste `main`. L'étoile `*` montre la branche active.
- Avec `git switch -c victoire`, la première ligne de `git status` dit `On branch victoire`.

## Partie 9 : Pousser la branche sur GitHub
- `main` et `origin/main` sont sur l'ancien commit, et `victoire` a 1 commit d'avance.
- `git push` tout seul refuse parce que `victoire` n'existe pas encore sur GitHub / n'a pas d'upstream.
- Sur `main` sur GitHub, `tictactoe.py` n'a pas encore les conditions de victoire vu que la PR n'est pas encore mergée.

## Partie 10 : Créer la Pull Request
- Dans l'onglet **Commits**, on voit combien de commits sont dans la PR.
- Dans **Files changed**, les lignes vertes sont ajoutées et les lignes rouges sont supprimées.

## Partie 11 : Relecture et merge
- `victoire` est ma branche en local, et `origin/victoire` est la branche sur GitHub.
- Quand on fait un `git push` après des modifs, la PR se met à jour toute seule, pas besoin d'en refaire une.
- Après le merge, `main` sur GitHub a bien le nouveau code de `tictactoe.py`.

## Partie 12 : Refactoriser le match nul
- `grille_pleine()` vérifie jusqu'à 9 cases à chaque appel, et peut être appelée jusqu'à 9 fois dans une partie.
- 1. Max 9 coups dans une partie.
- 2. On peut juste compter les coups joués (`coups += 1`) sans reparcourir la grille.
- 3. Du coup on n'a plus besoin de `grille_pleine()` : on teste la victoire d'abord, puis si `coups == 9` c'est match nul.

## Partie 13 : Refactoriser la victoire
- 1. Il y a 8 alignements possibles : lignes `1-2-3`, `4-5-6`, `7-8-9`, colonnes `1-4-7`, `2-5-8`, `3-6-9`, diagonales `1-5-9`, `3-5-7`.
- 2. Après un coup, seuls les alignements qui contiennent la case jouée peuvent changer :
  - Case 5 : `4-5-6`, `2-5-8`, `1-5-9`, `3-5-7`
  - Case 1 : `1-2-3`, `1-4-7`, `1-5-9`
  - Case 2 : `1-2-3`, `2-5-8`
- 3. On regarde seulement pour le joueur qui vient de jouer, et au max 4 alignements par coup.
