try:
    from models.figurka import Figurka
except ImportError:
    from figurka import Figurka


class Pesak(Figurka):
    def __init__(self, barva):
        super().__init__("Pesak", barva)
        self.skok = False
        self.vektory = [(0, 1)]
        self.vektory_utoku = [(1, 1), (-1, 1)]

    def muze_tahnout(self, odkud, kam, plocha=None):
        x1, y1 = odkud
        x2, y2 = kam
        dx = x2 - x1
        dy = y2 - y1

        # Černý jde dolů (y roste), bílý nahoru (y klesá)
        smer_y = 1 if str(self.barva).lower() in ("c", "cerna", "černá", "black") else -1
        start_y = 1 if smer_y == 1 else 6

        cil = plocha.vrat_obsah((x2, y2)) if plocha is not None else None

        # 1. o jedno pole dopředu (cíl musí být prázdný)
        if dx == 0 and dy == smer_y and cil is None:
            return True

        # 2. ze startu o dvě pole (obě pole musí být prázdná)
        if dx == 0 and y1 == start_y and dy == 2 * smer_y and cil is None:
            if plocha is None or plocha.vrat_obsah((x1, y1 + smer_y)) is None:
                return True

        # 3. braní šikmo dopředu
        if abs(dx) == 1 and dy == smer_y and cil is not None:
            return cil.barva != self.barva

        return False
