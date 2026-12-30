"""Alexa Smart Home -> SmartFriends Bridge. Privater Skill, laeuft auf AWS Lambda (Python, nur Standardbibliothek).

Umgebungsvariablen in Lambda:
  BASIS_URL        Adresse des Alexa-Zugangs auf dem Server, ohne Schraegstrich am Ende
  ALEXA_SCHLUESSEL Schluessel fuer diesen Zugang (nicht das Passwort der Bedienseite)
  ERLAUBTER_NUTZER Amazon-Nutzerkennung (amzn1.account....). Leer oder "offen" = alles wird abgelehnt.
"""
import base64
import json
import os
import time
import urllib.error
import urllib.request
import uuid

# HIER ANPASSEN: Geraete-ID aus der Liste der Bridge, Name fuer Alexa, Art (rollladen, licht oder steckdose).
# Dieselben IDs muessen auf dem Server in der .env stehen. Markisen absichtlich weglassen.
GERAETE = {
    "1001": ("Rollladen Küche", "rollladen"),
    "1002": ("Rollladen Links", "rollladen"),
    "2001": ("Außenlicht", "licht"),
    "3001": ("Stehlampe", "steckdose"),
}
KATEGORIE = {"rollladen": "EXTERIOR_BLIND", "licht": "LIGHT", "steckdose": "SMARTPLUG"}
INSTANZ = "Rollladen.Position"
# Wahlweise: Abgleich, falls "50 Prozent" am Fenster nicht nach halb zu aussieht.
# Je Rollladen Paare (Position der Box, sichtbar geschlossen in Prozent), beide aufsteigend, von (0, 0) bis (100, 100).
# Beispiel: MESSPUNKTE = {"1001": [(0, 0), (50, 80), (100, 100)]}
MESSPUNKTE = {}
LINEAR = [(0, 0), (100, 100)]
_geprueft = {}  # Token -> gueltig bis


class Fehler(Exception):
    def __init__(self, typ, text):
        super().__init__(text)
        self.typ = typ


def _holen(url, kopf, timeout):
    with urllib.request.urlopen(urllib.request.Request(url, headers=kopf), timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def bruecke(pfad):
    zugang = base64.b64encode(("alexa:" + os.environ["ALEXA_SCHLUESSEL"]).encode()).decode()
    try:
        return _holen(os.environ["BASIS_URL"].rstrip("/") + pfad,
                      {"Authorization": "Basic " + zugang, "User-Agent": "alexa-bridge"}, 4)
    except (urllib.error.URLError, OSError, ValueError) as e:
        print("Bridge nicht erreichbar:", type(e).__name__, getattr(e, "code", ""))
        raise Fehler("ENDPOINT_UNREACHABLE", "Bridge nicht erreichbar")


def nutzer_pruefen(token):
    if token and _geprueft.get(token, 0) > time.time():
        return
    try:
        nutzer = _holen("https://api.amazon.com/user/profile", {"Authorization": "bearer " + (token or "")}, 3)["user_id"]
    except (urllib.error.URLError, OSError, ValueError, KeyError):
        raise Fehler("INVALID_AUTHORIZATION_CREDENTIAL", "Amazon-Anmeldung nicht bestaetigt")
    erlaubt = os.environ.get("ERLAUBTER_NUTZER", "").strip()
    if erlaubt in ("", "offen"):
        print("ERLAUBTER_NUTZER fehlt noch. Angefragt hat:", nutzer)
    if nutzer != erlaubt:
        raise Fehler("INVALID_AUTHORIZATION_CREDENTIAL", "Konto nicht freigegeben")
    _geprueft.clear()
    _geprueft[token] = time.time() + 600


def _zwischen(punkte, x):
    for (x0, y0), (x1, y1) in zip(punkte, punkte[1:]):
        if x <= x1:
            return y0 + (x - x0) * (y1 - y0) / (x1 - x0)
    return punkte[-1][1]


def box_aus_zu(gid, zu):
    """Sichtbar geschlossen in Prozent (Alexa) -> Position der Box. Beide zaehlen 0 = offen, 100 = zu."""
    if zu in (0, 100):
        return zu
    return max(1, min(99, round(_zwischen([(sicht, box) for box, sicht in MESSPUNKTE.get(gid, LINEAR)], zu))))


def zu_aus_box(gid, box):
    return round(_zwischen(MESSPUNKTE.get(gid, LINEAR), box))


def zustand(gid):
    """Rolllaeden: sichtbar geschlossen in Prozent. Schalter: ON oder OFF."""
    geraet = next((g for g in bruecke("/list") if str(g.get("id")) == gid), None)
    if not geraet:
        raise Fehler("NO_SUCH_ENDPOINT", "Geraet fehlt in der Bridge")
    try:
        if GERAETE[gid][1] == "rollladen":
            return zu_aus_box(gid, max(0, min(100, int(geraet["devices"]["position"]["currentValue"]))))
        # Manche Geraete (z. B. Zigbee) melden den Zustand nur ganz oben in "state".
        wert = geraet["devices"]["switchActuator"].get("currentValue", geraet.get("state"))
        if str(wert).lower() not in ("on", "off"):
            raise ValueError
        return str(wert).upper()
    except (KeyError, TypeError, ValueError):
        raise Fehler("INTERNAL_ERROR", "Zustand nicht lesbar")


def schalten(gid, befehl):
    if bruecke(f"/set/{gid}/{befehl}") is not True:
        raise Fehler("ENDPOINT_UNREACHABLE", "Bridge hat den Befehl nicht angenommen")


def fahren(gid, zu):
    # Ganz auf/zu ueber die erprobten Befehle, Zwischenwerte ueber die Position.
    schalten(gid, "rollingShutter/up" if zu == 0 else
             "rollingShutter/down" if zu == 100 else f"position/{box_aus_zu(gid, zu)}")


def _faehigkeit(interface, name, **mehr):
    return {"type": "AlexaInterface", "interface": interface, "version": "3",
            "properties": {"supported": [{"name": name}], "proactivelyReported": False, "retrievable": True}, **mehr}


def _setze(wert):
    return {"name": "SetRangeValue", "payload": {"rangeValue": wert}}


def beschreibung(gid):
    name, art = GERAETE[gid]
    if art == "rollladen":
        kann = _faehigkeit(
            "Alexa.RangeController", "rangeValue", instance=INSTANZ,
            capabilityResources={"friendlyNames": [{"@type": "text", "value": {"text": "Position", "locale": "de-DE"}}]},
            configuration={"supportedRange": {"minimumValue": 0, "maximumValue": 100, "precision": 1},
                           "unitOfMeasure": "Alexa.Unit.Percent"},
            semantics={
                "actionMappings": [
                    {"@type": "ActionsToDirective", "actions": ["Alexa.Actions.Open", "Alexa.Actions.Raise"], "directive": _setze(0)},
                    {"@type": "ActionsToDirective", "actions": ["Alexa.Actions.Close", "Alexa.Actions.Lower"], "directive": _setze(100)}],
                "stateMappings": [
                    {"@type": "StatesToValue", "states": ["Alexa.States.Closed"], "value": 100},
                    {"@type": "StatesToRange", "states": ["Alexa.States.Open"], "range": {"minimumValue": 0, "maximumValue": 99}}]})
    else:
        kann = _faehigkeit("Alexa.PowerController", "powerState")
    gesund = _faehigkeit("Alexa.EndpointHealth", "connectivity")
    gesund["version"] = "3.1"
    return {"endpointId": gid, "friendlyName": name, "manufacturerName": "Privat",
            "description": f"{name} über die eigene Bridge", "displayCategories": [KATEGORIE[art]],
            "capabilities": [{"type": "AlexaInterface", "interface": "Alexa", "version": "3"}, kann, gesund]}


def _kopf(namensraum, name, anfrage):
    kopf = {"namespace": namensraum, "name": name, "messageId": str(uuid.uuid4()), "payloadVersion": "3"}
    if "correlationToken" in anfrage:
        kopf["correlationToken"] = anfrage["correlationToken"]
    return kopf


def _antwort(anfrage, gid, wert, name="Response"):
    basis = {"timeOfSample": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "uncertaintyInMilliseconds": 1000}
    if GERAETE[gid][1] == "rollladen":
        wertteil = {"namespace": "Alexa.RangeController", "instance": INSTANZ, "name": "rangeValue", "value": wert}
    else:
        wertteil = {"namespace": "Alexa.PowerController", "name": "powerState", "value": wert}
    gesund = {"namespace": "Alexa.EndpointHealth", "name": "connectivity", "value": {"value": "OK"}}
    return {"event": {"header": _kopf("Alexa", name, anfrage), "endpoint": {"endpointId": gid}, "payload": {}},
            "context": {"properties": [{**wertteil, **basis}, {**gesund, **basis}]}}


def _ausfuehren(directive):
    kopf, inhalt = directive["header"], directive.get("payload", {})
    was = (kopf["namespace"], kopf["name"])
    if was == ("Alexa.Discovery", "Discover"):
        nutzer_pruefen(inhalt.get("scope", {}).get("token"))
        return {"event": {"header": _kopf("Alexa.Discovery", "Discover.Response", kopf),
                          "payload": {"endpoints": [beschreibung(g) for g in GERAETE]}}}

    ziel = directive.get("endpoint", {})
    gid = ziel.get("endpointId")
    nutzer_pruefen(ziel.get("scope", {}).get("token"))
    if gid not in GERAETE:
        raise Fehler("NO_SUCH_ENDPOINT", "Geraet nicht freigegeben")
    rollladen = GERAETE[gid][1] == "rollladen"

    if was == ("Alexa", "ReportState"):
        return _antwort(kopf, gid, zustand(gid), "StateReport")
    if was[0] == "Alexa.PowerController" and was[1] in ("TurnOn", "TurnOff") and not rollladen:
        an = was[1] == "TurnOn"
        schalten(gid, "on" if an else "off")
        return _antwort(kopf, gid, "ON" if an else "OFF")
    if was[0] == "Alexa.RangeController" and rollladen and kopf.get("instance") == INSTANZ:
        if was[1] == "SetRangeValue":
            soll = int(inhalt["rangeValue"])
            if not 0 <= soll <= 100:
                raise Fehler("VALUE_OUT_OF_RANGE", "Nur 0 bis 100")
        elif was[1] == "AdjustRangeValue":
            soll = max(0, min(100, zustand(gid) + int(inhalt["rangeValueDelta"])))
        else:
            raise Fehler("INVALID_DIRECTIVE", "Unbekannter Befehl")
        fahren(gid, soll)
        return _antwort(kopf, gid, soll)
    raise Fehler("INVALID_DIRECTIVE", "Unbekannter Befehl")


def lambda_handler(event, context):
    directive = event.get("directive", {})
    kopf = directive.get("header", {})
    try:
        return _ausfuehren(directive)
    except Fehler as f:
        typ, text = f.typ, str(f)
    except (KeyError, TypeError, ValueError) as e:
        typ, text = "INVALID_DIRECTIVE", type(e).__name__
    print("Abgelehnt:", kopf.get("namespace"), kopf.get("name"), typ, text)
    suche = kopf.get("namespace") == "Alexa.Discovery"
    antwort = {"event": {"header": _kopf("Alexa.Discovery" if suche else "Alexa", "ErrorResponse", kopf),
                         "payload": {"type": typ, "message": text}}}
    if not suche:
        antwort["event"]["endpoint"] = {"endpointId": directive.get("endpoint", {}).get("endpointId", "")}
    return antwort
