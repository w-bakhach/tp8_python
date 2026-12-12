from pathlib import Path
from temp_writer import TempFileWriter
from context_manager import temp_file
from multi_files import ecrire_fichiers


print("--- Partie 1 : Gestion manuelle ---")

with TempFileWriter() as f:
    f.write("Contenu temporaire\n")

print("Fichier existe :", Path("temp.txt").exists())


print("\n--- Partie 2 : Contextmanager ---")

with temp_file() as f:
    f.write("Autre test\n")

print("Fichier existe :", Path("temp.txt").exists())


print("\n--- Partie 3 : ExitStack ---")

paths = ["a.txt", "b.txt", "c.txt"]

ecrire_fichiers(paths)


print("\n--- Test avec exception ---")

try:
    with TempFileWriter() as f:
        f.write("Test exception\n")
        raise ValueError("Erreur volontaire")

except ValueError as e:
    print("Exception capturée :", e)

print("Fichier existe :", Path("temp.txt").exists())

from contextlib import ExitStack
from connection_manager import ConnectionManager
from logger import Logger


print("\n--- Exercice 2 ---")

# Partie 1 : Connexion simple

print("\n--- Connexion simple ---")

with ConnectionManager("Serveur X") as conn:
    print("Connexion active :", conn.connected)

print("Connexion active :", conn.connected)


# Partie 2 : Connexion et fichier de logs

print("\n--- Connexion avec logs ---")

with ExitStack() as stack:
    log = stack.enter_context(
        open("log.txt", "a", encoding="utf-8")
    )

    conn = stack.enter_context(
        ConnectionManager("Serveur X")
    )

    logger = Logger(log)

    logger.journaliser(
        f"Tâche effectuée sur {conn.service_name}"
    )

print("Fichier fermé :", log.closed)
print("Connexion fermée :", not conn.connected)


# Partie 3 : Simulation d'une erreur

print("\n--- Simulation d'erreur ---")

try:
    with ExitStack() as stack:
        log = stack.enter_context(
            open("log.txt", "a", encoding="utf-8")
        )

        conn = stack.enter_context(
            ConnectionManager("Base Y")
        )

        logger = Logger(log)

        try:
            raise RuntimeError("Erreur de traitement")

        except RuntimeError as e:
            logger.journaliser(f"Erreur : {e}")
            raise

except RuntimeError as e:
    print("Exception capturée :", e)

print("Fichier fermé :", log.closed)
print("Connexion fermée :", not conn.connected)


# Extension : Plusieurs connexions

print("\n--- Connexions multiples ---")

with ExitStack() as stack:
    services = ["Serveur A", "Serveur B", "Base C"]

    connexions = [
        stack.enter_context(ConnectionManager(service))
        for service in services
    ]

    for conn in connexions:
        print(f"Traitement sur {conn.service_name}")

        from batch_processor import BatchProcessor

print("\n--- Exercice 3 ---")

# Traitement normal
print("\n--- Traitement normal ---")

with BatchProcessor("operations.csv") as batch:
    batch.traiter()

print("CSV fermé :", batch.fichier_csv.closed)
print("Journal fermé :", batch.journal.closed)


# Traitement avec exception
print("\n--- Traitement avec erreur ---")

try:
    with BatchProcessor("operations_erreur.csv") as batch:
        batch.traiter()

except (RuntimeError, OSError) as e:
    print("Exception capturée :", e)

print("CSV fermé :", batch.fichier_csv.closed)
print("Journal fermé :", batch.journal.closed)