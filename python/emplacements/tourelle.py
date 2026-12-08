import time

from entites import Entite, Equipe
from projectiles import Projectile

from emplacements import Emplacement


class Tourelle(Emplacement):
    def __init__(self, equipe: Equipe, taille: int, pv_max: int, degats: int, portee: int, taille_projectile: int, vitesse_projectile: int, delais_tir: float) -> None:
        super().__init__(equipe, taille, pv_max)

        self.degats = degats
        self.portee = portee

        self.taille_projectile = taille_projectile
        self.vitesse_projectile = vitesse_projectile

        self.delais_tir = delais_tir
        self.dernier_tir = -1

        self.cible: Entite | None = None

    def update_ciblage(self, entites: list[Entite]) -> None:
        if self.cible:
            if self.distance_to(self.cible) > self.portee:
                self.cible = None
            return

        distance_min = float("inf")
        cible_min = None

        for entite in entites:
            if entite == self or entite.equipe == self.equipe:
                continue

            distance = self.distance_to(entite)
            if distance > self.portee:
                continue

            if distance < distance_min:
                distance_min = distance
                cible_min = entite

        if cible_min:
            self.cible = cible_min

    def update_attaque(self, t: float) -> None:
        if not self.cible:
            return

        if not self.cible.est_vivant():
            self.cible = None
            return

        now = time.time()
        if now - self.dernier_tir < self.delais_tir:
            return

        if self.distance_to(self.cible) > self.portee:
            return

        self.dernier_tir = now
        Projectile(self.equipe, self.position, self.cible.position, self.taille_projectile, self.vitesse_projectile, self.degats)
