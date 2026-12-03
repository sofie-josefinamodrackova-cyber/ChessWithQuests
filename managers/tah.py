class Tah:
    def __init__(self, vychozi_pozice, cilova_pozice, figurka, typ_tah=None):
        self.vychozi_pozice = vychozi_pozice  # (x, y)
        self.cilova_pozice = cilova_pozice  # (x, y)
        self.figurka = figurka
        self.typ_tah = typ_tah

    def over_platnost(self):  # Jen základní kontrola souřadnic, pravidla řeší RevizorTahu
        if self.figurka is None:
            return False
        if self.vychozi_pozice == self.cilova_pozice:
            return False
        x1, y1 = self.vychozi_pozice
        x2, y2 = self.cilova_pozice
        return 0 <= x1 < 8 and 0 <= y1 < 8 and 0 <= x2 < 8 and 0 <= y2 < 8

    def proved_tah(self, plocha=None):
        if not self.over_platnost():
            return False

        x2, y2 = self.cilova_pozice

        if plocha is not None:
            if hasattr(plocha, "posun_figurky"):
                plocha.posun_figurky(self)
            elif hasattr(plocha, "nastav_obsah"):
                x1, y1 = self.vychozi_pozice
                plocha.nastav_obsah((x1, y1), None)
                plocha.nastav_obsah((x2, y2), self.figurka)

        self.figurka.pozice = (x2, y2)
        return True

    def __str__(self):
        return f"Tah({self.vychozi_pozice} -> {self.cilova_pozice}, figurka={self.figurka})"
