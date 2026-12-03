# kwest_manager.py
class KwestManager:  # Správce úkolů v rámci hry
    def __init__(self):
        self.ukoly = []  # Všechny dostupné úkoly
        self.aktivni_ukoly = []  # Právě aktivní úkoly
        self.splnene_ukoly = []  # Už splněné úkoly

    def splneno(self, ukol_id):  # Označí úkol se zadaným ID jako splněný
        for quest in self.ukoly:  # Prochází seznam všech úkolů
            if getattr(quest, "id", None) == ukol_id:  # Porovná ID úkolu s hledaným ukol_id
                quest.splneno = True  # Nastaví příznak splnění na True
                if quest not in self.splnene_ukoly:  # Přidá do splněných, pokud tam ještě není
                    self.splnene_ukoly.append(quest)
                return True  # Úkol nalezen a označen jako splněný
        return False  # Úkol s tímto ID se nenašel

    def zkontroluj(self, hra):  # Místo pro automatickou kontrolu úkolů podle stavu hry
        pass
