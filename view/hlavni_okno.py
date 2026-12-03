from datetime import date, datetime
from tkinter import Tk, Frame, Canvas, Label, Button, Text, Scrollbar, messagebox, END, NORMAL, DISABLED

try:
    from managers.game_manager import GameManager  # Spuštění z kořenové složky projektu
    from managers.hrac import Hrac
    from managers.uzivatel import Uzivatel
except ImportError:
    from game_manager import GameManager  # Záložní import při spuštění ze složky managers
    from hrac import Hrac
    from uzivatel import Uzivatel

try:
    from export.chess_notation_writer import ChessNotationWriter
    from export.metadata_writer import MetaDataWriter
except ImportError:
    from chess_notation_writer import ChessNotationWriter
    from metadata_writer import MetaDataWriter

# ---------- vzhled ----------
BG, PANEL, OKRAJ = "#14110f", "#1f1a17", "#2e2723"
TEXT, SEDA, AKCENT = "#f5efe6", "#8a7f75", "#f59e0b"
SVETLE_POLE, TMAVE_POLE = "#f0d9b5", "#b58863"
POSLEDNI_TAH, VYBER, NAPOVEDA = "#cdd26a", "#f6f669", "#3b9c5a"
FONT_FIGUREK = "Segoe UI Symbol"

SYMBOLY = {"Král": "♚", "Dáma": "♛", "Věž": "♜", "Střelec": "♝", "Kůň": "♞", "Pesak": "♟"}
NAZVY = {"Pesak": "Pěšec"}
FORMATY = [(60, 0, "1+0"), (180, 2, "3+2"), (300, 3, "5+3"), (600, 0, "10+0")]  # (sekundy, přírůstek, popisek)


def pole_na_text(pozice):  # (4, 6) -> "e2"
    x, y = pozice
    return f"{'abcdefgh'[x]}{8 - y}"


def cas_na_text(sekundy):
    return f"{sekundy // 60:02d}:{sekundy % 60:02d}"


class HlavniOknoFrme(Frame):  # Hlavní grafický panel hry
    def __init__(self, root, game_manager=None):
        super().__init__(root, bg=BG)
        self.root = root
        try:
            root.title("Šachy MVC")
            root.configure(bg=BG)
        except Exception:
            pass

        self.velikost = 64  # Velikost jednoho políčka v pixelech

        if game_manager is not None and game_manager.hraci:
            self.hraci = game_manager.hraci
        else:
            self.hraci = [
                Hrac(Uzivatel("bily_hrac", "Bílý hráč", ""), "bila"),
                Hrac(Uzivatel("cerny_hrac", "Černý hráč", ""), "cerna"),
            ]
        if game_manager is None:
            game_manager = GameManager(hraci=self.hraci)
            game_manager.nova_hra()
        self.game_manager = game_manager
        self.plocha = game_manager.plocha

        self.format = FORMATY[2]  # 5+3
        self.zbyva = [self.format[0], self.format[0]]
        self.vybrane = None
        self.cile = []
        self.posledni = None
        self.konec_oznamen = False
        self.after_id = None

        self._postav_okno()
        self._vykresli_pole()
        self._prekresli()
        self._aktualizuj_vse()
        self._zapis_log("Hra zahájena.")

        self.bind("<Destroy>", self._pri_zruseni)
        self._tik()

    # ---------- stavba okna ----------
    def _tlacitko(self, rodic, text, prikaz, aktivni=False):
        return Button(rodic, text=text, command=prikaz, bd=0, relief="flat", cursor="hand2",
                      bg=AKCENT if aktivni else OKRAJ, fg="black" if aktivni else TEXT,
                      activebackground=AKCENT, activeforeground="black",
                      font=("Segoe UI", 10, "bold"), padx=12, pady=5)

    def _panel_hrace(self, rodic, hrac):
        panel = Frame(rodic, bg=PANEL, highlightthickness=1, highlightbackground=OKRAJ)
        jmeno = getattr(hrac.uzivatel, "jmeno", "Hráč")
        login = getattr(hrac.uzivatel, "uzivatelske_jmeno", "")
        Label(panel, text=jmeno, bg=PANEL, fg=TEXT, font=("Segoe UI", 13, "bold"), anchor="w").pack(fill="x", padx=12, pady=(8, 0))
        Label(panel, text=f"@{login}  ·  {hrac.get_elo_rating()} ELO", bg=PANEL, fg=AKCENT,
              font=("Consolas", 10), anchor="w").pack(fill="x", padx=12)
        sebrane = Label(panel, text="Žádné sebrané figurky", bg=PANEL, fg=SEDA,
                        font=(FONT_FIGUREK, 14), anchor="w")
        sebrane.pack(fill="x", padx=12, pady=(2, 8))
        return panel, sebrane

    def _postav_okno(self):
        # Horní lišta
        lista = Frame(self, bg=BG)
        lista.grid(row=0, column=0, columnspan=2, sticky="ew", padx=20, pady=(14, 8))
        Label(lista, text="♞ Šachy MVC", bg=BG, fg=TEXT, font=("Segoe UI", 18, "bold")).pack(side="left")
        self._tlacitko(lista, "↻ Nová hra", self._nova_hra, aktivni=True).pack(side="right")

        # Levý sloupec: hráči a šachovnice
        levy = Frame(self, bg=BG)
        levy.grid(row=1, column=0, padx=(20, 10), pady=(0, 16), sticky="n")
        self.panel_cerny, self.sebrane_cerny = self._panel_hrace(levy, self.hraci[1])
        self.panel_cerny.pack(fill="x", pady=(0, 8))
        self.herni_deska = Canvas(levy, width=8 * self.velikost, height=8 * self.velikost,
                                  bg=BG, highlightthickness=0)
        self.herni_deska.pack()
        self.panel_bily, self.sebrane_bily = self._panel_hrace(levy, self.hraci[0])
        self.panel_bily.pack(fill="x", pady=(8, 0))
        self.herni_deska.bind("<Button-1>", self.reakce_na_klik)

        # Pravý sloupec: časy, notace, log
        pravy = Frame(self, bg=BG, width=400)
        pravy.grid(row=1, column=1, padx=(10, 20), pady=(0, 16), sticky="n")

        casy = Frame(pravy, bg=BG)
        casy.pack(fill="x")
        self.ramec_casu, self.popisky_casu = [], []
        for nazev in ("● BÍLÝ", "● ČERNÝ"):
            ramec = Frame(casy, bg=PANEL, highlightthickness=2, highlightbackground=OKRAJ)
            ramec.pack(side="left", expand=True, fill="x", padx=4)
            Label(ramec, text=nazev, bg=PANEL, fg=SEDA, font=("Segoe UI", 10, "bold")).pack(side="left", padx=10, pady=12)
            cas = Label(ramec, text="05:00", bg=PANEL, fg=TEXT, font=("Consolas", 22, "bold"))
            cas.pack(side="right", padx=10)
            self.ramec_casu.append(ramec)
            self.popisky_casu.append(cas)

        formaty = Frame(pravy, bg=BG)
        formaty.pack(fill="x", pady=(8, 8))
        Label(formaty, text="Časový formát:", bg=BG, fg=SEDA, font=("Segoe UI", 10)).pack(side="left", padx=4)
        self.tlacitka_formatu = []
        for f in reversed(FORMATY):
            t = self._tlacitko(formaty, f[2], lambda f=f: self._zmen_format(f), aktivni=(f == self.format))
            t.pack(side="right", padx=2)
            self.tlacitka_formatu.append((f, t))

        self.stav = Label(pravy, text="", bg=PANEL, fg=TEXT, font=("Segoe UI", 11, "bold"),
                          highlightthickness=1, highlightbackground=OKRAJ, pady=8)
        self.stav.pack(fill="x", pady=(0, 8))

        zalozky = Frame(pravy, bg=BG)
        zalozky.pack(fill="x")
        self.zalozka_notace = self._tlacitko(zalozky, "Notace (0)", lambda: self._zobraz_zalozku("notace"), aktivni=True)
        self.zalozka_notace.pack(side="left", padx=(0, 4))
        self.zalozka_log = self._tlacitko(zalozky, "Log (0)", lambda: self._zobraz_zalozku("log"))
        self.zalozka_log.pack(side="left")
        self._tlacitko(zalozky, "⬇ Uložit záznam", self._uloz_zaznam).pack(side="right")

        telo = Frame(pravy, bg=PANEL, highlightthickness=1, highlightbackground=OKRAJ)
        telo.pack(fill="both", pady=(6, 0))
        self.text_notace = self._textove_pole(telo)
        self.text_log = self._textove_pole(telo)
        self.text_notace.master.pack(fill="both")
        self.pocet_notace = 0
        self.pocet_log = 0

    def _textove_pole(self, rodic):
        ramec = Frame(rodic, bg=PANEL)
        text = Text(ramec, width=44, height=17, bg=PANEL, fg=TEXT, bd=0, highlightthickness=0,
                    font=("Consolas", 11), state=DISABLED, wrap="word", padx=10, pady=8)
        sb = Scrollbar(ramec, command=text.yview)
        text.config(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        text.pack(side="left", fill="both")
        return text

    def _zobraz_zalozku(self, jmeno):
        self.text_notace.master.pack_forget()
        self.text_log.master.pack_forget()
        if jmeno == "notace":
            self.text_notace.master.pack(fill="both")
        else:
            self.text_log.master.pack(fill="both")
        self.zalozka_notace.config(bg=AKCENT if jmeno == "notace" else OKRAJ, fg="black" if jmeno == "notace" else TEXT)
        self.zalozka_log.config(bg=AKCENT if jmeno == "log" else OKRAJ, fg="black" if jmeno == "log" else TEXT)

    # ---------- kreslení ----------
    def _vykresli_pole(self):  # Pozadí šachovnice (kreslí se jen jednou)
        v = self.velikost
        for y in range(8):
            for x in range(8):
                barva = SVETLE_POLE if (x + y) % 2 == 0 else TMAVE_POLE
                self.herni_deska.create_rectangle(x * v, y * v, (x + 1) * v, (y + 1) * v, fill=barva, outline=barva)

    def _prekresli(self):  # Překreslí zvýraznění, souřadnice, nápovědu a figurky
        d = self.herni_deska
        v = self.velikost
        d.delete("dyn")

        for pole in (self.posledni or ()):
            x, y = pole
            d.create_rectangle(x * v, y * v, (x + 1) * v, (y + 1) * v, fill=POSLEDNI_TAH, outline=POSLEDNI_TAH, tags="dyn")
        if self.vybrane is not None:
            x, y = self.vybrane
            d.create_rectangle(x * v, y * v, (x + 1) * v, (y + 1) * v, fill=VYBER, outline=VYBER, tags="dyn")

        for i in range(8):  # Souřadnice v rozích polí
            barva_r = TMAVE_POLE if i % 2 == 0 else SVETLE_POLE
            d.create_text(5, i * v + 8, text=str(8 - i), anchor="w", fill=barva_r, font=("Segoe UI", 8, "bold"), tags="dyn")
            barva_s = TMAVE_POLE if (i + 7) % 2 == 0 else SVETLE_POLE
            d.create_text(i * v + v - 5, 8 * v - 8, text="abcdefgh"[i], anchor="e", fill=barva_s, font=("Segoe UI", 8, "bold"), tags="dyn")

        for y in range(8):
            for x in range(8):
                figurka = self.plocha.vrat_obsah((x, y))
                if figurka is None:
                    continue
                bila = figurka.barva == "bila"
                vypln, obrys = ("#ffffff", "#1a1a1a") if bila else ("#1a1a1a", "#e8e8e8")
                sx, sy = x * v + v / 2, y * v + v / 2
                znak = SYMBOLY.get(figurka.nazev, "?")
                for dx, dy in ((-1.5, 0), (1.5, 0), (0, -1.5), (0, 1.5)):
                    d.create_text(sx + dx, sy + dy, text=znak, font=(FONT_FIGUREK, 34), fill=obrys, tags="dyn")
                d.create_text(sx, sy, text=znak, font=(FONT_FIGUREK, 34), fill=vypln, tags="dyn")

        for (x, y) in self.cile:  # Nápověda: kam může vybraná figurka táhnout
            sx, sy = x * v + v / 2, y * v + v / 2
            if self.plocha.vrat_obsah((x, y)) is None:
                d.create_oval(sx - 9, sy - 9, sx + 9, sy + 9, fill=NAPOVEDA, outline=NAPOVEDA, tags="dyn")
            else:
                d.create_oval(sx - 29, sy - 29, sx + 29, sy + 29, outline=NAPOVEDA, width=4, tags="dyn")

    def _aktualizuj_sebrane(self):
        # Bílí hráč sebral černé figurky (a naopak)
        self.sebrane_bily.config(text=" ".join(SYMBOLY[f.nazev] for f in self.plocha.vyhozene_figurky_c) or "Žádné sebrané figurky",
                                 fg=TEXT if self.plocha.vyhozene_figurky_c else SEDA)
        self.sebrane_cerny.config(text=" ".join(SYMBOLY[f.nazev] for f in self.plocha.vyhozene_figurky_b) or "Žádné sebrané figurky",
                                  fg=TEXT if self.plocha.vyhozene_figurky_b else SEDA)

    def _aktualizuj_casy(self):
        gm = self.game_manager
        for i in range(2):
            self.popisky_casu[i].config(text=cas_na_text(self.zbyva[i]))
            aktivni = (not gm.konec_hry) and ((gm.na_tahu == "bila") == (i == 0))
            self.ramec_casu[i].config(highlightbackground=AKCENT if aktivni else OKRAJ)

    def _aktualizuj_stav(self, zprava=""):
        gm = self.game_manager
        if gm.konec_hry:
            text = gm.vysledek or "Konec hry"
        else:
            text = "Na tahu: bílý" if gm.na_tahu == "bila" else "Na tahu: černý"
            if zprava:
                text += f"   |   {zprava}"
        self.stav.config(text=text)

    def _aktualizuj_vse(self, zprava=""):
        self._aktualizuj_casy()
        self._aktualizuj_sebrane()
        self._aktualizuj_stav(zprava)

    # ---------- texty (notace, log) ----------
    def _pridej(self, pole, radek):
        pole.config(state=NORMAL)
        pole.insert(END, radek + "\n")
        pole.see(END)
        pole.config(state=DISABLED)

    def _vymaz(self, pole):
        pole.config(state=NORMAL)
        pole.delete("1.0", END)
        pole.config(state=DISABLED)

    def _zapis_notaci(self, radek):
        self._pridej(self.text_notace, radek)
        self.pocet_notace += 1
        self.zalozka_notace.config(text=f"Notace ({self.pocet_notace})")

    def _zapis_log(self, radek):
        self._pridej(self.text_log, f"[{datetime.now().strftime('%H:%M:%S')}] {radek}")
        self.pocet_log += 1
        self.zalozka_log.config(text=f"Log ({self.pocet_log})")

    # ---------- ovládání ----------
    def reakce_na_klik(self, event):
        gm = self.game_manager
        if gm.konec_hry:
            return
        x = int(event.x // self.velikost)
        y = int(event.y // self.velikost)
        if not (0 <= x < 8 and 0 <= y < 8):
            return
        pole = (x, y)
        figurka = self.plocha.vrat_obsah(pole)

        if self.vybrane is not None and pole in self.cile:
            self._proved(self.vybrane, pole)
            return

        if figurka is not None and figurka.barva == gm.na_tahu and pole != self.vybrane:
            self.vybrane = pole
            self.cile = [t.cilova_pozice for t in gm.mozne_tahy() if t.vychozi_pozice == pole]
        else:
            self.vybrane = None
            self.cile = []
        self._prekresli()

    def _proved(self, odkud, kam):
        gm = self.game_manager
        figurka = self.plocha.vrat_obsah(odkud)
        bral = self.plocha.vrat_obsah(kam) is not None
        barva = gm.na_tahu
        uspech, zprava = gm.zadej_tah(odkud, kam)

        self.vybrane = None
        self.cile = []
        if not uspech:
            self._prekresli()
            self._aktualizuj_stav(zprava)
            return

        self.posledni = (odkud, kam)
        if barva == "bila":
            self.zbyva[0] += self.format[1]
        else:
            self.zbyva[1] += self.format[1]

        nazev = NAZVY.get(figurka.nazev, figurka.nazev)
        znak = "×" if bral else "→"
        radek = f"{len(gm.historie)}. {nazev} {pole_na_text(odkud)} {znak} {pole_na_text(kam)}"
        self._zapis_notaci(radek)
        kdo = "Bílý" if barva == "bila" else "Černý"
        self._zapis_log(f"{kdo}: {nazev} {pole_na_text(odkud)} {znak} {pole_na_text(kam)}")
        if zprava:
            self._zapis_log(zprava)

        self._prekresli()
        self._aktualizuj_vse(zprava)
        self._zkontroluj_konec()

    def _zkontroluj_konec(self):
        gm = self.game_manager
        if gm.konec_hry and not self.konec_oznamen:
            self.konec_oznamen = True
            self._zapis_log(gm.vysledek or "Konec hry")
            self.after(100, lambda: messagebox.showinfo("Konec hry", gm.vysledek or "Konec hry"))

    def _tik(self):  # Odpočítávání času po sekundách (běží od prvního tahu)
        gm = self.game_manager
        if not gm.konec_hry and gm.historie:
            i = 0 if gm.na_tahu == "bila" else 1
            self.zbyva[i] -= 1
            if self.zbyva[i] <= 0:
                self.zbyva[i] = 0
                gm.konec_hry = True
                vitez = "černý" if i == 0 else "bílý"
                gm.vysledek = f"Čas vypršel, vyhrává {vitez}"
                self._aktualizuj_stav()
                self._zkontroluj_konec()
            self._aktualizuj_casy()
        self.after_id = self.after(1000, self._tik)

    def _pri_zruseni(self, event):
        if event.widget is self and self.after_id is not None:
            self.after_cancel(self.after_id)
            self.after_id = None

    def _nova_hra(self):
        self.game_manager = GameManager(hraci=self.hraci)
        self.game_manager.nova_hra()
        self.plocha = self.game_manager.plocha
        self.zbyva = [self.format[0], self.format[0]]
        self.vybrane, self.cile, self.posledni = None, [], None
        self.konec_oznamen = False
        self._vymaz(self.text_notace)
        self._vymaz(self.text_log)
        self.pocet_notace = self.pocet_log = 0
        self.zalozka_notace.config(text="Notace (0)")
        self.zalozka_log.config(text="Log (0)")
        self._prekresli()
        self._aktualizuj_vse()
        self._zapis_log("Nová hra zahájena.")

    def _zmen_format(self, novy):
        gm = self.game_manager
        if gm.historie and not gm.konec_hry:
            if not messagebox.askyesno("Časový formát", "Změna formátu spustí novou hru. Pokračovat?"):
                return
        self.format = novy
        for f, tlacitko in self.tlacitka_formatu:
            tlacitko.config(bg=AKCENT if f == novy else OKRAJ, fg="black" if f == novy else TEXT)
        self._nova_hra()

    def _uloz_zaznam(self):
        gm = self.game_manager
        ChessNotationWriter().export({"tahy": gm.historie}, "partie.txt")
        MetaDataWriter().export({"metadata": {
            "bily": self.hraci[0].uzivatel.jmeno,
            "cerny": self.hraci[1].uzivatel.jmeno,
            "datum": date.today(),
            "format": self.format[2],
            "vysledek": gm.vysledek or "nedohráno",
        }}, "metadata.txt")
        self._zapis_log("Záznam uložen do partie.txt a metadata.txt")
        messagebox.showinfo("Uloženo", "Záznam byl uložen do partie.txt a metadata.txt")


if __name__ == "__main__":
    root = Tk()
    okno = HlavniOknoFrme(root)
    okno.pack()
    root.mainloop()
