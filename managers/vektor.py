class Vektor:  # Třída reprezentující 2D vektor posunu (x = sloupec, y = řádek)
    def __init__(self, x=0, y=0):  # Konstruktor vektoru se složkami x a y[cite: 24]
        self.x = x  # Posun ve vodorovném směru (osa x)[cite: 24]
        self.y = y  # Posun ve svislém směru (osa y)[cite: 24]

    def na_tuple(self):  # Převede vektor na dvojici (x, y) pro snadné porovnávání se souřadnicemi
        return (self.x, self.y)

    def __add__(self, jiny):  # Umožní sčítat dva vektory operátorem + (např. pozice + vektor)
        if isinstance(jiny, Vektor):
            return Vektor(self.x + jiny.x, self.y + jiny.y)
        if isinstance(jiny, (tuple, list)) and len(jiny) == 2:
            return (self.x + jiny[0], self.y + jiny[1])
        return NotImplemented

    def __mul__(self, nasobek):  # Umožní vynásobit vektor číslem (např. delší krok věže nebo střelce)
        if isinstance(nasobek, (int, float)):
            return Vektor(self.x * nasobek, self.y * nasobek)
        return NotImplemented

    def __eq__(self, druhy):  # Porovná rovnost dvou vektorů nebo vektoru s dvojicí (x, y)
        if isinstance(druhy, Vektor):
            return self.x == druhy.x and self.y == druhy.y
        if isinstance(druhy, (tuple, list)) and len(druhy) == 2:
            return self.x == druhy[0] and self.y == druhy[1]
        return False

    def __repr__(self):  # Přehledný textový zápis vektoru při ladění
        return f"Vektor({self.x}, {self.y})"