# Fehlerhilfe

| Was du siehst | Wahrscheinliche Ursache | Was hilft |
|---|---|---|
| Befehl meldet Erfolg, nichts bewegt sich | App und Bridge nutzen denselben Benutzer | Eigener Benutzer für die Bridge (Schritt 1.3), dann `docker compose restart bridge` |
| `ErrorCode: 50` im Protokoll | Benutzername oder Passwort falsch | Bridge anhalten, Groß- und Kleinschreibung prüfen, erst dann neu starten |
| `ErrorCode: 70` im Protokoll | Box lehnt `CSymbol` oder Versionen ab | Werte mit den Systeminformationen der App vergleichen |
| App zeigt „Verbindung zum RemoteHome scheint gestört“ | Der Dienst des Anbieters ist weg | Kein Fehler bei dir, die Steuerung im Heimnetz geht weiter |
| App findet die Box über VPN nicht | Die App sucht vermutlich nur im lokalen Netz | Bedienseite statt App verwenden |
| Tunnel ging, seit heute nicht mehr | IPv6-Adresse zu Hause hat gewechselt | Zeitplan aus Schritt 2, A3 prüfen |
| `Permission denied` beim Start des Tunnels | Der Dienst darf keine eigenen Skripte starten | Firewall-Regeln direkt in die `wg0.conf` schreiben, wie in der Vorlage |
| SSH zum Server hängt | VPN am eigenen Rechner aktiv | VPN ausschalten und neu versuchen |
| Seite zeigt weniger Geräte als die App | Dimmer, Farben und Sensoren werden nicht angezeigt | Die Zahl der ausgelassenen Geräte steht unten auf der Seite |
| Bedienseite fragt nicht nach dem Passwort | Schutz greift nicht | Sofort `docker compose down`, dann das `Caddyfile` prüfen |
| Code-Login: Es kommt keine Mail | Spam-Ordner, falsches Mail-Passwort oder gesperrter Port | Spam ansehen, `docker compose logs code-login`, Schritt 8.3 prüfen, sonst Notfallcode benutzen |
| Code-Login: Seite zeigt `502` | Dienst läuft nicht | `docker compose up -d code-login`, notfalls zurück wie in Schritt 8.5 |
| Code-Login: „Nicht erlaubt“ nach „Code schicken“ | `ADRESSE` in der `.env` ist nicht die Adresse im Browser | `ADRESSE` berichtigen, dann `docker compose up -d` |
| Alexa findet keine Geräte | `ERLAUBTER_NUTZER` fehlt, falsche Region oder falscher Schlüssel | CloudWatch-Protokoll lesen, Schritt 6.3 und 6.5 prüfen |
| Alexa: „Gerät reagiert nicht“ | ID fehlt in der `.env`, oder die Bridge ist nicht erreichbar | IDs in `.env` und `GERAETE` vergleichen, Bedienseite testen |
| Alexa bewegt den Rollladen nur ein Stück | Zahl im Gerätenamen | Namen ohne Zahlen vergeben |
| Vom Wetterwächter kommt keine Nachricht | Ablauf nicht eingeschaltet, dem Bot nie geschrieben oder falsche Chat-ID | In n8n unter „Executions“ nachsehen, dem Bot `/start` schicken, Schritt 7.3 prüfen |
| Einzelne Telegram-Nachrichten fehlen | Verbindung zu Telegram kurz unterbrochen | Im Telegram-Knoten von n8n mehrere Versuche einstellen („Retry On Fail“) |
| Markise ist trotz Warnung ausgefahren | Zeitplan in der Box | Hinweis zum Zeitplan in Schritt 7.4 |

## Nützliche Befehle
```bash
cd /opt/smartfriends
docker compose ps
docker compose logs --tail 50 bridge
docker compose restart bridge
sudo wg show wg0 latest-handshakes
```

**Bevor du Ausgaben in einen Chat oder ein Forum kopierst:** Passwörter, Schlüssel, deine Domain, IP-Adressen und die MyFRITZ!-Adresse schwärzen. Den Inhalt von `.env`, `appsettings.json`, `wg0.conf` und `code-login/geheim` gibst du nie weiter.

## Alles zurücknehmen
```bash
cd /opt/smartfriends && docker compose down
sudo systemctl disable --now wg-reresolve-dns@wg0.timer wg-quick@wg0
```
Danach in der FRITZ!Box die WireGuard-Verbindung löschen und in der App den Benutzer der Bridge entfernen. Bei Alexa den Skill deaktivieren und das Programm bei AWS löschen. Beim Wetterwächter den Ablauf in n8n ausschalten und löschen, dort auch die Telegram-Zugangsdaten und den Schlüssel für die KI entfernen und den Bot bei `@BotFather` mit `/deletebot` löschen. Beim Code-Login das App-Passwort oder den Token bei deinem Mailanbieter löschen. Die Box und die App sind davon nicht betroffen.
