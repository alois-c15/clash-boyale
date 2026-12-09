import entites
import gameplay
import projectiles
import pygame
from emplacements.tourelle import Tourelle
from gameplay import GameState
from unites import Unite

pygame.init()
pygame.display.set_caption("Clash Boyale")

screen = pygame.display.set_mode((1280, 720))
clock = pygame.Clock()
is_running = True

EQUIPE_1 = entites.Equipe("Equipe 1", pygame.Color(255, 0, 0))
EQUIPE_2 = entites.Equipe("Equipe 2", pygame.Color(0, 0, 255))


def start() -> None:
    gameplay.start_game(EQUIPE_1, EQUIPE_2)


def update(t: float) -> None:
    state = gameplay.get_state()

    match state:
        case GameState.ATTENTE:
            print("attente")
        case GameState.EN_COMBAT:
            gameplay.update_decks(t)
            gameplay.update_grille(screen)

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

            gameplay.dessiner_decks(screen)
            gameplay.check()
        case GameState.GAME_OVER:
            print("update game_over")
            gameplay.reset()
            gameplay.start_game(EQUIPE_1, EQUIPE_2)


def on_event(e: pygame.Event) -> None:
    global is_running

    if e.type == pygame.QUIT:
        is_running = False
    elif e.type == pygame.KEYDOWN:
        grille = gameplay.get_grille()

        deck_1 = gameplay.get_data_equipe_1().deck
        deck_2 = gameplay.get_data_equipe_2().deck

        if e.key == pygame.K_LSHIFT:
            deck_1.spawn(grille.vers_centre_case(deck_1.curseur))
        elif e.key == pygame.K_RSHIFT:
            deck_2.spawn(grille.vers_centre_case(deck_2.curseur))

        if e.key == pygame.K_a:
            deck_1.selection_down()
        elif e.key == pygame.K_e:
            deck_1.selection_up()

        if e.key == pygame.K_u:
            deck_2.selection_down()
        elif e.key == pygame.K_o:
            deck_2.selection_up()


start()
while is_running:
    for e in pygame.event.get():
        on_event(e)

    t = clock.tick(60) / 1000
    screen.fill("black")

    update(t)
    pygame.display.flip()

pygame.quit()
