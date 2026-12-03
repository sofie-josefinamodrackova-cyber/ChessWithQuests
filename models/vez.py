try:
    from models.figurka import Figurka  # Import při spuštění z kořenové složky projektu[cite: 24]
except ImportError:
    from figurka import Figurka  # Záložní import při spuštění přímo ze složky models[cite: 24]


class Vez(Figurka):  # Třída věže dědící z Figurka[cite: 24]
    def __init__(self, barva):  # Konstruktor věže[cite: 24]
        super().__init__("Věž", barva)  # Nastaví název "Věž" a barvu figurky[cite: 24]
        self.skok = False  # Věž nepřeskakuje jiné figurky[cite: 24]
        # Věž se pohybuje pouze vodorovně a svisle (nahoru, dolů, vpravo, vlevo)[cite: 24]
        self.vektory = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        self.vektory_utoku = self.vektory  # Útočí stejnými 4 směry[cite: 24]