from datetime import datetime


class ConnectionManager:

    def __init__(self, service_name):
        self.service_name = service_name
        self.connected = False

    def __enter__(self):
        self.connected = True

        print(f"[{datetime.now()}] Connexion à {self.service_name} établie.")

        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.connected = False

        print(f"[{datetime.now()}] Déconnexion de {self.service_name}.")

        if exc_type:
            print(f"Erreur détectée : {exc_type.__name__} — {exc_value}")

        return False