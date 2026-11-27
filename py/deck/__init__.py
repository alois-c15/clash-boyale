from entite import Equipe, Entite
from pygame import Vector2
from .carte import CARTES

class Deck:
    def __init__(self, equipe: Equipe) -> None:
        self.equipe = equipe
        self.selection = 0

    def selection_up(self) -> None:
        self.selection += 1
        if self.selection > len(CARTES) - 1:
            self.selection = 0

    def selection_down(self) -> None:
        self.selection -= 1
        if self.selection < 0:
            self.selection = len(CARTES) - 1

    def spawn(self, position: Vector2) -> Entite:
        return CARTES[self.selection].spawn(self.equipe, position)