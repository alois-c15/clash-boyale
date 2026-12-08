import entites
import gameplay
import projectiles
import pygame
from decks import Deck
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

DECK_EQUIPE_1 = Deck(EQUIPE_1, pygame.K_z, pygame.K_s, pygame.K_q, pygame.K_d)
DECK_EQUIPE_2 = Deck(EQUIPE_2, pygame.K_i, pygame.K_k, pygame.K_j, pygame.K_l)


def start() -> None:
    gameplay.creer_tours(EQUIPE_1, pygame.Vector2(120, 300), -1)
    gameplay.creer_tours(EQUIPE_2, pygame.Vector2(1160, 300), 1)

    DECK_EQUIPE_1.spawn(pygame.Vector2(400, 300))
    DECK_EQUIPE_1.curseur = pygame.Vector2(300, 300)

    DECK_EQUIPE_2.spawn(pygame.Vector2(920, 300))
    DECK_EQUIPE_2.curseur = pygame.Vector2(980, 300)


def update(t: float) -> None:
    DECK_EQUIPE_1.update(t)
    DECK_EQUIPE_2.update(t)

    grille.reset_actifs()

    grille.ajouter_actif(grille.vers_case(DECK_EQUIPE_1.curseur))
    grille.ajouter_actif(grille.vers_case(DECK_EQUIPE_2.curseur))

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

    DECK_EQUIPE_1.dessiner(screen, -1)
    DECK_EQUIPE_2.dessiner(screen, 1)

    gameplay.check()


def on_event(e: pygame.Event) -> None:
    global is_running

    if e.type == pygame.QUIT:
        is_running = False
    elif e.type == pygame.KEYDOWN:
        if e.key == pygame.K_LSHIFT:
            DECK_EQUIPE_1.spawn(grille.vers_centre_case(DECK_EQUIPE_1.curseur))
        elif e.key == pygame.K_RSHIFT:
            DECK_EQUIPE_2.spawn(grille.vers_centre_case(DECK_EQUIPE_2.curseur))

        if e.key == pygame.K_a:
            DECK_EQUIPE_1.selection_down()
        elif e.key == pygame.K_e:
            DECK_EQUIPE_1.selection_up()

        if e.key == pygame.K_u:
            DECK_EQUIPE_2.selection_down()
        elif e.key == pygame.K_o:
            DECK_EQUIPE_2.selection_up()


start()
while is_running:
    for e in pygame.event.get():
        on_event(e)

    t = clock.tick(60) / 1000
    screen.fill("black")

    update(t)
    pygame.display.flip()

pygame.quit()
