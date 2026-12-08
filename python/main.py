import entites
import gameplay
import projectiles
import pygame
from emplacements.tourelle import Tourelle
from grille import Grille
from unites import Unite

pygame.init()
pygame.display.set_caption("Clash Boyale")

screen = pygame.display.set_mode((1280, 720))
clock = pygame.Clock()
is_running = True

grille = Grille()

EQUIPE_1 = entites.Equipe("Equipe 1", pygame.Color(255, 0, 0))
EQUIPE_2 = entites.Equipe("Equipe 2", pygame.Color(0, 0, 255))


def start() -> None:
    gameplay.creer_tours(EQUIPE_1, pygame.Vector2(120, 300))
    gameplay.creer_tours(EQUIPE_2, pygame.Vector2(1160, 300))

    entite_1 = entites.create(Unite, equipe=EQUIPE_1, taille=40, pv_max=100, vitesse=85, degats=25, portee=5, duree_attaque=0.85)
    entite_1.position = pygame.Vector2(400, 360)

    entite_2 = entites.create(Unite, equipe=EQUIPE_2, taille=80, pv_max=150, vitesse=65, degats=35, portee=5, duree_attaque=1.25)
    entite_2.position = pygame.Vector2(920, 360)


def update(t: float) -> None:
    grille.dessiner(screen)

    for entite in entites.get():
        if not entite.est_vivant():
            entites.destroy(entite)
            continue

    for entite in entites.get():
        if isinstance(entite, Unite | Tourelle):
            entite.update_ciblage(entites.get())
            entite.update_attaque(t)

        entite.dessiner(screen)

    projectiles.update(t, screen)
    gameplay.check()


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
