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


tours: dict[Equipe, Tours] = {}


def creer_tours(equipe: Equipe, position: Vector2) -> None:
    principale = entites.create(Tourelle, equipe=equipe, taille=120, pv_max=1250, degats=50, portee=150, taille_projectile=10, vitesse_projectile=150, delais_tir=1)
    principale.position = position.copy()

    tourelle_1 = entites.create(Tourelle, equipe=equipe, taille=80, pv_max=800, degats=40, portee=125, taille_projectile=7, vitesse_projectile=200, delais_tir=0.85)
    tourelle_1.position = Vector2(position.x, position.y + 180)

    tourelle_2 = entites.create(Tourelle, equipe=equipe, taille=80, pv_max=800, degats=40, portee=125, taille_projectile=7, vitesse_projectile=200, delais_tir=0.85)
    tourelle_2.position = Vector2(position.x, position.y - 180)

    tours[equipe] = Tours(principale, tourelle_1, tourelle_2)
