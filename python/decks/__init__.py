import pygame
from entites import Equipe
from pygame import Surface, Vector2
from pygame.color import Color
from unites import Unite

from .carte import Carte

CARTES_DISPONIBLES: list[Carte] = [Carte("Chevalier", 3, Unite, taille=40, pv_max=100, vitesse=85, degats=25, portee=5, duree_attaque=0.85)]


class Deck:
    ELIXIR_MAX: int = 10
    ELIXIR_REGEN: float = 3
    TAILLE_BAR_ELIXIR: int = 40

    VITESSE_CURSEUR: int = 450

    def __init__(self, equipe: Equipe, up: int, down: int, left: int, right: int) -> None:
        self.equipe = equipe

        self.elixir = self.ELIXIR_MAX
        self._regen = 0

        self.UP = up
        self.DOWN = down
        self.LEFT = left
        self.RIGHT = right

        self.curseur = Vector2(0, 0)

    def spawn(self, position: Vector2) -> None:
        carte = CARTES_DISPONIBLES[0]
        if self.elixir < carte.cout:
            print("pas assez d'elixir pour spawn", carte.nom)
            return

        self.elixir -= carte.cout

        carte.spawn(self.equipe, position)
        print(self.equipe.nom, ":", self.elixir, "/", self.ELIXIR_MAX)

    def update(self, t: float) -> None:
        self._update_curseur(t)

        if self.elixir >= self.ELIXIR_MAX:
            self.elixir = self.ELIXIR_MAX
            return

        self._regen += t
        if self._regen >= 1:
            self.elixir += 1
            self._regen = 0

            print(self.equipe.nom, ":", self.elixir - 1, "->", self.elixir)

    def _update_curseur(self, t: float) -> None:
        keys = pygame.key.get_pressed()

        direction = Vector2(int(keys[self.LEFT] - int(keys[self.RIGHT])), int(keys[self.UP]) - int(keys[self.DOWN]))
        if direction.length() <= 0.1:
            return

        direction = direction.normalize()

        self.curseur -= direction * self.VITESSE_CURSEUR * t

    def dessiner(self, surface: Surface, cote: int) -> None:
        pos_x = 30 if cote == -1 else 1250
        direction = -1 if cote == 1 else 1

        for i in range(self.ELIXIR_MAX):
            couleur = Color(159, 8, 201)
            facteur_taille = 1

            if i == self.elixir + 1:
                facteur_taille = max(0, min(self._regen, 1))
                couleur = Color(111, 5, 140)
            elif i >= self.elixir + 1:
                facteur_taille = 0

            largeur = (self.TAILLE_BAR_ELIXIR - self.TAILLE_BAR_ELIXIR // 10) * facteur_taille

            x = pos_x + direction * self.TAILLE_BAR_ELIXIR * i
            if cote == 1:
                x += ((self.TAILLE_BAR_ELIXIR - self.TAILLE_BAR_ELIXIR // 10) - largeur) - self.TAILLE_BAR_ELIXIR

            rect = pygame.Rect(
                x,
                680,
                largeur,
                self.TAILLE_BAR_ELIXIR // 3,
            )
            pygame.draw.rect(surface, couleur, rect)

        couleur = self.equipe.couleur
        couleur.a = 195

        overlay = Surface(surface.get_size(), pygame.SRCALPHA)
        pygame.draw.circle(overlay, couleur, self.curseur, 5)
        pygame.draw.circle(overlay, Color(255, 255, 255, 215), self.curseur, 5, 1)

        surface.blit(overlay)
