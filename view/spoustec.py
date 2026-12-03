from tkinter import Tk  # Hlavní okno aplikace z knihovny Tkinter

from game_manager import GameManager  # Hlavní správce herní logiky[cite: 5]
from game_logger import GameLogger  # Logger pro ukládání odehraných tahů do souboru[cite: 6]
from herni_plocha import HerniPlocha  # Šachovnice 8x8[cite: 8]
from revizor_tahu import RevizorTahu  # Kontrola platnosti tahů a šachu[cite: 12]
from hlavni_okno import HlavniOknoFrme  # Grafické okno šachovnice[cite: 25]


class SpoustecHry:  # Spouštěcí třída, která poskládá a spustí celou šachovou hru
    def __init__(self, titulek="Šachy", log_soubor="partie_log.txt"):
        self.titulek = titulek  # Titulek hlavního okna aplikace
        self.log_soubor = log_soubor  # Název souboru pro ukládání průběhu tahů
        self.root = None  # Hlavní okno Tk (vytvoří se při spuštění)
        self.game_manager = None  # Instance GameManageru[cite: 5]
        self.logger = None  # Instance GameLoggeru[cite: 6]
        self.hlavni_okno = None  # Instance grafického okna HlavniOknoFrme[cite: 25]

    def priprav_hru(self):  # Vytvoří a propojí všechny klíčové komponenty hry
        plocha = HerniPlocha()  # Vytvoří prázdnou šachovnici 8x8[cite: 8]
        revizor = RevizorTahu(plocha)  # Vytvoří revizor tahů napojený na šachovnici[cite: 12]
        self.logger = GameLogger(self.log_soubor)  # Otevře logovací soubor pro zapisování tahů[cite: 6]
        # Vytvoří GameManager a předá mu plochu, revizor i logger[cite: 5, 6, 8, 12]
        self.game_manager = GameManager(
            plocha=plocha,
            revizor_tahu=revizor,
            game_logger=self.logger
        )

    def spust(self):  # Nastaví hlavní okno Tk a spustí hlavní událostní smyčku hry
        self.priprav_hru()  # Připraví herní logiku před otevřením okna
        self.root = Tk()  # Vytvoří hlavní okno operačního systému
        self.root.title(self.titulek)  # Nastaví název okna
        # Vytvoří náš herní Frame a předá mu připravený GameManager[cite: 5, 25]
        self.hlavni_okno = HlavniOknoFrme(self.root, game_manager=self.game_manager)
        self.hlavni_okno.pack(fill="both", expand=True)  # Vloží herní panel do hlavního okna

        try:
            self.root.mainloop()  # Spustí aplikaci a čeká na kliknutí / události uživatele
        finally:
            # Při zavření okna bezpečně uzavřeme logovací soubor, pokud existuje[cite: 6]
            if self.logger is not None:
                self.logger.zavri()


if __name__ == "__main__":  # Spustí se pouze tehdy, když spustíš přímo soubor spoustec.py
    aplikace = SpoustecHry(titulek="Moje Šachy", log_soubor="partie_log.txt")
    aplikace.spust()