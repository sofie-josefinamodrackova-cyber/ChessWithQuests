try:
    from models.figurka import Figurka  # Import základní třídy Figurka[cite: 21]
except ImportError:
    from figurka import Figurka  # Záložní import při spuštění ze složky models[cite: 21]

try:
    from managers.vektor import Vektor  # Volitelný import třídy Vektor, pokud existuje[cite: 21]
except ImportError:
    Vektor = object  # Pokud Vektor neexistuje, použijeme obyčejný object, aby import nespadl


class Kun(Figurka, Vektor):  # Třída koně (jezdce) dědící z Figurka (a případně Vektor)[cite: 21]
    def __init__(self, barva):  # Konstruktor koně[cite: 21]
        super().__init__("Kůň", barva)  # Nastaví název "Kůň" a barvu figurky[cite: 21]
        self.skok = True  # Kůň jako jediný smí přeskakovat ostatní figurky[cite: 21]
        # 8 typických skoků do písmene "L" (2 pole jedním směrem, 1 pole kolmo)[cite: 21]
        self.vektory = [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)]
        self.vektory_utoku = self.vektory  # Kůň bere přesně na políčka, kam skáče[cite: 21]
