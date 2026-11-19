class RevizorTahu:
    def __init__(self, herni_plocha):
        self.herni_plocha = herni_plocha
        self.tah = None

    def simulate_move(self, tah):
        self.tah = tah
        if hasattr(tah, "proved_tah"):
            return tah.proved_tah(self.herni_plocha)
        return False

    def check_sach(self, barva_hrace=None, figurka_barva=None):
        if self.herni_plocha is None:
            return False

        pozice_krale = None

        for y in range(8):
            for x in range(8):
                figurka = self.herni_plocha.vrat_obsah((x, y))
                if figurka is not None and getattr(figurka, "nazev", None) == "Kral":
                    if figurka_barva is None or getattr(figurka, "barva", None) == figurka_barva:
                        pozice_krale = (x, y)
                        break
            if pozice_krale is not None:
                break

        if pozice_krale is None:
            return False

        kx, ky = pozice_krale

        for y in range(8):
            for x in range(8):
                figurka = self.herni_plocha.vrat_obsah((x, y))
                if figurka is not None and getattr(figurka, "barva", None) != barva_hrace:
                    if hasattr(figurka, "ohrozena_pole"):
                        if (kx, ky) in figurka.ohrozena_pole(self.herni_plocha):
                            return True
                    elif hasattr(figurka, "muze_tahnout"):
                        if figurka.muze_tahnout((x, y), (kx, ky), self.herni_plocha):
                            return True

        return False

    def check_mat(self, barva_hrace=None):
        is_sach = self.check_sach(barva_hrace=barva_hrace, figurka_barva=barva_hrace)
        if not is_sach:
            return False
        return False

    def check_pat(self, barva_hrace=None):
        is_sach = self.check_sach(barva_hrace=barva_hrace, figurka_barva=barva_hrace)
        if is_sach:
            return False
        return False

