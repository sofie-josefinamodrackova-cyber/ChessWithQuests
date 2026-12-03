class GameLogger:  # Třída pro zapisování průběhu tahů do textového souboru
    def __init__(self, soubor=None):
        self.soubor = None  # Otevřený souborový objekt (na začátku zavřený / None)
        self.nazev_souboru = soubor  # Název nebo cesta k souboru
        if soubor is not None:  # Pokud byl název souboru předán už při vytváření
            self.vytvor_soubor(soubor)  # Hned soubor otevřeme/vytvoříme

    def vytvor_soubor(self, nazev_souboru):  # Otevře soubor pro připisování záznamů
        self.nazev_souboru = nazev_souboru
        self.soubor = open(nazev_souboru, "a", encoding="utf-8")  # "a" = append (přidává na konec), UTF-8 kvůli diakritice

    def uloz_tah(self, tah):  # Zapíše jeden tah do souboru
        if self.soubor is not None:  # Zapíšeme pouze pokud je soubor otevřený
            zaznam = f"{tah}\n"  # Převede tah na řádek textu s odřádkováním na konci
            self.soubor.write(zaznam)  # Zapíše text do bufferu souboru
            self.soubor.flush()  # Okamžitě vyprázdní buffer na disk, aby data nezmizela

    def zavri(self):  # Bezpečně zavře soubor
        if self.soubor is not None:
            self.soubor.close()  # Zavře souborový deskriptor
            self.soubor = None  # Označí, že už není otevřený žádný soubor