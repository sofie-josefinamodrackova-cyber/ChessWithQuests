# hrac.py
class Hrac:  # Reprezentuje hráče v konkrétní šachové partii
    def __init__(self, uzivatel, barva):
        self.uzivatel = uzivatel  # Propojení na uživatelský účet / profil
        self.barva = barva  # Barva figur ("bila" nebo "cerna")
        self.id = getattr(uzivatel, "id", None)  # Převezme id z uživatele, pokud ho má

    def get_elo_rating(self):  # Vrátí ELO hodnocení uživatele (nebo výchozích 1000)
        return getattr(self.uzivatel, "elo", 1000)
