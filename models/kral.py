try:
    from models.figurka import Figurka
except ImportError:
    from figurka import Figurka


class Kral(Figurka):
    def __init__(self, barva):
        super().__init__("Král", barva)
        self.skok = False
        self.jen_jedno_pole = True  # Král chodí jen o 1 pole
        self.vektory = [(0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1)]
        self.vektory_utoku = self.vektory
