from dataclasses import dataclass

import entites
from entites import Equipe
from entites.emplacement import Emplacement
from pygame import Vector2


@dataclass
class Tours:
    principale: Emplacement
    tourelle_1: Emplacement
    tourelle_2: Emplacement


tours: dict[Equipe, Tours] = {}


def creer_tours(equipe: Equipe, position: Vector2) -> None:
    principale = entites.create(Emplacement, equipe=equipe, taille=120, pv_max=1250)
    principale.position = position.copy()

    tourelle_1 = entites.create(Emplacement, equipe=equipe, taille=80, pv_max=800)
    tourelle_1.position = Vector2(position.x, position.y + 180)

    tourelle_2 = entites.create(Emplacement, equipe=equipe, taille=80, pv_max=800)
    tourelle_2.position = Vector2(position.x, position.y - 180)

    tours[equipe] = Tours(principale, tourelle_1, tourelle_2)
