# Schritt 8: Anmeldung mit Code per Mail (Erweiterung, wahlweise)

**Ziel:** Neben dem Passwort brauchst du einen sechsstelligen Code, der per Mail kommt. Wer nur dein Passwort kennt, kommt damit nicht mehr an deine Rollläden.

**Voraussetzung:** Weg A ist fertig und getestet, deine Seite läuft mit HTTPS. Für Weg B ist dieser Schritt nicht geeignet, weil die Anmeldung HTTPS braucht.

So läuft es danach:
1. Du öffnest die Seite und gibst wie bisher dein Passwort ein.
2. Du tippst auf „Code schicken“ und gibst den Code aus der Mail ein.
3. Das Gerät bleibt 30 Tage angemeldet, in dieser Zeit brauchst du weder Passwort noch Code.

**Warum erst das Passwort?** Käme der Code zuerst, könnte jeder Fremde Mails an dich auslösen und dich über die Begrenzung sogar aussperren. So bedeutet ein Code, den du nicht angefordert hast: Jemand kennt dein Passwort.

**Stand:** Bei mir läuft das seit Anfang Januar 2027, mit Versand über Proton Mail. Die Vorlage hier ist daraus verallgemeinert und mit nachgestellten Mails und Geräten geprüft. Andere Mailanbieter habe ich nicht getestet.

## 8.1 Was du brauchst
- **Ein Postfach zum Versenden**, das SMTP erlaubt. Du brauchst den Postausgangsserver, den Port (meist 587, sonst 465), den Benutzernamen und ein Passwort.
- **Ein Postfach zum Empfangen**, das du auf dem Handy liest. Sichere es selbst mit einer Zwei-Faktor-Anmeldung ab, denn dort kommen deine Codes an.

Viele Anbieter verlangen für SMTP ein eigenes App-Passwort oder einen Token. Nimm das immer, wenn es angeboten wird, und nicht dein normales Mail-Passwort. Mit einem normalen Passwort könnte jemand, der in den Server kommt, auch deine Mails lesen. Gibt es nichts Eigenes, nimm ein Postfach, das du nur für die Codes anlegst.

Bei **Proton Mail** heißt das „SMTP-Token“ und steht unter „Einstellungen“, „IMAP/SMTP“. Es kann nur senden, braucht aber einen bezahlten Tarif und eine eigene Domain.

## 8.2 Dateien und Einstellungen
```bash
cd /opt/smartfriends
git -C anleitung pull
mkdir -p code-login
cp anleitung/vorlagen/code-login/app.py anleitung/vorlagen/code-login/versand-eintragen.sh code-login/
cp anleitung/vorlagen/code-login/compose.override.yml .
sudo install -d -m 700 -o 10001 -g 10001 code-login/daten
sudo install -d -m 750 -o root -g 10001 code-login/geheim
```
Trag dann in der `.env` diese Zeilen ein. Das Mail-Passwort gehört **nicht** dazu, es kommt in 8.3.
```text
CODE_SMTP_HOST=<POSTAUSGANGSSERVER>
CODE_SMTP_PORT=587
CODE_SMTP_BENUTZER=<BENUTZER-BEIM-MAILANBIETER>
CODE_ABSENDER=<ABSENDER-ADRESSE>
CODE_EMPFAENGER=<DEINE-MAILADRESSE>
```

**Ergebnis, wenn alles passt:** `ls code-login` zeigt `app.py`, `daten`, `geheim` und `versand-eintragen.sh`. An deiner Seite hat sich noch nichts geändert.

## 8.3 Versand einrichten
```bash
cd /opt/smartfriends
docker compose up -d code-login
sudo bash code-login/versand-eintragen.sh
```
Füg das Passwort oder den Token selbst ein. Du siehst dabei nichts, das ist Absicht. **Er gehört nicht in den Chat.**

**Ergebnis, wenn alles passt:** `Testmail ist raus.`, und die Mail liegt in deinem Postfach. Sieh auch im Spam-Ordner nach und markiere sie dort als „Kein Spam“. Mach erst weiter, wenn du sie wirklich siehst.

**Wenn nicht:**
- „lehnt Benutzer oder Passwort ab“: Viele Anbieter brauchen hier ein App-Passwort statt des normalen.
- `TimeoutError`: Manche Serveranbieter sperren Mailports. Probier den anderen Port (587 oder 465) oder frag dort nach.
- Dienst startet nicht: `docker compose logs code-login` nennt die fehlende Einstellung.
- Nach jeder Änderung in der `.env`: `docker compose up -d code-login`.

## 8.4 Notfallcodes
Fällt der Mailversand aus, kommst du damit trotzdem hinein. **Führ diesen Befehl selbst in deinem eigenen Terminal aus, nicht über die KI,** denn die Codes erscheinen im Klartext:
```bash
cd /opt/smartfriends
docker compose exec code-login python -I /app/app.py notfallcodes
```

**Ergebnis, wenn alles passt:** acht Codes, jeder gilt einmal. Sie werden nur jetzt angezeigt: ausdrucken oder abschreiben und sicher aufbewahren. Rufst du den Befehl noch einmal auf, gelten nur noch die neuen.

## 8.5 Einschalten
Lass das Terminal offen, bis du wieder auf der Seite bist, dann kannst du jederzeit zurück.
```bash
cd /opt/smartfriends
cp Caddyfile Caddyfile.nur-passwort
cp web/index.html web/index.html.alt
cp anleitung/vorlagen/code-login/Caddyfile Caddyfile
cp anleitung/vorlagen/web/index.html web/index.html
docker compose run --rm --no-deps caddy caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile
```
Hattest du `Caddyfile` oder `index.html` selbst angepasst, etwa bei `NICHT_IN_ALLE`, trag das jetzt in den neuen Dateien nach. Die alten Fassungen liegen daneben.

Steht dort `Valid configuration`, schalte um und prüfe den Schutz:
```bash
docker compose up -d --force-recreate caddy
sleep 5
curl -s -o /dev/null -w "%{http_code}\n" https://zuhause.<DEINE-DOMAIN>/
curl -s -o /dev/null -w "%{http_code}\n" https://zuhause.<DEINE-DOMAIN>/list
```

**Ergebnis, wenn alles passt:** zuerst `302`, dann `401`. Öffne jetzt am Handy `https://zuhause.<DEINE-DOMAIN>/anmelden` und melde dich mit Passwort und Code an. Danach erscheinen deine Geräte.

**Wenn nicht, zurück zum alten Stand:**
```bash
cd /opt/smartfriends
cp Caddyfile.nur-passwort Caddyfile
docker compose up -d --force-recreate caddy
```
- Kommt `502`, läuft der Dienst nicht: `docker compose logs code-login`.
- Zeigt das Handy „keine Verbindung“, hat es noch die alte Seite gespeichert. Öffne die Adresse mit `/anmelden` am Ende.

**Auf dem Server läuft schon ein eigener Webserver?** Dann übernimm die beiden Blöcke `@anmelden` und `forward_auth` aus der Vorlage in dessen Regeln. Er muss im selben Docker-Netz liegen wie `code-login`.

## 8.6 Gut zu wissen
- **Ein Code kommt, den du nicht angefordert hast?** Jemand kennt dein Passwort. Ändere es wie in Schritt 4.2 und melde alle Geräte ab.
- **Handy verloren?** Öffne auf einem anderen Gerät die Seite mit `/anmelden`, melde dich an und tippe auf „Alle Geräte abmelden“. Ein neues Passwort allein meldet das verlorene Gerät nicht ab. Auf dem Server geht es so:
  ```bash
  docker compose exec code-login python -I /app/app.py alle-abmelden
  ```
- **Die Grenzen:** Ein Code gilt 10 Minuten und einmal. Nach 5 falschen Eingaben brauchst du einen neuen. Höchstens 5 Mails in 15 Minuten und 20 am Tag.
- **Jeder Browser zählt als eigenes Gerät,** auch das Symbol auf dem Home-Bildschirm und der Browser innerhalb von Telegram. Dort meldest du dich jeweils einmal an.
- **Alexa läuft unverändert weiter,** sie hat ihren eigenen Schlüssel. Ruft bei dir ein anderes Programm die Seite mit dem Passwort auf, geht das nicht mehr.
- **Gespeichert** werden nur Fingerabdrücke von Codes und Geräten, nie die Werte selbst. Das Mail-Passwort liegt lesbar auf dem Server, deshalb in einem eigenen Ordner mit engen Rechten.
