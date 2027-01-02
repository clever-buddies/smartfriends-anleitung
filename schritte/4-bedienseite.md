# Schritt 4: Bedienseite mit Passwort

**Ziel:** Eine Seite für Handy und PC, die nur mit Passwort aufgeht.

**Voraussetzung:** Schritt 3 ist bestanden.

## 4.1 Adresse festlegen
**Weg A:** Leg bei deinem Domain-Anbieter einen A-Eintrag an, zum Beispiel `zuhause.<DEINE-DOMAIN>`, der auf die IPv4-Adresse des Servers zeigt. Öffne in der Firewall des Servers **zusätzlich** die Ports 80 und 443. **Den Port für SSH (meist 22) musst du offen lassen, sonst sperrst du dich selbst aus.** Schaltest du die Firewall erst jetzt ein, erlaube SSH vorher. In die `.env` kommt:
```text
ADRESSE=zuhause.<DEINE-DOMAIN>
```
**Weg B:** Hier läuft die Seite nur im Heimnetz und ohne HTTPS:
```text
ADRESSE=:80
```
Öffne bei Weg B keinen Port im Router. Das Passwort ginge sonst unverschlüsselt durchs Internet.

**Auf dem Server läuft schon ein Webserver?** Dann sind die Ports 80 und 443 belegt. Lass den Dienst `caddy` aus der `compose.yml` weg und übernimm die Regeln aus dem `Caddyfile` in deinen vorhandenen Webserver. Bei Docker muss er im selben Netz liegen wie `bridge` und `web`.

## 4.2 Passwort setzen
```bash
docker run --rm -it caddy:2 caddy hash-password
```
Denk dir ein langes Passwort aus und gib es hier ein. Heraus kommt ein Hash, der mit `$2a$` beginnt. Trag ihn in die `.env` ein, **mit den einfachen Anführungszeichen**:
```text
SEITE_HASH='<HASH>'
```
Den Benutzernamen bestimmst du mit `SEITE_BENUTZER`.

## 4.3 Starten
```bash
cd /opt/smartfriends
docker compose run --rm --no-deps caddy caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile
docker compose up -d
```

**Ergebnis, wenn alles passt:** `Valid configuration`. Dann im Browser die Adresse öffnen: Zuerst kommt die Passwortabfrage, danach deine Geräte.

## 4.4 Schutz prüfen
Weg A:
```bash
curl -s -o /dev/null -w "%{http_code}\n" https://zuhause.<DEINE-DOMAIN>/list
```
Weg B:
```bash
curl -s -o /dev/null -w "%{http_code}\n" http://<IP-DES-DAUERGERÄTS>/list
```

**Ergebnis, wenn alles passt:** `401`, also ohne Passwort kein Zugang. **Kommt `200`, sofort `docker compose down` ausführen** und das `Caddyfile` prüfen.

**Wenn nicht:**
- Zertifikatsfehler bei Weg A: Der DNS-Eintrag ist noch nicht verteilt, oder Port 80 ist zu. Siehe `docker compose logs caddy`.
- „Keine Verbindung“ auf der Seite: `docker compose logs bridge` ansehen.

## 4.5 Anpassen
- **„Alle hoch“ und „Alle runter“** brauchen zwei Tipps. Geräte, deren Name ein Wort aus `NICHT_IN_ALLE` enthält, sind ausgenommen, voreingestellt ist `markise`. Heißt deine Markise anders, ergänze das Wort oben im Skript von `web/index.html`.
- **Mehr Schutz:** Bei Weg A kannst du die Seite später zusätzlich mit einem Code per Mail absichern, siehe [Schritt 8](8-code-login.md).
- Auf dem iPhone kannst du die Seite über „Teilen“, „Zum Home-Bildschirm“ wie eine App ablegen.
