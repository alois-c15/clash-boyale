import entites
from pygame import Vector2


class Carte:
    def __init__(self, nom: str, cout: int, placement_limite: bool, base: type[entites.Entite], **kwargs) -> None:
        self.nom = nom
        self.cout = cout

        self.placement_limite = placement_limite

        self._base = base
        self._kwargs = kwargs

    def spawn(self, equipe: entites.Equipe, position: Vector2) -> None:
        entite = entites.create(self._base, equipe=equipe, **self._kwargs)
        entite.position = position

    def get_arg(self, nom: str):
        return self._kwargs.get(nom)
