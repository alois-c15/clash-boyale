from entites import Equipe
from pygame import Vector2
from unites import Unite

from .carte import Carte

CARTES_DISPONIBLES: list[Carte] = [Carte("Chevalier", 3, Unite, taille=40, pv_max=100, vitesse=85, degats=25, portee=5, duree_attaque=0.85)]


class Deck:
    ELIXIR_MAX: int = 10
    ELIXIR_REGEN: float = 1

    def __init__(self, equipe: Equipe) -> None:
        self.equipe = equipe

        self.elixir = self.ELIXIR_MAX
        self._regen = 0

    def spawn(self, position: Vector2) -> None:
        carte = CARTES_DISPONIBLES[0]
        if self.elixir < carte.cout:
            print("pas assez d'elixir pour spawn", carte.nom)
            return

        self.elixir -= carte.cout

        carte.spawn(self.equipe, position)
        print(self.equipe.nom, ":", self.elixir, "/", self.ELIXIR_MAX)

    def update(self, t: float) -> None:
        if self.elixir >= self.ELIXIR_MAX:
            self.elixir = self.ELIXIR_MAX
            return

        self._regen += t
        if self._regen >= 1:
            self.elixir += 1
            self._regen = 0

            print(self.equipe.nom, ":", self.elixir - 1, "->", self.elixir)
