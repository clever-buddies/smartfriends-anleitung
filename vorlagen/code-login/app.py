"""Code-Login fuer die Bedienseite (Schritt 8, wahlweise). Nur Python-Standardbibliothek.

Ablauf: Caddy fragt auf /anmelden das Passwort ab, erst danach kommt jemand hierher.
Dieser Dienst verschickt einen sechsstelligen Code und merkt sich angemeldete Geraete.
Alle anderen Seiten laesst Caddy ueber forward_auth (/pruefen) von hier freigeben.
Der Dienst sieht das Passwort nie und schreibt weder Codes noch Zugangsdaten ins Protokoll.
"""
import contextlib
import hashlib
import hmac
import html
import os
import secrets
import smtplib
import sqlite3
import ssl
import sys
import threading
import time
from datetime import datetime
from email.message import EmailMessage
from email.utils import formataddr, formatdate, make_msgid
from http.cookies import CookieError, SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from zoneinfo import ZoneInfo

DATEN = Path(os.environ.get("DATEN", "/daten"))
PASSWORT_DATEI = Path(os.environ.get("PASSWORT_DATEI", "/geheim/smtp-passwort"))
URSPRUNG = os.environ.get("URSPRUNG", "")
SMTP_HOST = os.environ.get("SMTP_HOST", "")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "587"))  # 465: sofort verschluesselt, sonst STARTTLS
SMTP_BENUTZER = os.environ.get("SMTP_BENUTZER", "")
ABSENDER = os.environ.get("ABSENDER", "")
EMPFAENGER = os.environ.get("EMPFAENGER", "")

CODE_GUELTIG = 10 * 60
MAX_VERSUCHE = 5
MAX_MAILS_KURZ, FENSTER_KURZ = 5, 15 * 60
MAX_MAILS_TAG, FENSTER_TAG = 20, 24 * 3600
MAX_NOTFALL = 10
VERTRAUT = 30 * 24 * 3600
KURZ = 12 * 3600

C_SITZUNG = "__Host-zuhause"
C_ANFRAGE = "__Host-zuhause-code"
SCHNITTSTELLE = ("/list", "/get", "/set")
ALPHABET = "ABCDEFGHJKMNPQRSTVWXYZ23456789"  # ohne I, L, O, U, 0, 1

SPERRE = threading.RLock()


def jetzt():
    return int(time.time())


def melde(text):
    print(datetime.now(ZoneInfo("Europe/Berlin")).strftime("%Y-%m-%d %H:%M:%S"), text, flush=True)


# ---------------------------------------------------------------- Speicher

def schluessel():
    datei = DATEN / "schluessel"
    with SPERRE:
        if not datei.exists():
            fd = os.open(datei, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            with os.fdopen(fd, "wb") as f:
                f.write(secrets.token_bytes(32))
        return datei.read_bytes()


def fingerabdruck(art, wert):
    return hmac.new(schluessel(), f"{art}:{wert}".encode(), hashlib.sha256).hexdigest()


@contextlib.contextmanager
def db():
    """Eine Transaktion. Die Sperre macht Pruefen und Verbrauchen unteilbar."""
    with SPERRE:
        c = sqlite3.connect(DATEN / "code-login.sqlite", timeout=10, isolation_level=None)
        c.row_factory = sqlite3.Row
        try:
            c.execute("BEGIN IMMEDIATE")
            yield c
            c.execute("COMMIT")
        except BaseException:
            if c.in_transaction:
                c.execute("ROLLBACK")
            raise
        finally:
            c.close()


def einrichten():
    schluessel()
    with db() as c:
        c.execute("CREATE TABLE IF NOT EXISTS anfragen(id TEXT PRIMARY KEY, code TEXT, ablauf INT, versuche INT)")
        c.execute("CREATE TABLE IF NOT EXISTS sitzungen(id TEXT PRIMARY KEY, geraet TEXT, beginn INT, ablauf INT)")
        c.execute("CREATE TABLE IF NOT EXISTS notfall(id TEXT PRIMARY KEY)")
        c.execute("CREATE TABLE IF NOT EXISTS ereignisse(art TEXT, zeit INT)")


def aufraeumen(c):
    t = jetzt()
    c.execute("DELETE FROM anfragen WHERE ablauf<=?", (t,))
    c.execute("DELETE FROM sitzungen WHERE ablauf<=?", (t,))
    c.execute("DELETE FROM ereignisse WHERE zeit<=?", (t - FENSTER_TAG,))


def anzahl(c, art, fenster):
    return c.execute("SELECT COUNT(*) FROM ereignisse WHERE art=? AND zeit>?", (art, jetzt() - fenster)).fetchone()[0]


# ---------------------------------------------------------------- Anmeldung

def sitzung_gueltig(token):
    if not token:
        return False
    with db() as c:
        z = c.execute("SELECT 1 FROM sitzungen WHERE id=? AND ablauf>?", (fingerabdruck("sitzung", token), jetzt())).fetchone()
    return z is not None


def sitzung_anlegen(c, geraet, vertraut):
    token = secrets.token_urlsafe(32)
    dauer = VERTRAUT if vertraut else KURZ
    c.execute("INSERT INTO sitzungen VALUES(?,?,?,?)", (fingerabdruck("sitzung", token), geraet, jetzt(), jetzt() + dauer))
    return token


def anfrage_offen(anfrage):
    if not anfrage:
        return False
    with db() as c:
        z = c.execute("SELECT 1 FROM anfragen WHERE id=? AND ablauf>? AND versuche<?",
                      (fingerabdruck("anfrage", anfrage), jetzt(), MAX_VERSUCHE)).fetchone()
    return z is not None


def code_anfordern(alte_anfrage, geraet):
    """Liefert (Anfrage-Kennung, None) oder (None, Fehlertext)."""
    with db() as c:
        aufraeumen(c)
        if anzahl(c, "mail", FENSTER_KURZ) >= MAX_MAILS_KURZ or anzahl(c, "mail", FENSTER_TAG) >= MAX_MAILS_TAG:
            melde("Code abgelehnt: zu viele Mails")
            return None, "Zu viele Codes angefordert. Warte 15 Minuten oder nimm einen Notfallcode."
        c.execute("INSERT INTO ereignisse VALUES('mail',?)", (jetzt(),))
        if alte_anfrage:
            c.execute("DELETE FROM anfragen WHERE id=?", (fingerabdruck("anfrage", alte_anfrage),))
        code = f"{secrets.randbelow(10**6):06d}"
        anfrage = secrets.token_urlsafe(32)
        kennung = fingerabdruck("anfrage", anfrage)
        c.execute("INSERT INTO anfragen VALUES(?,?,?,0)", (kennung, fingerabdruck("code", kennung + code), jetzt() + CODE_GUELTIG))
    try:
        mail_senden(*code_mail(code, geraet))
    except Exception as e:  # jede Stoerung beim Versand endet hier, der Notfallcode bleibt als Weg
        with db() as c:
            c.execute("DELETE FROM anfragen WHERE id=?", (kennung,))
        melde(f"Code-Mail fehlgeschlagen: {type(e).__name__}")
        return None, "Die Mail ging nicht raus. Versuch es noch einmal oder nimm einen Notfallcode."
    melde(f"Code verschickt ({geraet})")
    return anfrage, None


def code_pruefen(anfrage, code, geraet, vertraut):
    """Liefert (Sitzungstoken, None) oder (None, Fehlertext)."""
    abgelaufen = "Der Code gilt nicht mehr. Fordere einen neuen an."
    if not anfrage:
        return None, abgelaufen
    kennung = fingerabdruck("anfrage", anfrage)
    with db() as c:
        z = c.execute("SELECT * FROM anfragen WHERE id=? AND ablauf>? AND versuche<?", (kennung, jetzt(), MAX_VERSUCHE)).fetchone()
        if z is None:
            return None, abgelaufen
        if not hmac.compare_digest(z["code"], fingerabdruck("code", kennung + code)):
            c.execute("UPDATE anfragen SET versuche=versuche+1 WHERE id=?", (kennung,))
            rest = MAX_VERSUCHE - z["versuche"] - 1
            melde(f"Falscher Code ({geraet})")
            if rest <= 0:
                return None, "Zu viele falsche Versuche. Fordere einen neuen Code an."
            return None, f"Der Code stimmt nicht. Noch {rest} {'Versuch' if rest == 1 else 'Versuche'}."
        c.execute("DELETE FROM anfragen WHERE id=?", (kennung,))
        token = sitzung_anlegen(c, geraet, vertraut)
    melde(f"Angemeldet per Code ({geraet})")
    return token, None


def notfall_normal(text):
    return "".join(z for z in text.upper() if z in ALPHABET)


def notfall_pruefen(text, geraet):
    with db() as c:
        aufraeumen(c)
        if anzahl(c, "notfall", FENSTER_KURZ) >= MAX_NOTFALL:
            return None, "Zu viele Versuche. Warte 15 Minuten."
        kennung = fingerabdruck("notfall", notfall_normal(text))
        if c.execute("DELETE FROM notfall WHERE id=?", (kennung,)).rowcount != 1:
            c.execute("INSERT INTO ereignisse VALUES('notfall',?)", (jetzt(),))
            melde(f"Falscher Notfallcode ({geraet})")
            return None, "Dieser Notfallcode gilt nicht oder wurde schon benutzt."
        rest = c.execute("SELECT COUNT(*) FROM notfall").fetchone()[0]
        token = sitzung_anlegen(c, geraet, False)
    melde(f"Angemeldet per Notfallcode ({geraet}), noch {rest} uebrig")
    return token, None


def notfallcodes_erzeugen(n=8):
    codes = ["-".join("".join(secrets.choice(ALPHABET) for _ in range(4)) for _ in range(4)) for _ in range(n)]
    with db() as c:
        c.execute("DELETE FROM notfall")
        c.executemany("INSERT INTO notfall VALUES(?)", [(fingerabdruck("notfall", notfall_normal(x)),) for x in codes])
    return codes


def abmelden(token=None):
    """Ein Geraet oder (ohne Token) alle. Offene Codes verfallen bei "alle" ebenfalls."""
    with db() as c:
        if token is None:
            c.execute("DELETE FROM anfragen")
            return c.execute("DELETE FROM sitzungen").rowcount
        return c.execute("DELETE FROM sitzungen WHERE id=?", (fingerabdruck("sitzung", token),)).rowcount


# ---------------------------------------------------------------- Mail

def code_mail(code, geraet):
    zeit = datetime.now(ZoneInfo("Europe/Berlin")).strftime("%d.%m.%Y um %H:%M Uhr")
    text = (f"Dein Code für Zuhause: {code}\n\n"
            f"Er gilt 10 Minuten und nur einmal.\nAngefordert am {zeit}, Gerät: {geraet}.\n\n"
            "Warst du das nicht? Dann kennt jemand dein Passwort. Ändere es bitte.\n")
    seite = (f'<div style="font-family:-apple-system,Segoe UI,Roboto,sans-serif;max-width:420px;margin:0 auto;padding:24px;color:#14161a">'
             f'<p style="font-size:20px;font-weight:600;margin:0 0 16px">Zuhause</p><p style="margin:0 0 8px">Dein Code:</p>'
             f'<p style="font-size:38px;font-weight:700;letter-spacing:8px;margin:0 0 16px">{code}</p>'
             f'<p style="color:#5b6470;font-size:14px;margin:0 0 16px">Er gilt 10 Minuten und nur einmal.<br>Angefordert am {zeit}, Gerät: {html.escape(geraet)}.</p>'
             f'<p style="font-size:14px;margin:0">Warst du das nicht? Dann kennt jemand dein Passwort. Ändere es bitte.</p></div>')
    return f"{code} ist dein Code für Zuhause", text, seite


def mail_senden(betreff, text, seite=None):
    passwort = PASSWORT_DATEI.read_text(encoding="utf-8").strip()
    m = EmailMessage()
    m["From"] = formataddr(("Zuhause", ABSENDER))
    m["To"] = EMPFAENGER
    m["Subject"] = betreff
    m["Date"] = formatdate(localtime=False)
    m["Message-ID"] = make_msgid(domain=ABSENDER.split("@")[-1])
    m["Auto-Submitted"] = "auto-generated"
    m.set_content(text)
    if seite:
        m.add_alternative(seite, subtype="html")
    tls = ssl.create_default_context()
    direkt = SMTP_PORT == 465
    with (smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, timeout=15, context=tls) if direkt else smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=15)) as s:
        if not direkt:
            s.starttls(context=tls)
        s.login(SMTP_BENUTZER or ABSENDER, passwort)
        s.send_message(m)


# ---------------------------------------------------------------- Seiten

STIL = """
:root{--bg:#14161a;--card:#1d2026;--card2:#252932;--line:#2e333d;--text:#eef0f3;--muted:#9aa2ae;--accent:#f2b45a;--err:#ff7a7a}
*{box-sizing:border-box}html,body{margin:0;background:var(--bg);color:var(--text);font:16px/1.4 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
body{padding:calc(env(safe-area-inset-top) + 48px) 16px 28px}.k{max-width:400px;margin:0 auto}
h1{font-size:30px;margin:0 0 4px;letter-spacing:-.02em}p{margin:0 0 16px}.m{color:var(--muted);font-size:14px}
.c{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px;margin-top:20px}
input[type=text]{width:100%;font:inherit;color:var(--text);background:var(--card2);border:1px solid var(--line);border-radius:14px;padding:14px;margin:6px 0 14px}
input.code{font-size:32px;letter-spacing:.28em;text-align:center;font-variant-numeric:tabular-nums}
button{width:100%;font:inherit;font-weight:600;border:1px solid var(--accent);background:var(--accent);color:#1a1307;border-radius:14px;padding:14px;cursor:pointer}
button.z{background:var(--card2);border-color:var(--line);color:var(--text);margin-top:10px}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
label.h{display:flex;gap:10px;align-items:center;margin:0 0 16px}label.h input{width:20px;height:20px;accent-color:var(--accent)}
.f{border:1px solid var(--err);color:#ffd0d0;border-radius:12px;padding:10px 14px;margin:16px 0}
details{margin-top:20px}summary{color:var(--muted);font-size:14px;cursor:pointer}a{color:var(--accent)}
"""

NOTFALL = """<details{offen}><summary>Keine Mail bekommen? Notfallcode benutzen</summary>
<form class="c" method="post" action="/anmelden/notfall"><label for="n">Notfallcode</label>
<input id="n" name="code" type="text" autocomplete="off" autocapitalize="characters" spellcheck="false" maxlength="40" required>
<button class="z">Mit Notfallcode anmelden</button></form></details>"""


def rahmen(inhalt, fehler=None):
    f = f'<div class="f" role="alert">{html.escape(fehler)}</div>' if fehler else ""
    return (f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            f'<meta name="robots" content="noindex"><meta name="theme-color" content="#14161a"><title>Zuhause: Anmelden</title><style>{STIL}</style></head>'
            f'<body><main class="k"><h1>Zuhause</h1>{f}{inhalt}</main></body></html>')


def seite_start(fehler=None, notfall_offen=False):
    return rahmen('<p class="m">Dein Passwort stimmt. Jetzt fehlt noch der Code.</p>'
                  '<form class="c" method="post" action="/anmelden/code"><p>Der Code kommt per Mail und gilt 10 Minuten.</p>'
                  '<button>Code schicken</button></form>' + NOTFALL.format(offen=" open" if notfall_offen else ""), fehler)


def seite_code(fehler=None, notfall_offen=False):
    return rahmen('<p class="m">Der Code ist unterwegs. Schau in deine Mails.</p>'
                  '<form class="c" method="post" action="/anmelden/pruefen"><label for="c">Sechsstelliger Code</label>'
                  '<input id="c" class="code" name="code" type="text" inputmode="numeric" autocomplete="one-time-code" maxlength="12" required autofocus>'
                  '<label class="h"><input type="checkbox" name="vertraut" value="1" checked> 30 Tage angemeldet bleiben</label>'
                  '<button>Anmelden</button></form>'
                  '<form method="post" action="/anmelden/code"><button class="z">Neuen Code schicken</button></form>'
                  + NOTFALL.format(offen=" open" if notfall_offen else ""), fehler)


def seite_angemeldet():
    return rahmen('<p class="m">Dieses Gerät ist angemeldet.</p><div class="c"><p><a href="/">Weiter zu Zuhause</a></p>'
                  '<form method="post" action="/anmelden/abmelden"><button class="z">Dieses Gerät abmelden</button></form>'
                  '<form method="post" action="/anmelden/alle-abmelden"><button class="z">Alle Geräte abmelden</button></form></div>')


def geraet_aus(ua):
    for teil, name in (("iPhone", "iPhone"), ("iPad", "iPad"), ("Android", "Android"), ("Windows", "Windows-PC"), ("Macintosh", "Mac"), ("Linux", "Linux")):
        if teil in (ua or ""):
            return name
    return "unbekannt"


# ---------------------------------------------------------------- Webserver

class Griff(BaseHTTPRequestHandler):
    server_version, sys_version = "Zuhause", ""
    protocol_version = "HTTP/1.1"
    timeout = 20

    def log_message(self, *_):
        pass

    def cookie(self, name):
        try:
            k = SimpleCookie(self.headers.get("Cookie", ""))
        except CookieError:
            return ""
        return k[name].value if name in k else ""

    def antwort(self, status, inhalt="", kopf=(), art="text/html; charset=utf-8"):
        daten = inhalt.encode()
        self.send_response(status)
        self.send_header("Content-Type", art)
        self.send_header("Content-Length", str(len(daten)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'")
        for k, v in kopf:
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(daten)

    def weiter(self, ziel, cookies=()):
        self.antwort(303, kopf=[("Location", ziel)] + [("Set-Cookie", c) for c in cookies])

    @staticmethod
    def setze(name, wert, dauer=None):
        alter = f"; Max-Age={dauer}" if dauer is not None else ""
        return f"{name}={wert}; Path=/; Secure; HttpOnly; SameSite=Strict{alter}"

    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        pfad = urlsplit(self.path).path
        if pfad == "/gesund":
            return self.antwort(200, "ok", art="text/plain")
        if pfad == "/pruefen":
            return self.pruefen()
        if pfad in ("/anmelden", "/anmelden/"):
            if sitzung_gueltig(self.cookie(C_SITZUNG)):
                return self.antwort(200, seite_angemeldet())
            return self.antwort(200, seite_code() if anfrage_offen(self.cookie(C_ANFRAGE)) else seite_start())
        if pfad.startswith("/anmelden/"):
            return self.weiter("/anmelden")
        self.antwort(404, "Nicht gefunden", art="text/plain; charset=utf-8")

    def pruefen(self):
        """Antwort fuer Caddy forward_auth: 200 laesst durch, alles andere geht so an den Browser."""
        if sitzung_gueltig(self.cookie(C_SITZUNG)):
            return self.antwort(200)
        ziel = urlsplit(self.headers.get("X-Forwarded-Uri", "/")).path.lower()
        schnittstelle = any(ziel == p or ziel.startswith(p + "/") for p in SCHNITTSTELLE)
        if self.headers.get("X-Forwarded-Method", "GET") in ("GET", "HEAD") and not schnittstelle:
            return self.antwort(302, kopf=[("Location", "/anmelden")])
        self.antwort(401, "Nicht angemeldet", art="text/plain; charset=utf-8")

    def eigene_seite(self):
        u = self.headers.get("Origin")
        if u is not None:
            return u == URSPRUNG
        return self.headers.get("Sec-Fetch-Site") == "same-origin"

    def do_POST(self):
        try:
            laenge = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            laenge = -1
        if not 0 <= laenge <= 2048:
            self.close_connection = True
            return self.antwort(413, "Zu gross", art="text/plain")
        felder = parse_qs(self.rfile.read(laenge).decode("utf-8", "replace"))
        if not self.eigene_seite():
            return self.antwort(403, "Nicht erlaubt", art="text/plain")
        pfad = urlsplit(self.path).path
        geraet = geraet_aus(self.headers.get("User-Agent"))
        anfrage = self.cookie(C_ANFRAGE)
        eingabe = felder.get("code", [""])[0]

        if pfad == "/anmelden/code":
            neu, fehler = code_anfordern(anfrage, geraet)
            if fehler:
                offen = anfrage_offen(anfrage)
                return self.antwort(429 if "Zu viele" in fehler else 502, (seite_code if offen else seite_start)(fehler, True))
            return self.weiter("/anmelden", [self.setze(C_ANFRAGE, neu, CODE_GUELTIG)])

        if pfad in ("/anmelden/pruefen", "/anmelden/notfall"):
            if pfad.endswith("notfall"):
                vertraut = False
                token, fehler = notfall_pruefen(eingabe, geraet)
            else:
                vertraut = felder.get("vertraut") == ["1"]
                token, fehler = code_pruefen(anfrage, "".join(z for z in eingabe if z in "0123456789"), geraet, vertraut)
            if fehler:
                offen = anfrage_offen(anfrage)
                return self.antwort(403, (seite_code if offen else seite_start)(fehler, pfad.endswith("notfall")))
            return self.weiter("/", [self.setze(C_SITZUNG, token, VERTRAUT if vertraut else None), self.setze(C_ANFRAGE, "", 0)])

        if pfad in ("/anmelden/abmelden", "/anmelden/alle-abmelden"):
            token = self.cookie(C_SITZUNG)
            if not sitzung_gueltig(token):
                return self.weiter("/anmelden")
            n = abmelden(None if pfad.endswith("alle-abmelden") else token)
            melde(f"Abgemeldet: {n} Geraet(e)")
            return self.weiter("/anmelden", [self.setze(C_SITZUNG, "", 0)])

        self.antwort(404, "Nicht gefunden", art="text/plain; charset=utf-8")


def server(adresse=("0.0.0.0", 8080)):
    s = ThreadingHTTPServer(adresse, Griff)
    s.daemon_threads = True
    return s


def main(argv):
    einrichten()
    befehl = argv[1] if len(argv) > 1 else "start"
    if befehl == "start":
        fehlt = [n for n, w in (("URSPRUNG", URSPRUNG), ("SMTP_HOST", SMTP_HOST), ("ABSENDER", ABSENDER), ("EMPFAENGER", EMPFAENGER)) if not w]
        if fehlt:
            sys.exit("Es fehlen Einstellungen: " + ", ".join(fehlt))
        melde("Code-Login gestartet")
        server().serve_forever()
    elif befehl == "testmail":
        try:
            mail_senden("Testmail von Zuhause", "Der Versand vom Server klappt. Diese Mail enthält keinen Code.\n")
        except FileNotFoundError:
            sys.exit("Das Passwort fuer den Mailversand ist noch nicht eingetragen.")
        except smtplib.SMTPAuthenticationError:
            sys.exit("Der Mailanbieter lehnt Benutzer oder Passwort ab. Bitte pruefen und neu eintragen.")
        except Exception as e:
            sys.exit(f"Versand fehlgeschlagen: {type(e).__name__}")
        print("Testmail ist raus.")
    elif befehl == "notfallcodes":
        print("Neue Notfallcodes, jeder gilt einmal. Alte sind ab jetzt ungueltig:\n")
        print("\n".join("  " + c for c in notfallcodes_erzeugen()))
    elif befehl == "alle-abmelden":
        print(f"{abmelden()} Geraet(e) abgemeldet.")
    else:
        sys.exit("Unbekannter Befehl")


if __name__ == "__main__":
    main(sys.argv)
