from dataclasses import dataclass
from typing import TypeVar

import pygame
from pygame import Color, Surface, Vector2


@dataclass
class Equipe:
    nom: str
    couleur: Color
    cote: int

    def __hash__(self) -> int:
        return hash((self.nom, type(self.couleur), self.cote))


class Entite:
    OFFSET_VIE: int = -3

    position: Vector2

    def __init__(self, equipe: Equipe, taille: int, pv_max: int) -> None:
        self.equipe = equipe

        self.taille = taille
        self.position = Vector2(0, 0)

        self.pv_max = pv_max
        self._pv = pv_max

    @property
    def pv(self) -> int:
        return self._pv

    @pv.setter
    def pv(self, valeur: int) -> None:
        self._pv = max(0, min(valeur, self.pv_max))

    def est_vivant(self) -> bool:
        return self.pv > 0

    def prendre_degats(self, degats: int, origine: "Entite | None" = None) -> None:
        self.pv -= degats

    def distance_to(self, entite: "Entite") -> int:
        distance = self.position.distance_to(entite.position)
        return int(distance - self.taille - entite.taille)

    def distance_to_vec(self, position: Vector2) -> int:
        distance = self.position.distance_to(position)
        return int(distance - self.taille)

    def dessiner(self, surface: Surface) -> None:
        self._dessiner_vie(surface)

    def _dessiner_vie(self, surface: Surface) -> None:
        position = self.position + Vector2(0, self.taille // 1.25 + self.OFFSET_VIE)
        taille_pv = (self.pv / self.pv_max) * self.taille * 1.25

        bg = pygame.Rect(0, position.y, self.taille * 1.25, 4)
        bg.centerx = position.x

        fill = pygame.Rect(bg.left, bg.top, taille_pv, bg.height)

        pygame.draw.rect(surface, "black", bg)
        pygame.draw.rect(surface, self.equipe.couleur, fill)


T = TypeVar("T", bound="Entite")
liste_globale: list[Entite] = []


def create(base: type[T] = Entite, **kwargs) -> T:
    entite = base(**kwargs)
    liste_globale.append(entite)

    return entite


def get() -> list[Entite]:
    return liste_globale


def clear() -> None:
    for entite in liste_globale:
        del entite
    liste_globale.clear()


def destroy(entite: Entite) -> None:
    if entite in liste_globale:
        liste_globale.remove(entite)
    del entite
