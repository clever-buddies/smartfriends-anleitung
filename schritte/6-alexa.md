# Schritt 6: Alexa (wahlweise)

**Ziel:** „Alexa, schließe Rollladen Küche“ funktioniert ohne Skill-Namen.

**Voraussetzung:** Weg A ist fertig und getestet. Der Skill bleibt privat und wird nicht veröffentlicht.

So läuft es: Echo, dann Amazon, dann ein kleines Programm bei AWS, dann dein Server, dann die Bridge.

**Wichtig:** Echo, Alexa-App und Entwicklerkonto müssen dasselbe Amazon-Konto nutzen. Für AWS brauchst du ein eigenes Konto mit Zahlungsart. Der Aufruf solcher Programme ist bis 1 Million im Monat kostenlos (Stand Dezember 2026). Richte trotzdem eine Budgetwarnung ein, sie stoppt aber nichts, sie warnt nur. Schalte für die Anmeldung bei AWS außerdem die Zwei-Faktor-Anmeldung ein: Wer in dein Konto kommt, kann dort Kosten verursachen.

## 6.1 Eigenen Zugang auf dem Server anlegen
Alexa bekommt einen eigenen Schlüssel, nicht das Passwort der Bedienseite.

1. Schlüssel erzeugen und sicher aufbewahren, zum Beispiel im Passwortmanager:
   ```bash
   openssl rand -hex 32
   ```
2. Hash dazu bilden, bei der Abfrage den Schlüssel einfügen:
   ```bash
   docker run --rm -it caddy:2 caddy hash-password
   ```
3. In der `.env` eintragen: den Hash bei `ALEXA_HASH`, die Geräte-IDs bei `ALEXA_ROLLLAEDEN` und `ALEXA_SCHALTER`, getrennt durch `|`. Hast du von einer Art keine, bleibt `0` stehen.
4. Vorlage [alexa.caddy](../vorlagen/caddy-extra/alexa.caddy) dazulegen und laden:
   ```bash
   cd /opt/smartfriends
   cp anleitung/vorlagen/caddy-extra/alexa.caddy caddy-extra/
   docker compose run --rm --no-deps caddy caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile
   docker compose up -d --force-recreate caddy
   curl -s -o /dev/null -w "%{http_code}\n" https://zuhause.<DEINE-DOMAIN>/alexa/list
   ```

**Ergebnis, wenn alles passt:** `Valid configuration` und danach `401`.

5. Jetzt mit Schlüssel. `curl` fragt danach, füg ihn dort ein:
   ```bash
   curl -s -o /dev/null -w "%{http_code}\n" -u alexa https://zuhause.<DEINE-DOMAIN>/alexa/list
   ```

**Ergebnis, wenn alles passt:** `200`. Erst damit ist sicher, dass der Alexa-Zugang wirklich geladen ist.

**Wenn nicht:** Bei `401` liegt `alexa.caddy` nicht in `caddy-extra`, oder Schlüssel und Hash passen nicht zusammen. Bei `502` läuft die Bridge nicht.

## 6.2 Skill anlegen
1. https://developer.amazon.com/alexa/console/ask öffnen, „Create Skill“, Name zum Beispiel „Zuhause“, Sprache **German (DE)**.
2. „Smart Home“ und „Provision your own“ wählen.
3. „Your Skill ID“ kopieren, Seite offen lassen.

## 6.3 Programm bei AWS anlegen
1. In der AWS-Konsole oben rechts **Europe (Ireland) eu-west-1** wählen. Mit einer anderen Region geht es für deutsche Skills nicht.
2. „Lambda“, „Create function“, „Author from scratch“, eine aktuelle Python-Version.
3. In der Vorlage [lambda_function.py](../vorlagen/alexa/lambda_function.py) oben bei `GERAETE` deine Geräte eintragen. **Es müssen dieselben IDs sein wie in der `.env`.** Dann den ganzen Inhalt in den Editor einfügen und „Deploy“ drücken.
4. „Configuration“, „General configuration“: Timeout auf 10 Sekunden.
5. „Configuration“, „Environment variables“:

   | Name | Wert |
   |---|---|
   | `BASIS_URL` | `https://zuhause.<DEINE-DOMAIN>/alexa` |
   | `ALEXA_SCHLUESSEL` | der Schlüssel aus 6.1, nicht der Hash |
   | `ERLAUBTER_NUTZER` | vorerst `offen`, damit wird noch jeder abgelehnt |

6. „Add trigger“, „Alexa“, „Alexa Smart Home“, Skill-ID einfügen.
7. „Copy ARN“ und in der Alexa-Konsole bei „Default endpoint“ einfügen, speichern.

**Irland ist gesperrt?** Bei einem neuen AWS-Konto kann die Region festgelegt sein. Im Test halfen: Tarif-Upgrade, „Erweiterte Features aktivieren“ (nicht umkehrbar, das Ausgabenlimit entfällt), `eu-west-1` in der Richtlinie zur Regionsbeschränkung ergänzen und Irland unter „Sichtbare Regionen“ einschalten.

## 6.4 Anmeldung verbinden
1. https://developer.amazon.com/loginwithamazon/console/site/lwa/overview.html öffnen und ein Sicherheitsprofil anlegen.
2. In der Alexa-Konsole unter „Account Linking“, „Auth Code Grant“:

   | Feld | Wert |
   |---|---|
   | Web Authorization URI | `https://www.amazon.com/ap/oa` |
   | Access Token URI | `https://api.amazon.com/auth/o2/token` |
   | Client ID und Secret | aus dem Sicherheitsprofil |
   | Authentication Scheme | HTTP Basic |
   | Scope | `profile:user_id` |

3. Speichern, unten alle „Alexa Redirect URLs“ kopieren und im Sicherheitsprofil unter „Web Settings“, „Allowed Return URLs“ eintragen.

## 6.5 Koppeln und freigeben
1. Alexa-App: Skills, „Ihre Skills“, „Entwickler“, deinen Skill aktivieren und anmelden.
2. Die erste Gerätesuche findet **absichtlich nichts**, weil noch kein Konto freigegeben ist.
3. AWS, Lambda, „Monitor“, „View CloudWatch logs“: In der Zeile „Angefragt hat:“ steht deine Kennung. Trag sie bei `ERLAUBTER_NUTZER` ein. Sie gehört nicht in einen Chat.
4. „Alexa, suche meine Geräte.“

**Ergebnis, wenn alles passt:** alle Geräte aus `GERAETE` in der Alexa-App.

## 6.6 Gut zu wissen
- **Keine Zahlen in Rollladen-Namen.** „Rollladen 2 schließen“ verstand Alexa als Änderung um 2 Prozent. Benenne sie in der Alexa-App um, etwa in „Rollladen Links“. In der Box kann der alte Name bleiben.
- **Prozent heißt geschlossen:** 10 Prozent ist fast offen, 100 Prozent ganz zu.
- **Sieht 50 Prozent nicht nach halb zu aus,** trag bei `MESSPUNKTE` eigene Werte ein. Wie das geht, steht in der Datei.
- **Versteht Alexa einen Satz nicht,** etwa „Außenlicht an“, leg in der Alexa-App eine Routine mit genau diesem Satz an.
- **Szenen aus der Box** kennt die Bridge nicht. Nimm dafür Alexa-Routinen.
- Änderst du Geräte im Programm, such danach in Alexa neu nach Geräten.
