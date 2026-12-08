from pygame import Surface, Vector2


class Entite:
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
