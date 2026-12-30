# Schritt 3: Bridge starten

**Ziel:** Die Bridge meldet sich an der Box an und zeigt deine Geräte.

**Voraussetzung:** Schritt 2 ist bestanden, Docker mit Compose ist installiert (`docker compose version` zeigt eine Version).

Die Bridge hat **keine eigene Anmeldung**. Ihr Port 5001 darf deshalb nie offen im Netz stehen. In der Vorlage ist er nur für den Webserver im selben Paket erreichbar.

## 3.1 Ordner und Quellcode
```bash
sudo mkdir -p /opt/smartfriends && sudo chown "$USER" /opt/smartfriends
cd /opt/smartfriends
git clone https://github.com/GimpArm/smartfriends-bridge.git src
git -C src checkout a80a99f
docker build -t smartfriends-bridge:local -f src/source/SmartFriends.Host/Dockerfile src/source
```
`a80a99f` ist der getestete Stand. Lass die Zeile mit `checkout` weg, wenn du den neuesten willst. Der Bau dauert einige Minuten. Verlangt Docker Root-Rechte, setz `sudo` davor.

**Ergebnis, wenn alles passt:** `docker images smartfriends-bridge` listet ein Abbild mit dem Namen `local`.

## 3.2 Vorlagen kopieren
```bash
cd /opt/smartfriends
mkdir -p web caddy-extra
git clone https://github.com/clever-buddies/smartfriends-anleitung.git anleitung
cp anleitung/vorlagen/compose.yml anleitung/vorlagen/Caddyfile anleitung/vorlagen/appsettings.json .
cp anleitung/vorlagen/beispiel.env .env
cp anleitung/vorlagen/web/index.html web/
chmod 600 appsettings.json .env
```
Kopier `alexa.caddy` noch **nicht**, die Datei kommt erst in Schritt 6 dazu.

**Ergebnis, wenn alles passt:** `ls -A` zeigt `.env`, `Caddyfile`, `appsettings.json`, `caddy-extra`, `compose.yml` und `web`.

**Wenn nicht:** Klappt `git clone` nicht, leg die Dateien von Hand mit `nano` an und füge den Inhalt aus den [Vorlagen](../vorlagen/) ein. Lass sie dir nicht vom KI-Chat neu schreiben, dabei gehen leicht Zeilen verloren.

## 3.3 Zugangsdaten eintragen
```bash
nano /opt/smartfriends/appsettings.json
```
Trag `<BOX-IP>`, den Benutzer aus Schritt 1 und sein Passwort selbst ein. Groß- und Kleinschreibung zählt.

| Feld | Getesteter Wert | Woher |
|---|---|---|
| `CSymbol` | `D19033` | Vorgabe der Bridge |
| `CSymbolAddon` | `i` | Vorgabe der Bridge |
| `ShcVersion` | `3.7.4` | App-Version |
| `ShApiVersion` | `3.4` | angeforderte API-Version aus der App |

## 3.4 Nur die Bridge starten
```bash
cd /opt/smartfriends
docker compose up -d bridge
docker compose logs --tail 40 bridge
```

**Ergebnis, wenn alles passt:** eine Zeile mit `Logged in to`, dahinter der Name deiner Box, im Test `SmartFriendsBox`. `Login failed!` heißt: nicht angemeldet.

**Wenn nicht, sofort anhalten** mit `docker compose stop bridge`. Mehrere Fehlversuche hintereinander können die Anmeldung zeitweise sperren.
- `ErrorCode: 50`: Benutzername oder Passwort falsch.
- `ErrorCode: 70`: Die Box lehnt die Werte aus der Tabelle ab, also mit der App vergleichen.
- Keine Verbindung: zurück zu Schritt 2.

## 3.5 Geräteliste ansehen
```bash
docker compose run --rm --no-deps --entrypoint wget web -qO- http://bridge:5001/list
```

**Ergebnis, wenn alles passt:** eine Liste mit deinen Geräten. Notiere dir von jedem Gerät `id`, `name` und `kind`. Die `id` brauchst du für Schritt 5 und 6.
