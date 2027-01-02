"""Baut ANLEITUNG-KOMPLETT.md aus README, Schritten und Vorlagen. Aufruf im Hauptordner: python werkzeug/zusammenbauen.py
Mit --pruefen wird nur verglichen, ob die Datei aktuell ist."""
import pathlib
import re
import sys

WURZEL = pathlib.Path(__file__).resolve().parent.parent
SCHRITTE = ["1-box-vorbereiten", "2-verbindung", "3-bridge", "4-bedienseite", "5-testen", "6-alexa", "7-wetterwaechter", "8-code-login", "fehlerhilfe"]
VORLAGEN = [("compose.yml", "yaml"), ("beispiel.env", "text"), ("Caddyfile", "text"), ("caddy-extra/alexa.caddy", "text"),
            ("appsettings.json", "json"), ("wg0.conf", "text"), ("web/index.html", "html"),
            ("alexa/lambda_function.py", "python"),
            ("code-login/Caddyfile", "text"), ("code-login/compose.override.yml", "yaml"), ("code-login/versand-eintragen.sh", "bash")]


def lies(pfad):
    return (WURZEL / pfad).read_text(encoding="utf-8").strip()


def ohne_links(text):
    """Links auf andere Dateien des Projekts werden zu Text, denn hier steht alles in einer Datei."""
    text = re.sub(r"!\[[^\]]*\]\([^)]+\)\n*", "", text)  # Bilder weglassen
    return re.sub(r"\[([^\]]+)\]\((?!https?://)[^)]+\)", r"\1", text)


def bauen():
    teile = ["<!-- Automatisch erzeugt mit werkzeug/zusammenbauen.py. Aenderungen bitte in den Einzeldateien. -->",
             "**Diese Datei enthält die ganze Anleitung samt Vorlagen.** Für KI-Chats: Halte dich an die Regeln im "
             "Abschnitt „Anweisungen für die KI“ und beginne mit „Fragen zum Start“.",
             ohne_links(lies("README.md"))]
    teile += [ohne_links(lies(f"schritte/{s}.md")) for s in SCHRITTE]
    teile.append("# Vorlagen")
    teile += [f"## vorlagen/{name}\n\n```{art}\n{lies('vorlagen/' + name)}\n```" for name, art in VORLAGEN]
    teile.append("Das Programm `vorlagen/code-login/app.py` (Schritt 8) steht wegen seiner Länge nicht hier. Es wird in Schritt 8.2 aus dem "
                 "geklonten Ordner kopiert und liegt unter https://github.com/clever-buddies/smartfriends-anleitung/blob/HEAD/vorlagen/code-login/app.py")
    teile.append("ENDE DER ANLEITUNG")
    return "\n\n".join(teile) + "\n"


if __name__ == "__main__":
    ziel = WURZEL / "ANLEITUNG-KOMPLETT.md"
    neu = bauen()
    if "--pruefen" in sys.argv:
        gleich = ziel.exists() and ziel.read_text(encoding="utf-8") == neu
        print("aktuell" if gleich else "veraltet, bitte neu bauen")
        sys.exit(0 if gleich else 1)
    ziel.write_text(neu, encoding="utf-8", newline="\n")
    print(f"{ziel.name}: {len(neu)} Zeichen")
