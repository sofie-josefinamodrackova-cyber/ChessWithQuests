class Uzivatel:  # Třída reprezentující uživatelský účet / profil hráče
    def __init__(self, uzivatelske_jmeno, jmeno, email, elo=1000):  # Konstruktor uživatele (výchozí ELO 1000)
        self.id = uzivatelske_jmeno  # Unikátní identifikátor uživatele (navazuje na GameManager.najdi_uzivatele)
        self.uzivatelske_jmeno = uzivatelske_jmeno  # Přihlašovací / uživatelské jméno
        self.jmeno = jmeno  # Skutečné nebo zobrazované jméno uživatele
        self.email = email  # E-mailová adresa uživatele
        self.elo = elo  # Šachové hodnocení ELO (na začátku 1000)
        self.splnene_kwesty = []  # Seznam splněných questů / úkolů daného uživatele[cite: 23]

    def pridej_kwest(self, kwest):  # Přidá splněný quest do seznamu uživatele
        if kwest is not None and kwest not in self.splnene_kwesty:  # Zabrání uložení stejného questu dvakrát
            self.splnene_kwesty.append(kwest)  # Přidá quest na konec seznamu[cite: 23]

    def zmen_elo(self, zmena):  # Upraví ELO hodnocení o kladnou nebo zápornou změnu
        self.elo += zmena  # Přičte (nebo odečte) body z ELO
        return self.elo  # Vrátí nové aktuální ELO

    def __str__(self):  # Textový popis uživatele pro výpisy a ladění
        return f"Uzivatel({self.uzivatelske_jmeno}, ELO={self.elo})"