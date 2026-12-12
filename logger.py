from datetime import datetime


class Logger:

    def __init__(self, fichier):
        self.fichier = fichier

    def journaliser(self, message):
        self.fichier.write(f"[{datetime.now()}] {message}\n")
        self.fichier.flush()