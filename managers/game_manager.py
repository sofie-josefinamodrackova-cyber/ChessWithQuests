import time

try:
    from managers.herni_plocha import HerniPlocha
    from managers.revizor_tahu import RevizorTahu
    from managers.tah import Tah
    from managers.game_timer import GameTimer
except ImportError:
    from herni_plocha import HerniPlocha
    from revizor_tahu import RevizorTahu
    from tah import Tah
    from game_timer import GameTimer

from models.kral import Kral
from models.dama import Dama
from models.vez import Vez
from models.strelec import Strelec
from models.kun import Kun
from models.pesak import Pesak


class GameManager:  # Řídí průběh partie
    def __init__(self, plocha=None, revizor_tahu=None, game_logger=None, hraci=None):
        self.plocha = plocha if plocha is not None else HerniPlocha()
        self.revizor_tahu = revizor_tahu if revizor_tahu is not None else RevizorTahu(self.plocha)
        self.game_logger = game_logger
        self.hraci = hraci if hraci is not None else []
        self.aktualni_tah = None
        self.na_tahu = "bila"
        self.historie = []  # Odehrané tahy (pro export)
        self.timer = GameTimer()
        self.zacatek_tahu = time.time()
        self.konec_hry = False
        self.vysledek = None

    def nova_hra(self):  # Rozestaví figurky do základní pozice
        poradi = [Vez, Kun, Strelec, Dama, Kral, Strelec, Kun, Vez]
        for x, trida in enumerate(poradi):
            self._poloz(trida("cerna"), (x, 0))
            self._poloz(trida("bila"), (x, 7))
        for x in range(8):
            self._poloz(Pesak("cerna"), (x, 1))
            self._poloz(Pesak("bila"), (x, 6))
        self.na_tahu = "bila"
        self.historie = []
        self.timer.nuluj_cas()
        self.zacatek_tahu = time.time()
        self.konec_hry = False
        self.vysledek = None

    def _poloz(self, figurka, pozice):
        self.plocha.nastav_obsah(pozice, figurka)
        figurka.pozice = pozice

    def nastav_tah(self, tah):
        self.aktualni_tah = tah

    def proved_tah(self):
        if self.aktualni_tah is None or self.plocha is None:
            return False

        if self.revizor_tahu is not None:
            if not self.revizor_tahu.je_tah_platny(self.aktualni_tah, self.plocha):
                return False

        tah = self.aktualni_tah
        if not tah.proved_tah(self.plocha):
            return False

        # Proměna pěšce v dámu na poslední řadě
        if tah.figurka.nazev == "Pesak" and tah.cilova_pozice[1] in (0, 7):
            nova = Dama(tah.figurka.barva)
            nova.pozice = tah.cilova_pozice
            self.plocha.nahrad_figurku(nova, tah)

        # Čas hráče, který právě táhl
        index = 0 if self.na_tahu == "bila" else 1
        self.timer.pocitej_cas(index, int(time.time() - self.zacatek_tahu))
        self.zacatek_tahu = time.time()

        if self.game_logger is not None:
            self.game_logger.uloz_tah(tah)

        self.historie.append(tah)
        self.aktualni_tah = None
        self.na_tahu = "cerna" if self.na_tahu == "bila" else "bila"
        return True

    def zadej_tah(self, odkud, kam):  # Vrací (úspěch, zpráva)
        if self.konec_hry:
            return False, "Hra už skončila."

        figurka = self.plocha.vrat_obsah(odkud)
        if figurka is None:
            return False, "Na tom poli nestojí žádná figurka."
        if figurka.barva != self.na_tahu:
            return False, f"Teď je na tahu {self.na_tahu}."

        self.nastav_tah(Tah(odkud, kam, figurka))
        if not self.proved_tah():
            self.zrus_tah()
            return False, "Neplatný tah."

        return True, self._vyhodnot_stav()

    def _vyhodnot_stav(self):
        if self.revizor_tahu.check_mat(self.na_tahu):
            self.konec_hry = True
            vitez = "cerna" if self.na_tahu == "bila" else "bila"
            self.vysledek = f"Šach mat, vyhrává {vitez}"
            return self.vysledek + "!"
        if self.revizor_tahu.check_pat(self.na_tahu):
            self.konec_hry = True
            self.vysledek = "Pat, remíza"
            return self.vysledek + "."
        if self.revizor_tahu.check_sach(self.na_tahu):
            return f"Šach! ({self.na_tahu} je v ohrožení)"
        return ""

    def mozne_tahy(self):
        return self.revizor_tahu.mozne_tahy(self.na_tahu)

    def zrus_tah(self):
        self.aktualni_tah = None

    def uloz_tah(self):
        if self.game_logger is not None and self.aktualni_tah is not None:
            self.game_logger.uloz_tah(self.aktualni_tah)

    def najdi_uzivatele(self, uzivatel_id):
        for hrac in self.hraci:
            if getattr(hrac, "id", None) == uzivatel_id:
                return hrac
        return None
