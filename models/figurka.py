def _znamenko(n):  # -1, 0 nebo 1
    return (n > 0) - (n < 0)


class Figurka:  # Rodičovská třída všech figurek
    def __init__(self, nazev, barva):
        self.nazev = nazev
        self.barva = barva  # "bila" nebo "cerna"
        self.skok = False  # True = smí přeskakovat (kůň)
        self.jen_jedno_pole = False  # True = jen o 1 pole (král)
        self.vektory = []
        self.vektory_utoku = []
        self.pozice = None

    def __str__(self):
        return f"{self.nazev} ({self.barva})"

    def muze_tahnout(self, odkud, kam, plocha=None):
        x1, y1 = odkud
        x2, y2 = kam
        dx = x2 - x1
        dy = y2 - y1

        if dx == 0 and dy == 0:
            return False

        if self.skok:
            return (dx, dy) in self.vektory

        # Posun musí být rovný nebo úhlopříčný
        if not (dx == 0 or dy == 0 or abs(dx) == abs(dy)):
            return False

        if (_znamenko(dx), _znamenko(dy)) not in self.vektory:
            return False

        if self.jen_jedno_pole and max(abs(dx), abs(dy)) > 1:
            return False

        return self._cesta_je_volna(odkud, kam, plocha)

    def _cesta_je_volna(self, odkud, kam, plocha):  # Mezi políčky nesmí stát žádná figurka
        if plocha is None or not hasattr(plocha, "vrat_obsah"):
            return True

        x1, y1 = odkud
        x2, y2 = kam
        krok_x = _znamenko(x2 - x1)
        krok_y = _znamenko(y2 - y1)

        x, y = x1 + krok_x, y1 + krok_y
        while (x, y) != (x2, y2):
            if plocha.vrat_obsah((x, y)) is not None:
                return False
            x += krok_x
            y += krok_y
        return True
