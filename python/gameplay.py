from dataclasses import dataclass

import entites
from emplacements import Emplacement
from emplacements.tourelle import Tourelle
from entites import Equipe
from pygame import Vector2


@dataclass
class Tours:
    principale: Emplacement
    tourelle_1: Emplacement
    tourelle_2: Emplacement


tours_equipe_1: tuple[Equipe, Tours] | None = None
tours_equipe_2: tuple[Equipe, Tours] | None = None


def creer_tours(equipe: Equipe, position: Vector2, cote: int) -> None:
    global tours_equipe_1, tours_equipe_2

    principale = entites.create(Tourelle, equipe=equipe, taille=120, pv_max=1250, degats=50, portee=150, taille_projectile=10, vitesse_projectile=150, delais_tir=1)
    principale.position = position.copy()
    principale.position.x -= 20 * cote

    tourelle_1 = entites.create(Tourelle, equipe=equipe, taille=80, pv_max=800, degats=40, portee=125, taille_projectile=7, vitesse_projectile=200, delais_tir=0.85)
    tourelle_1.position = Vector2(position.x, position.y + 180)

    tourelle_2 = entites.create(Tourelle, equipe=equipe, taille=80, pv_max=800, degats=40, portee=125, taille_projectile=7, vitesse_projectile=200, delais_tir=0.85)
    tourelle_2.position = Vector2(position.x, position.y - 180)

    if tours_equipe_1:
        tours_equipe_2 = (equipe, Tours(principale, tourelle_1, tourelle_2))
    else:
        tours_equipe_1 = (equipe, Tours(principale, tourelle_1, tourelle_2))


def check() -> None:
    if not tours_equipe_1 or not tours_equipe_2:
        return

    if not tours_equipe_1[1].principale.est_vivant():
        print(tours_equipe_2[0].nom, "a gagné")
    elif not tours_equipe_2[1].principale.est_vivant():
        print(tours_equipe_1[0].nom, "a gagné")
