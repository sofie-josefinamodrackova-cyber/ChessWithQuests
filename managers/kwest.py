# kwest.py
class Kwest:  # Třída pro jeden herní úkol / quest
    def __init__(self, nazev, popis, id_ukolu=None):
        self.id = id_ukolu  # Unikátní identifikátor úkolu
        self.nazev = nazev  # Krátký název úkolu
        self.popis = popis  # Popis toho, co má hráč splnit
        self.splneno = False  # Stav splnění (na začátku nesplněno)

    def validate(self):  # Vrátí, zda je úkol splněn
        return self.splneno