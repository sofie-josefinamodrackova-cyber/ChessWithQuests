# user_manager.py
class UserManager:  # Správce uživatelských dat, logů a historie
    def __init__(self):
        self.id_uzivatele = None  # ID aktuálně přihlášeného / vybraného uživatele
        self.log_uzivatele = ""  # Textový log událostí uživatele
        self.historie_uzivatele = ""  # Historie aktivit uživatele
        self.uzivatele = []  # Seznam evidovaných uživatelů

    def pridej_zaznam(self, text):  # Přidá nový řádek do logu i historie uživatele
        self.log_uzivatele += f"{text}\n"
        self.historie_uzivatele += f"{text}\n"