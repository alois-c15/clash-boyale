import entites
import pygame
from entites.unite import Unite

pygame.init()
pygame.display.set_caption("Clash Boyale")

screen = pygame.display.set_mode((1280, 720))
clock = pygame.Clock()
is_running = True


def start() -> None:
    entite = entites.create(Unite, taille=40, pv_max=100)
    entite.position = pygame.Vector2(640, 360)


def update(t: float) -> None:
    for entite in entites.get():
        if isinstance(entite, Unite):
            entite.update_ciblage(entites.get())
            entite.update_attaque(t)

        entite.dessiner(screen)


def on_event(e: pygame.Event) -> None:
    global is_running

    if e.type == pygame.QUIT:
        is_running = False


start()
while is_running:
    for e in pygame.event.get():
        on_event(e)

    t = clock.tick(60) / 1000
    screen.fill("black")

    update(t)
    pygame.display.flip()

pygame.quit()
