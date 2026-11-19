class GameManager:
    def proved_tah(self):
        if self.aktualni_tah is None or self.plocha is None:
            return False

        if getattr(self, "revizor_tahu", None) is not None:
            if not self.revizor_tahu.je_tah_platny(self.aktualni_tah, self.plocha):
                return False
        self.aktualni_tah.proved_tah(self.plocha)

        if self.game_logger is not None:
            self.game_logger.uloz_tah(self.aktualni_tah)

        self.aktualni_tah = None
        return True

    def mozne_tahy(self):
        if self.plocha is None:
            return []
        return []

    def zrus_tah(self):
        self.aktualni_tah = None

    def uloz_tah(self):
        if self.game_logger is not None and self.aktualni_tah is not None:
            self.game_logger.uloz_tah(self.aktualni_tah)

    def najdi_uzivatele(self, uzivatel_id):
        for hrac in getattr(self, "hraci", []):
            if getattr(hrac, "id", None) == uzivatel_id:
                return hrac
        return None