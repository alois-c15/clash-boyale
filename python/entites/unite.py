import pygame
from pygame import Surface

from entites import Entite


class Unite(Entite):
    def __init__(self, taille: int, pv_max: int) -> None:
        super().__init__(taille, pv_max)

    def update_ciblage(self, entites: list[Entite]) -> None:
        pass

    def update_attaque(self, t: float) -> None:
        pass

    def dessiner(self, surface: Surface) -> None:
        pygame.draw.circle(surface, "white", self.position, self.taille // 2)
