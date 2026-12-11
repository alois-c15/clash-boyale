import pygame
from entites import Equipe
from grille import Grille
from pygame import Surface, Vector2
from pygame.color import Color
from unites import Unite

from .carte import Carte

CARTES_DISPONIBLES: list[Carte] = [
    Carte("Chevalier", 3, True, Unite, taille=40, pv_max=100, vitesse=85, degats=25, portee=6, duree_attaque=0.95),
    Carte("Gargouille", 2, True, Unite, taille=25, pv_max=65, vitesse=105, degats=15, portee=3, duree_attaque=0.75),
    Carte("Géant", 3, True, Unite, taille=80, pv_max=230, vitesse=45, degats=85, portee=9, duree_attaque=1.45),
]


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
        self._select = 0

    def selection_up(self) -> None:
        self._select += 1
        if self._select >= len(CARTES_DISPONIBLES):
            self._select = 0

        print(self.equipe.nom, "selection:", CARTES_DISPONIBLES[self._select].nom)

    def selection_down(self) -> None:
        self._select -= 1
        if self._select < 0:
            self._select = len(CARTES_DISPONIBLES) - 1

        print(self.equipe.nom, "selection:", CARTES_DISPONIBLES[self._select].nom)

    def spawn(self, position: Vector2, grille: Grille) -> None:
        carte = CARTES_DISPONIBLES[self._select]

        cote = grille.get_cote(position)
        if cote != self.equipe.cote and carte.placement_limite:
            print("mauvais cote pour spawn", carte.nom)
            return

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

    def dessiner(self, surface: Surface, cote: int, grille: Grille) -> None:
        pos_x = 30 if cote == -1 else 1250
        direction = -1 if cote == 1 else 1

        for i in range(self.ELIXIR_MAX):
            couleur = Color(159, 8, 201)
            facteur_taille = 1

            if i == self.elixir:
                facteur_taille = max(0, min(self._regen, 1))
                couleur = Color(111, 5, 140)
            elif i >= self.elixir:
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

        carte = CARTES_DISPONIBLES[self._select]
        taille = carte.get_arg("taille")
        if taille and type(taille) == int:
            cote = grille.get_cote(self.curseur)
            couleur_rayon = Color(255, 255, 255, 175) if cote == self.equipe.cote or not carte.placement_limite else Color(255, 0, 0, 175)

            pygame.draw.circle(overlay, couleur_rayon, grille.vers_centre_case(self.curseur), taille // 2, 4)

        pygame.draw.circle(overlay, couleur, self.curseur, 5)
        pygame.draw.circle(overlay, Color(255, 255, 255, 215), self.curseur, 5, 1)

        surface.blit(overlay)
