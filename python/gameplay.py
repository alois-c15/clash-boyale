from dataclasses import dataclass

import entites
import pygame
from decks import Deck
from emplacements.tourelle import Tourelle
from entites import Equipe
from grille import Grille
from pygame import Surface, Vector2


@dataclass
class Tours:
    principale: Tourelle
    tourelle_1: Tourelle
    tourelle_2: Tourelle


@dataclass
class DataEquipe:
    equipe: Equipe
    tours: Tours
    deck: Deck


grille: Grille | None = None
data_equipe_1: DataEquipe | None = None
data_equipe_2: DataEquipe | None = None


def start_game(equipe_1: Equipe, equipe_2: Equipe) -> None:
    global grille, data_equipe_1, data_equipe_2

    grille = Grille()

    deck_1 = Deck(equipe_1, pygame.K_z, pygame.K_s, pygame.K_q, pygame.K_d)
    deck_1.curseur = pygame.Vector2(300, 300)

    deck_2 = Deck(equipe_2, pygame.K_i, pygame.K_k, pygame.K_j, pygame.K_l)
    deck_2.curseur = pygame.Vector2(980, 300)

    data_equipe_1 = DataEquipe(equipe_1, creer_tours(equipe_1, pygame.Vector2(120, 300), -1), deck_1)
    data_equipe_2 = DataEquipe(equipe_2, creer_tours(equipe_2, pygame.Vector2(1160, 300), 1), deck_2)


def reset() -> None:
    global grille, data_equipe_1, data_equipe_2

    if grille:
        del grille
    grille = None

    if data_equipe_1:
        del data_equipe_1
    data_equipe_1 = None

    if data_equipe_2:
        del data_equipe_2
    data_equipe_2 = None


def update_decks(t: float) -> None:
    if not data_equipe_1 or not data_equipe_2:
        return

    data_equipe_1.deck.update(t)
    data_equipe_2.deck.update(t)


def dessiner_decks(surface: Surface) -> None:
    if not data_equipe_1 or not data_equipe_2:
        return

    data_equipe_1.deck.dessiner(surface, -1)
    data_equipe_2.deck.dessiner(surface, 1)


def update_grille(surface: Surface) -> None:
    if not grille or not data_equipe_1 or not data_equipe_2:
        return

    grille.reset_actifs()

    grille.ajouter_actif(grille.vers_case(data_equipe_1.deck.curseur))
    grille.ajouter_actif(grille.vers_case(data_equipe_2.deck.curseur))

    grille.dessiner(surface)


def get_grille() -> Grille:
    assert grille
    "La partie n'a pas commencer. Pas de grille."

    return grille


def get_data_equipe_1() -> DataEquipe:
    assert data_equipe_1
    "La partie n'a pas commencer. Pas de données pour l'équipe 1."

    return data_equipe_1


def get_data_equipe_2() -> DataEquipe:
    assert data_equipe_2
    "La partie n'a pas commencer. Pas de données pour l'équipe 2."

    return data_equipe_2


def creer_tours(equipe: Equipe, position: Vector2, cote: int) -> Tours:
    principale = entites.create(Tourelle, equipe=equipe, taille=120, pv_max=1250, degats=50, portee=150, taille_projectile=10, vitesse_projectile=150, delais_tir=1)
    principale.position = position.copy()
    principale.position.x -= 20 * cote

    tourelle_1 = entites.create(Tourelle, equipe=equipe, taille=80, pv_max=800, degats=40, portee=125, taille_projectile=7, vitesse_projectile=200, delais_tir=0.85)
    tourelle_1.position = Vector2(position.x, position.y + 180)

    tourelle_2 = entites.create(Tourelle, equipe=equipe, taille=80, pv_max=800, degats=40, portee=125, taille_projectile=7, vitesse_projectile=200, delais_tir=0.85)
    tourelle_2.position = Vector2(position.x, position.y - 180)

    return Tours(principale, tourelle_1, tourelle_2)


def check() -> None:
    if not data_equipe_1 or not data_equipe_2:
        return

    if not data_equipe_1.tours.principale.est_vivant():
        print(data_equipe_2.equipe.nom, "a gagné")
    elif not data_equipe_2.tours.principale.est_vivant():
        print(data_equipe_1.equipe.nom, "a gagné")
