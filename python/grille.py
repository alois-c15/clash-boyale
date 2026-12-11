import pygame
from pygame import Color, Surface, Vector2


def get_couleur_case(x: int, y: int) -> Color:
    if (x + y) % 2 == 0:
        return Color(35, 215, 0)
    return Color(45, 205, 0)


class Grille:
    HAUTEUR: int = 15
    LARGEUR: int = 32
    TAILLE_CASE: int = 40

    def __init__(self) -> None:
        self.cases_actives: list[Vector2] = []

    def vers_case(self, position: Vector2) -> Vector2:
        p = Vector2(0, 0)
        p.x = position.x // self.TAILLE_CASE
        p.y = position.y // self.TAILLE_CASE

        return p

    def vers_centre_case(self, position: Vector2) -> Vector2:
        p_case = Vector2(0, 0)
        p_case.x = (position.x // self.TAILLE_CASE) * self.TAILLE_CASE + self.TAILLE_CASE // 2
        p_case.y = (position.y // self.TAILLE_CASE) * self.TAILLE_CASE + self.TAILLE_CASE // 2

        return p_case

    def ajouter_actif(self, vector: Vector2) -> None:
        self.cases_actives.append(vector)

    def get_cote(self, position: Vector2) -> int:
        print(abs(position.x), self.LARGEUR * self.TAILLE_CASE // 2)
        return -1 if abs(position.x) < self.LARGEUR * self.TAILLE_CASE // 2 else 1

    def reset_actifs(self) -> None:
        self.cases_actives.clear()

    def dessiner(self, surface: Surface) -> None:
        for x in range(self.LARGEUR):
            for y in range(self.HAUTEUR):
                couleur = get_couleur_case(x, y)
                if Vector2(x, y) in self.cases_actives:
                    couleur = Color(75, 255, 0)

                rect = pygame.Rect(x * self.TAILLE_CASE, y * self.TAILLE_CASE, self.TAILLE_CASE, self.TAILLE_CASE)

                pygame.draw.rect(surface, couleur, rect)
