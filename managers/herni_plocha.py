class HerniPlocha:  # Třída reprezentující šachovnici (8x8 políček) a vyhozené figurky
    def __init__(self):  # Konstruktor, zavolá se při vytvoření objektu HerniPlocha
        self.rozmery = (8, 8)  # Rozměry desky: 8 sloupců (šířka) x 8 řádků (výška)
        sirka, vyska = self.rozmery  # Rozbalení n-tice do dvou proměnných
        # Vytvoření 2D seznamu (matice) 8x8 naplněného hodnotou None (prázdná pole)
        self.herni_deska = [[None for _ in range(sirka)] for _ in range(vyska)]

        self.vyhozene_figurky_b = []  # Seznam sebraných bílých figurek
        self.vyhozene_figurky_c = []  # Seznam sebraných černých figurek

    def vrat_obsah(self, souradnice):  # Vrátí figurku (nebo None) na daných souřadnicích (x, y)
        x, y = souradnice  # Rozbalení souřadnic na sloupec x a řádek y
        if not (0 <= x < 8 and 0 <= y < 8):  # Kontrola, zda souřadnice neleží mimo desku
            return None  # Mimo desku nic není, vrátíme None
        return self.herni_deska[y][x]  # V matici je první index řádek (y) a druhý sloupec (x)

    def nastav_obsah(self, souradnice, figurka):  # Zapíše figurku nebo None na políčko (x, y)
        x, y = souradnice  # Rozbalení souřadnic
        if 0 <= x < 8 and 0 <= y < 8:  # Zápis povolíme jen uvnitř šachovnice
            self.herni_deska[y][x] = figurka  # Uložení reference na figurku (nebo None)

    def posun_figurky(self, tah):  # Přesune figurku podle objektu tah (vychozi_pozice -> cilova_pozice)
        x1, y1 = tah.vychozi_pozice  # Výchozí souřadnice (x1, y1)
        x2, y2 = tah.cilova_pozice  # Cílové souřadnice (x2, y2)
        if not (0 <= x1 < 8 and 0 <= y1 < 8 and 0 <= x2 < 8 and 0 <= y2 < 8):  # Ověření mezí desky
            return False  # Neplatné souřadnice, posun neproveden

        figurka = self.herni_deska[y1][x1]  # Vezmeme figurku ze startovního pole
        cilova_figurka = self.herni_deska[y2][x2]  # Podíváme se, zda na cílovém poli něco stojí

        if cilova_figurka is not None:  # Pokud na cílovém poli stojí soupeřova figurka (braní)
            barva = str(getattr(cilova_figurka, "barva", "")).lower()  # Bezpečně zjistíme její barvu
            if barva in ("b", "bila", "bílá", "white"):  # Rozlišení bílé a černé barvy
                self.vyhozene_figurky_b.append(cilova_figurka)  # Přidání mezi vyhozené bílé
            else:
                self.vyhozene_figurky_c.append(cilova_figurka)  # Přidání mezi vyhozené černé

        self.herni_deska[y1][x1] = None  # Původní políčko zůstane prázdné
        self.herni_deska[y2][x2] = figurka  # Figurka se umístí na cílové políčko
        return True  # Posun proběhl v pořádku

    def nahrad_figurku(self, nova_figurka, tah):  # Nahradí figurku na cílovém poli (např. proměna pěšce)
        x, y = tah.cilova_pozice  # Cílové souřadnice
        if 0 <= x < 8 and 0 <= y < 8:  # Kontrola rozsahu desky
            self.herni_deska[y][x] = nova_figurka  # Vložení nové figurky na pole