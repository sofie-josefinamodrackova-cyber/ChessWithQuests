try:
    from export.export_writer import ExportWriter  # Import při spuštění z kořenové složky projektu
except ImportError:
    from export_writer import ExportWriter  # Záložní import při spuštění přímo ze složky export


class MetaDataWriter(ExportWriter):  # Konkrétní třída dědící z ExportWriter pro export metadat o hře
    def export(self, data, nazev_souboru=None):  # Zpracuje a vrátí metadata partie (hráči, datum, výsledek)
        if isinstance(data, dict):  # Pokud jsou data slovník
            # Vytáhneme podslovník "metadata", nebo použijeme přímo předaný slovník
            metadata = data.get("metadata", data)
        else:
            metadata = {"info": str(data)}  # Pokud přišel jiný typ dat, zabalíme ho do slovníku

        if nazev_souboru is not None:  # Volitelné uložení metadat do textového souboru
            with open(nazev_souboru, "w", encoding="utf-8") as soubor:
                for klic, hodnota in metadata.items():  # Projdeme všechny dvojice klíč-hodnota
                    soubor.write(f"{klic}: {hodnota}\n")

        return metadata  # Vrátíme slovník s metadaty
