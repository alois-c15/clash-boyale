import pygame
from pygame import Color, Surface


def get_couleur_case(x: int, y: int) -> Color:
    if (x + y) % 2 == 0:
        return Color(35, 215, 0)
    return Color(45, 205, 0)


class Grille:
    HAUTEUR: int = 15
    LARGEUR: int = 32
    TAILLE_CASE: int = 40

    def dessiner(self, surface: Surface) -> None:
        for x in range(self.LARGEUR):
            for y in range(self.HAUTEUR):
                couleur = get_couleur_case(x, y)
                rect = pygame.Rect(x * self.TAILLE_CASE, y * self.TAILLE_CASE, self.TAILLE_CASE, self.TAILLE_CASE)

                pygame.draw.rect(surface, couleur, rect)
