try:
    from export.export_writer import ExportWriter  # Import při spuštění z kořenové složky projektu
except ImportError:
    from export_writer import ExportWriter  # Záložní import při spuštění přímo ze složky export


class ChessNotationWriter(ExportWriter):  # Konkrétní třída dědící z ExportWriter pro zápis tahů
    def export(self, data, nazev_souboru=None):  # Převede seznam tahů na textovou notaci (a volitelně uloží)
        # Pokud dostaneme slovník s klíčem "tahy", vytáhneme seznam tahů; jinak bereme přímo data
        tahy = data.get("tahy", []) if isinstance(data, dict) else data

        if not tahy:  # Pokud zatím nebyly odehrány žádné tahy
            vystup = "Žádné tahy k exportu."
            print(vystup)
            return vystup

        radky = []  # Pomocný seznam pro jednotlivé řádky zápisu partie
        for cislo_tahu, tah in enumerate(tahy, start=1):  # Procházíme tahy a číslujeme je od 1
            if hasattr(tah, "vychozi_pozice") and hasattr(tah, "cilova_pozice"):  # Pokud jde o objekt Tah
                nazev_figurky = getattr(tah.figurka, "nazev", "Figurka")  # Zjistíme název figurky
                # Převedeme souřadnice (0..7) na klasické šachové sloupce a-h a řádky 1-8
                odkud = self._souradnice_na_sachovnici(tah.vychozi_pozice)
                kam = self._souradnice_na_sachovnici(tah.cilova_pozice)
                radky.append(f"{cislo_tahu}. {nazev_figurky}: {odkud} -> {kam}")
            else:
                radky.append(f"{cislo_tahu}. {tah}")  # Záložní zápis, pokud je tah uložen jen jako text

        vystup = "\n".join(radky)  # Spojíme všechny řádky do jednoho textového bloku
        print(vystup)  # Vypíšeme notaci do konzole

        if nazev_souboru is not None:  # Pokud byl zadán název souboru, uložíme zápis i na disk
            with open(nazev_souboru, "w", encoding="utf-8") as soubor:
                soubor.write(vystup)

        return vystup  # Vrátíme výsledný textový zápis

    def _souradnice_na_sachovnici(self, pozice):  # Pomocná metoda: (0, 0) -> "a8", (4, 6) -> "e2"
        x, y = pozice
        sloupce = "abcdefgh"  # Převod indexu sloupce 0..7 na písmeno a..h
        if 0 <= x < 8 and 0 <= y < 8:
            return f"{sloupce[x]}{8 - y}"  # Řádek 0 nahoře odpovídá 8. řadě v šachách
        return str(pozice)
