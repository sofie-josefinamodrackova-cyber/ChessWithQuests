try:
    from models.figurka import Figurka  # Import při spuštění z kořenové složky projektu[cite: 18]
except ImportError:
    from figurka import Figurka  # Záložní import při spuštění přímo ze složky models[cite: 18]


class Dama(Figurka):  # Třída dámy dědící z Figurka[cite: 18]
    def __init__(self, barva):  # Konstruktor dámy[cite: 18]
        super().__init__("Dáma", barva)  # Nastaví název "Dáma" a barvu figurky[cite: 18]
        self.skok = False  # Dáma neskáče přes jiné figurky[cite: 18]
        # Dáma kombinuje směry věže i střelce (všech 8 směrů, libovolný počet polí)[cite: 18]
        self.vektory = [(0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1)]
        self.vektory_utoku = self.vektory  # Útočí stejnými směry jako se pohybuje[cite: 18]
