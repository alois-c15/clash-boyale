from entite import Entite, Equipe
from pygame import Vector2

class Carte:
    def __init__(self, entite: type[Entite], **kwargs) -> None:
        self._entite = entite
        self._kwargs = kwargs

    def spawn(self, equipe: Equipe, position: Vector2) -> Entite:
        entite = self._entite(equipe=equipe, **self._kwargs)
        entite.position = position

        return entite