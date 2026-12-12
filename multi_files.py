from contextlib import ExitStack


def ecrire_fichiers(paths):

    with ExitStack() as stack:

        files = []

        for p in paths:
            f = stack.enter_context(
                open(p, "w", encoding="utf-8")
            )

            files.append(f)
            print(f"[LOG] Ouverture de {p}")

        for f in files:
            f.write("test\n")

    for f in files:
        print(f"[LOG] {f.name} fermé : {f.closed}")