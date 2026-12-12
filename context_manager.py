from pathlib import Path
from contextlib import contextmanager


@contextmanager
def temp_file():
    path = Path("temp.txt")
    f = path.open("w", encoding="utf-8")

    print("[LOG] Ouverture du fichier temporaire")

    try:
        yield f

    finally:
        try:
            f.close()
        finally:
            path.unlink()

        print("[LOG] Fermeture et suppression du fichier")