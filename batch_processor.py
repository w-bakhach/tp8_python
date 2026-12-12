import csv
from datetime import datetime
from contextlib import ExitStack


class BatchProcessor:

    def __init__(self, chemin_csv):
        self.chemin_csv = chemin_csv

    def __enter__(self):
        with ExitStack() as stack:
            try:
                self.fichier_csv = stack.enter_context(
                    open(self.chemin_csv, "r",
                         encoding="utf-8", newline="")
                )

                self.journal = stack.enter_context(
                    open("journal.log", "a", encoding="utf-8")
                )

                self.lecteur = csv.reader(
                    self.fichier_csv, delimiter=";", strict=True
                )

                self.journaliser("Début du traitement")

            except OSError as e:
                raise OSError(f"Erreur d'ouverture ou d'écriture : {e}") from e

            self.stack = stack.pop_all()

        return self

    def journaliser(self, message):
        try:
            self.journal.write(f"[{datetime.now()}] {message}\n")
            self.journal.flush()

        except (OSError, UnicodeError) as e:
            raise OSError(f"Erreur d'écriture du journal : {e}") from e

    def traiter(self):
        try:
            for ligne in self.lecteur:

                if not ligne:
                    continue

                operation = " ".join(ligne)

                self.journaliser(f"Début : {operation}")

                if operation == "ERREUR":
                    raise RuntimeError("Erreur de traitement simulée")

                print("Traitement :", operation.upper())

                self.journaliser(f"Fin : {operation}")

        except (csv.Error, OSError, UnicodeError) as e:
            raise RuntimeError(f"Erreur de lecture ou de traitement : {e}") from e

    def __exit__(self, exc_type, exc_value, traceback):
        try:
            if exc_type is not None:
                self.journaliser(f"Erreur : {exc_value}")

            self.journaliser("Fin du traitement")

        finally:
            self.stack.close()

        return False
    