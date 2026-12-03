try:
    from managers.tah import Tah
except ImportError:
    from tah import Tah


class RevizorTahu:  # Hlídá pravidla: platnost tahu, šach, mat, pat
    def __init__(self, herni_plocha):
        self.herni_plocha = herni_plocha
        self.tah = None

    @staticmethod
    def _je_kral(figurka):
        return figurka is not None and getattr(figurka, "nazev", "") in ("Král", "Kral")

    def je_tah_platny(self, tah, plocha=None):
        p = plocha if plocha is not None else self.herni_plocha
        if tah is None or p is None:
            return False
        if not tah.over_platnost():
            return False

        figurka = tah.figurka
        if p.vrat_obsah(tah.vychozi_pozice) is not figurka:  # Figurka tam musí opravdu stát
            return False

        cil = p.vrat_obsah(tah.cilova_pozice)
        if cil is not None and cil.barva == figurka.barva:  # Nelze sebrat vlastní figurku
            return False

        if not figurka.muze_tahnout(tah.vychozi_pozice, tah.cilova_pozice, p):
            return False

        # Po tahu nesmí být vlastní král v šachu
        return not self._zanecha_krale_v_sachu(tah, p)

    def _zanecha_krale_v_sachu(self, tah, plocha):
        figurka = plocha.vrat_obsah(tah.vychozi_pozice)
        cil = plocha.vrat_obsah(tah.cilova_pozice)
        plocha.nastav_obsah(tah.vychozi_pozice, None)
        plocha.nastav_obsah(tah.cilova_pozice, figurka)
        try:
            return self.check_sach(figurka.barva, plocha)
        finally:  # Vždy vrátíme desku do původního stavu
            plocha.nastav_obsah(tah.vychozi_pozice, figurka)
            plocha.nastav_obsah(tah.cilova_pozice, cil)

    def check_sach(self, barva_hrace, plocha=None):
        p = plocha if plocha is not None else self.herni_plocha
        pozice_krale = None
        for y in range(8):
            for x in range(8):
                f = p.vrat_obsah((x, y))
                if self._je_kral(f) and f.barva == barva_hrace:
                    pozice_krale = (x, y)
        if pozice_krale is None:
            return False

        for y in range(8):
            for x in range(8):
                f = p.vrat_obsah((x, y))
                if f is not None and f.barva != barva_hrace:
                    if f.muze_tahnout((x, y), pozice_krale, p):
                        return True
        return False

    def _vsechny_platne_tahy(self, barva, plocha=None):
        p = plocha if plocha is not None else self.herni_plocha
        for y in range(8):
            for x in range(8):
                f = p.vrat_obsah((x, y))
                if f is None or f.barva != barva:
                    continue
                for ty in range(8):
                    for tx in range(8):
                        tah = Tah((x, y), (tx, ty), f)
                        if self.je_tah_platny(tah, p):
                            yield tah

    def mozne_tahy(self, barva, plocha=None):
        return list(self._vsechny_platne_tahy(barva, plocha))

    def ma_nejaky_tah(self, barva, plocha=None):
        return next(self._vsechny_platne_tahy(barva, plocha), None) is not None

    def check_mat(self, barva_hrace, plocha=None):
        return self.check_sach(barva_hrace, plocha) and not self.ma_nejaky_tah(barva_hrace, plocha)

    def check_pat(self, barva_hrace, plocha=None):
        return not self.check_sach(barva_hrace, plocha) and not self.ma_nejaky_tah(barva_hrace, plocha)
