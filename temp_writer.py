from pathlib import Path


class TempFileWriter:

    def __enter__(self):
        self.filepath = Path("temp.txt")
        self.f = self.filepath.open("w", encoding="utf-8")

        print("[LOG] Ouverture du fichier temporaire")

        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):
        try:
            self.f.close()
        finally:
            self.filepath.unlink()

        print("[LOG] Fermeture et suppression du fichier")

        if exc_type is not None:
            print(f"[ERREUR] {exc_val}")

        return False