import entites
import gameplay
import projectiles
import pygame
from emplacements.tourelle import Tourelle
from gameplay import GameState
from interface import Boutton
from unites import Unite

pygame.init()
pygame.display.set_caption("Clash Boyale")

screen = pygame.display.set_mode((1280, 720))
clock = pygame.Clock()
is_running = True

EQUIPE_1 = entites.Equipe("Equipe 1", pygame.Color(255, 0, 0), -1)
EQUIPE_2 = entites.Equipe("Equipe 2", pygame.Color(0, 0, 255), 1)


def start() -> None:
    if gameplay.get_state() != GameState.ATTENTE:
        gameplay.reset()

    gameplay.start_game(EQUIPE_1, EQUIPE_2)


RESTART_BUTTON = Boutton(
    pygame.Vector2(540, 485),
    pygame.Vector2(200, 75),
    couleur=pygame.Color(255, 255, 255),
    couleur_actif=pygame.Color(175, 175, 175),
    text="Restart",
    text_size=35,
    on_click=start,
)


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
            gameplay.get_grille().reset_actifs()
            gameplay.update_grille(screen)

            for entite in entites.get():
                if entite.est_vivant():
                    entite.dessiner(screen)
            projectiles.update(t, screen)

            gameplay.dessiner_decks(screen)

            size = screen.get_size()
            overlay = pygame.Surface(size, pygame.SRCALPHA)
            rect = pygame.Rect(0, 0, size[0], size[1])

            pygame.draw.rect(overlay, pygame.Color(0, 0, 0, 200), rect)
            screen.blit(overlay)

            RESTART_BUTTON.update(screen)


def on_event(e: pygame.Event) -> None:
    global is_running

    if e.type == pygame.QUIT:
        is_running = False
    elif e.type == pygame.KEYDOWN:
        grille = gameplay.get_grille()

        deck_1 = gameplay.get_data_equipe_1().deck
        deck_2 = gameplay.get_data_equipe_2().deck

        if e.key == pygame.K_LSHIFT:
            deck_1.spawn(grille.vers_centre_case(deck_1.curseur), grille)
        elif e.key == pygame.K_RSHIFT:
            deck_2.spawn(grille.vers_centre_case(deck_2.curseur), grille)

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
