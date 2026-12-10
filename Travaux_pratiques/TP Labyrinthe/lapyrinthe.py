import pygame
from pygame.locals import *
import random

# -----------------------------
# Classe Cellule
# -----------------------------
class Cellule:
    def __init__(self, mur_nord=True, mur_est=True, mur_sud=True, mur_ouest=True):
        self.murs = {'N': mur_nord, 'E': mur_est, 'S': mur_sud, 'O': mur_ouest}

# -----------------------------
# Classe Labyrinthe
# -----------------------------
class Labyrinthe:

    def __init__(self, hauteur, largeur):
        self.hauteur = hauteur
        self.largeur = largeur
        self.grille = self.construire_grille(hauteur, largeur)

    # construction de la grille initiale (tous les murs)
    def construire_grille(self, h, l):
        grille = []
        for i in range(h):
            ligne = []
            for j in range(l):
                ligne.append(Cellule(True, True, True, True))
            grille.append(ligne)
        return grille

    # ---------------------------------
    # affichage graphique
    # ---------------------------------
    def afficher(self, c):
        for i in range(self.hauteur):
            for j in range(self.largeur):

                cellule = self.grille[i][j]

                # mur nord
                if cellule.murs['N']:
                    pygame.draw.line(
                        screen,
                        (0, 0, 0),
                        (c*j, c*i),
                        (c*(j+1), c*i),
                        2
                    )

                # mur est
                if cellule.murs['E']:
                    pygame.draw.line(
                        screen,
                        (0, 0, 0),
                        (c*(j+1), c*i),
                        (c*(j+1), c*(i+1)),
                        2
                    )

                # mur sud
                if cellule.murs['S']:
                    pygame.draw.line(
                        screen,
                        (0, 0, 0),
                        (c*j, c*(i+1)),
                        (c*(j+1), c*(i+1)),
                        2
                    )

                # mur ouest
                if cellule.murs['O']:
                    pygame.draw.line(
                        screen,
                        (0, 0, 0),
                        (c*j, c*i),
                        (c*j, c*(i+1)),
                        2
                    )

    # ---------------------------------
    # création d'un passage
    # ---------------------------------
    def creer_passage(self, i1, j1, i2, j2):

        # passage horizontal
        if i1 == i2:
            if j1 < j2:
                self.grille[i1][j1].murs['E'] = False
                self.grille[i2][j2].murs['O'] = False
            else:
                self.grille[i1][j1].murs['O'] = False
                self.grille[i2][j2].murs['E'] = False

        # passage vertical
        else:
            if i1 < i2:
                self.grille[i1][j1].murs['S'] = False
                self.grille[i2][j2].murs['N'] = False
            else:
                self.grille[i1][j1].murs['N'] = False
                self.grille[i2][j2].murs['S'] = False

    # ---------------------------------
    # génération récursive
    # ---------------------------------
    def creer_labyrinthe(self, i, j, di, dj):

        # cas de base : ligne ou colonne
        if di == 1:
            for k in range(dj - 1):
                self.creer_passage(i, j+k, i, j+k+1)
            return

        if dj == 1:
            for k in range(di - 1):
                self.creer_passage(i+k, j, i+k+1, j)
            return

        # division verticale
        if di >= dj:

            c = random.randint(1, di-1)

            self.creer_labyrinthe(i, j, c, dj)
            self.creer_labyrinthe(i+c, j, di-c, dj)

            passage = random.randint(0, dj-1)
            self.creer_passage(i+c-1, j+passage, i+c, j+passage)

        # division horizontale
        else:

            c = random.randint(1, dj-1)

            self.creer_labyrinthe(i, j, di, c)
            self.creer_labyrinthe(i, j+c, di, dj-c)

            passage = random.randint(0, di-1)
            self.creer_passage(i+passage, j+c-1, i+passage, j+c)

# -----------------------------
# Constantes
# -----------------------------
hauteur_laby = 20
largeur_laby = 20
cote_cellule = 20

taille_ecran = (
    largeur_laby * cote_cellule,
    hauteur_laby * cote_cellule
)

# -----------------------------
# Instanciation d'un labyrinthe et génération
# -----------------------------
laby = Labyrinthe(hauteur_laby, largeur_laby)
laby.creer_labyrinthe(0, 0, hauteur_laby, largeur_laby)

# -----------------------------
# Initialisation pygame
# -----------------------------
pygame.init()

screen = pygame.display.set_mode(taille_ecran)
pygame.display.set_caption("Génération d'un labyrinthe")
screen.fill((255, 255, 255))

laby.afficher(cote_cellule)

# -----------------------------
# Boucle principale
# -----------------------------
continuer = True

while continuer:
    for evenement in pygame.event.get():
        if evenement.type == pygame.QUIT:
            continuer = False

    pygame.display.flip()

pygame.quit()
