from pygame import Surface, Vector2


class Entite:
    position: Vector2

    def __init__(self, taille: int, pv_max: int) -> None:
        self.taille = taille
        self.position = Vector2(0, 0)

        self.pv_max = pv_max
        self._pv = pv_max

    @property
    def pv(self) -> int:
        return self._pv

    @pv.setter
    def pv(self, valeur: int) -> None:
        self._pv = max(0, min(valeur, self.pv_max))

    def dessiner(self, surface: Surface) -> None:
        pass


liste_globale: list[Entite] = []


def create(base: type[Entite] = Entite, **kwargs) -> Entite:
    entite = base(**kwargs)
    liste_globale.append(entite)

    return entite


def get() -> list[Entite]:
    return liste_globale


def destroy(entite: Entite) -> None:
    if entite in liste_globale:
        liste_globale.remove(entite)
    del entite
