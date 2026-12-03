from abc import ABC, abstractmethod  # Import nástrojů pro tvorbu abstraktní třídy v Pythonu


class ExportWriter(ABC):  # Abstraktní rodičovská třída (šablona) pro všechny exportéry
    def __init__(self):  # Konstruktor rodičovské třídy
        pass  # Zatím nepotřebuje žádné počáteční nastavení

    @abstractmethod  # Dekorátor vynucující, že každý potomek musí metodu export napsat po svém
    def export(self, data):  # Společné rozhraní pro export jakýchkoliv dat
        pass  # Samotná abstraktní třída metodu nevykonává, jen definuje její název a parametr