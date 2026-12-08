import time

import pygame
from entites import Entite, Equipe
from pygame import Surface


class Unite(Entite):
    def __init__(self, equipe: Equipe, taille: int, pv_max: int, vitesse: int, degats: int, portee: int, duree_attaque: float) -> None:
        super().__init__(equipe, taille, pv_max)

        self.vitesse = vitesse

        self.degats = degats
        self.portee = portee

        self.duree_attaque = duree_attaque
        self.en_attaque = False
        self.debut_attaque = -1

        self.cible: Entite | None = None

    def prendre_degats(self, degats: int, origine: "Entite | None" = None) -> None:
        super().prendre_degats(degats, origine)

        if not origine:
            return

        if not self.cible:
            self.cible = origine
            return

        if origine.taille >= self.cible.taille:
            self.cible = origine

    def update_ciblage(self, entites: list[Entite]) -> None:
        if self.cible:
            return

        distance_min = float("inf")
        cible_min = None

        for entite in entites:
            if entite == self or entite.equipe == self.equipe:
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

        distance = self.distance_to(self.cible)
        if distance > self.portee - (self.taille // 2):
            direction = (self.cible.position - self.position).normalize()
            self.position += direction * self.vitesse * t
        else:
            if not self.en_attaque:
                self.en_attaque = True
                self.debut_attaque = time.time()

        if self.en_attaque:
            now = time.time()
            if now - self.debut_attaque < self.duree_attaque:
                return

            if self.distance_to(self.cible) > self.portee:
                return

            self.en_attaque = False
            self.debut_attaque = -1

            self.cible.pv -= self.degats
            if not self.cible.est_vivant():
                self.cible = None

    def dessiner(self, surface: Surface) -> None:
        super().dessiner(surface)
        pygame.draw.circle(surface, self.equipe.couleur, self.position, self.taille // 2)
