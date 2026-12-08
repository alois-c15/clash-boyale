import time

import entites
import pygame
from pygame import Surface, Vector2
from pygame.color import Color

liste_globale: list["Projectile"] = []


class Projectile:
    DISTANCE_MAX: int = 300
    HAUTEUR_MAX: int = 50
    TEMPS_INACTIF: float = 2

    def __init__(self, equipe: entites.Equipe, origine: Vector2, cible: Vector2, taille: int, vitesse: int, degats: int) -> None:
        self.equipe = equipe

        self.position = origine.copy()
        self.origine = origine.copy()

        self.cible = cible
        self.direction = (self.cible - self.position).normalize()

        self.taille = taille
        self.vitesse = vitesse
        self.degats = degats

        self.hauteur = self.position.y

        self.destroying = False

        self.inactif = False
        self.debut_inactif = 0

        liste_globale.append(self)

    def update(self, entites: list[entites.Entite], t: float) -> None:
        if self.destroying:
            return

        if self.inactif:
            if time.time() - self.debut_inactif > self.TEMPS_INACTIF:
                self.destroying = True
            return

        distance_parcourue = self.origine.distance_to(self.position)

        distance_max = self.origine.distance_to(self.cible)
        distance_max = min(distance_max, self.DISTANCE_MAX)

        alpha = distance_parcourue / distance_max
        alpha = max(0, min(alpha, 1))

        facteur_vitesse = 0.6 + 0.8 * abs(2 * alpha - 1)
        facteur_vitesse = max(0, min(facteur_vitesse, 1))

        self.hauteur = 4 * self.HAUTEUR_MAX * alpha * (1 - alpha)

        if alpha >= 1:
            self.inactif = True
            self.debut_inactif = time.time()

            return

        self.position += self.direction * self.vitesse * facteur_vitesse * t

        if self.hauteur > self.HAUTEUR_MAX // 4:
            return

        for entite in entites:
            if entite.equipe == self.equipe:
                continue

            if entite.distance_to_vec(self.position) < self.taille // 2:
                entite.prendre_degats(self.degats)
                self.destroying = True
                break

    def dessiner(self, surface: Surface) -> None:
        if self.destroying:
            return

        if self.inactif:
            pygame.draw.circle(surface, Color(75, 75, 75), self.position, self.taille // 2)
            return

        overlay = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
        pygame.draw.circle(overlay, Color(0, 0, 0, 75), self.position, int(self.taille * (1 - 0.65 * self.hauteur / self.HAUTEUR_MAX)))

        pygame.draw.circle(surface, "white", (self.position.x, self.position.y - self.hauteur), self.taille // 2)
        surface.blit(overlay)


def update(t: float, surface: Surface) -> None:
    for projectile in liste_globale:
        if projectile.destroying:
            liste_globale.remove(projectile)
            del projectile

    for projectile in liste_globale:
        projectile.update(entites.get(), t)
        projectile.dessiner(surface)
