from collections.abc import Callable

import pygame
from pygame import Color, Surface, Vector2

pygame.font.init()


class Boutton:
    def __init__(
        self,
        position: Vector2,
        taille: Vector2,
        couleur: Color | None = None,
        couleur_actif: Color | None = None,
        text: str = "",
        text_color: Color | None = None,
        text_size: int = 15,
        on_click: Callable[[], None] | None = None,
    ) -> None:
        self.position = position
        self.taille = taille

        self.couleur = couleur or Color(255, 255, 255)
        self.couleur_actif = couleur_actif or Color(185, 185, 185)

        self.text = text
        self.text_color = text_color or Color(0, 0, 0)

        self.on_click = on_click
        self.is_actif = False

        self._font = pygame.font.SysFont(None, text_size)

    def update(self, surface: Surface) -> None:
        mouse = pygame.mouse.get_pos()
        rect = pygame.Rect(self.position, self.taille)

        self.is_actif = rect.collidepoint(mouse)
        if self.is_actif:
            pygame.draw.rect(surface, self.couleur_actif, rect)
            mouse_buttons = pygame.mouse.get_pressed()

            if mouse_buttons[0] and self.on_click:
                self.on_click()

        else:
            pygame.draw.rect(surface, self.couleur, rect)

        text = self._font.render(self.text, True, self.text_color)
        text_rect = text.get_rect(center=rect.center)

        surface.blit(text, text_rect)
