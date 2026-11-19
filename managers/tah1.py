class Tah:
    def __init__(self, vychozi_pozice, cilova_pozice, figurka, typ_tah=None):
        self.vychozi_pozice = vychozi_pozice
        self.cilova_pozice = cilova_pozice
        self.figurka = figurka
        self.typ_tah = typ_tah

    def over_platnost(self):
        if self.figurka is None:
            return False
        if self.vychozi_pozice == self.cilova_pozice:
            return False
        x2, y2 = self.cilova_pozice
        return 0 <= x2 < 8 and 0 <= y2 < 8

    def proved_tah(self, plocha=None):
        if not self.over_platnost():
            return False

        x1, y1 = self.vychozi_pozice
        x2, y2 = self.cilova_pozice

        if plocha is not None:
            if hasattr(plocha, "nastav_obsah"):
                plocha.nastav_obsah((x1, y1), None)
                plocha.nastav_obsah((x2, y2), self.figurka)
            elif hasattr(plocha, "plocha"):
                plocha.plocha[y1][x1] = None
                plocha.plocha[y2][x2] = self.figurka

        if hasattr(self.figurka, "pozice"):
            self.figurka.pozice = (x2, y2)

        return True