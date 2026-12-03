try:
    from models.figurka import Figurka  # Import při spuštění z kořenové složky projektu[cite: 23]
except ImportError:
    from figurka import Figurka  # Záložní import při spuštění přímo ze složky models[cite: 23]


class Strelec(Figurka):  # Třída střelce dědící z Figurka[cite: 23]
    def __init__(self, barva):  # Konstruktor střelce[cite: 23]
        super().__init__("Střelec", barva)  # Nastaví název "Střelec" a barvu figurky[cite: 23]
        self.skok = False  # Střelec nepřeskakuje jiné figurky[cite: 23]
        # Střelec se pohybuje pouze po úhlopříčkách (všechny 4 diagonální směry)[cite: 23]
        self.vektory = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        self.vektory_utoku = self.vektory  # Útočí po stejných úhlopříčkách[cite: 23]

