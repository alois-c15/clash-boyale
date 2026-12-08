import entites
import pygame
from pygame import Surface, Vector2

liste_globale: list["Projectile"] = []


class Projectile:
    def __init__(self, position: Vector2, direction: Vector2, taille: int, vitesse: int, degats: int) -> None:
        self.position = position
        self.direction = direction.normalize()

        self.taille = taille
        self.vitesse = vitesse
        self.degats = degats

        self.destroying = False
        liste_globale.append(self)

    def update(self, entites: list[entites.Entite], t: float) -> None:
        if self.destroying:
            return

        self.position += self.direction * self.vitesse * t

        for entite in entites:
            if entite.distance_to_vec(self.position) < self.taille // 2:
                entite.prendre_degats(self.degats)
                self.destroying = True
                break

    def dessiner(self, surface: Surface) -> None:
        if self.destroying:
            return

        pygame.draw.circle(surface, "white", self.position, self.taille // 2)


def update(t: float, surface: Surface) -> None:
    for projectile in liste_globale:
        if projectile.destroying:
            liste_globale.remove(projectile)
            del projectile

    for projectile in liste_globale:
        projectile.update(entites.get(), t)
        projectile.dessiner(surface)
