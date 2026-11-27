from entite import Entite, Equipe
from entite.unite import Unite
from grille import TAILLE_PETIT
from pygame import Vector2

class Carte:
    def __init__(self, entite: type[Entite], **kwargs) -> None:
        self._entite = entite
        self._kwargs = kwargs

    def spawn(self, equipe: Equipe, position: Vector2) -> Entite:
        entite = self._entite(equipe=equipe, **self._kwargs)
        entite.position = position

        return entite


CARTES: list[Carte] = [
    Carte(Unite, taille=TAILLE_PETIT, pv_max=100, vitesse=85, degats=25, portee=15, duree_attaque=1.35)
]