# game_timer.py
class GameTimer:  # Jednoduchý časovač pro dva hráče (index 0 a 1)
    def __init__(self):
        self.cas_hrace = [0, 0]  # Seznam časů v sekundách pro prvního a druhého hráče

    def nuluj_cas(self):  # Vynuluje čas oběma hráčům
        self.cas_hrace = [0, 0]

    def pocitej_cas(self, hrac_index, prirustek_sekund=1):  # Přičte uplynulé sekundy danému hráči
        if 0 <= hrac_index < len(self.cas_hrace):  # Kontrola, že index hráče existuje (0 nebo 1)
            self.cas_hrace[hrac_index] += prirustek_sekund  # Přičtení času
