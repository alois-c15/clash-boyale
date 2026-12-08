import pygame
from pygame import Surface

from entites import Entite


class Unite(Entite):
    def __init__(self, taille: int, pv_max: int, vitesse: int, portee: int) -> None:
        super().__init__(taille, pv_max)

        self.vitesse = vitesse
        self.portee = portee

        self.cible: Entite | None = None

    def update_ciblage(self, entites: list[Entite]) -> None:
        if self.cible:
            return

        distance_min = float("inf")
        cible_min = None

        for entite in entites:
            if entite == self:
                continue

            distance = self.position.distance_to(entite.position)

            if distance < distance_min:
                distance_min = distance
                cible_min = entite

            if cible_min:
                self.cible = cible_min
                print(self.cible)

    def update_attaque(self, t: float) -> None:
        if not self.cible:
            return

        distance = self.position.distance_to(self.cible.position)
        distance_contact = distance - self.taille - self.cible.taille

        if distance_contact > self.portee - (self.taille // 2):
            direction = (self.cible.position - self.position).normalize()
            self.position += direction * self.vitesse * t

    def dessiner(self, surface: Surface) -> None:
        pygame.draw.circle(surface, "white", self.position, self.taille // 2)
