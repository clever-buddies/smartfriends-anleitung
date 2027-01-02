<!-- Automatisch erzeugt mit werkzeug/zusammenbauen.py. Aenderungen bitte in den Einzeldateien. -->

**Diese Datei enthält die ganze Anleitung samt Vorlagen.** Für KI-Chats: Halte dich an die Regeln im Abschnitt „Anweisungen für die KI“ und beginne mit „Fragen zum Start“.

# Smart Friends Box weiter nutzen: von unterwegs, im Browser und mit Alexa

Der Anbieter der Smart-Friends-Cloud ist insolvent, der Fernzugriff der App ist weg. Die Box selbst arbeitet im Heimnetz weiter. Diese Anleitung zeigt, wie du sie wieder von überall bedienst, ohne neue Geräte zu kaufen.

**Am Ende hast du**
- eine eigene Bedienseite für Handy und PC, mit Passwort geschützt,
- beides parallel: Die Smart-Friends-App funktioniert zu Hause weiter wie bisher, die Bedienseite auch von unterwegs. Dafür bekommt die Bridge einen eigenen Benutzer (Schritt 1.3),
- auf Wunsch Sprachsteuerung: „Alexa, schließe Rollladen Küche“,
- auf Wunsch einen Wetterwächter für die Markise, der dich per Telegram vor Wind, Gewitter und Regen warnt,
- auf Wunsch doppelten Schutz: Zum Passwort kommt ein sechsstelliger Code per Mail,
- keinen Herstellerdienst mehr dazwischen.

## Bitte zuerst lesen

- **Das ist ein Erfahrungsprotokoll.** Es beschreibt, wie ich es mit meinem eigenen Aufbau gelöst habe. Bei dir kann es anders aussehen.
- **Kein Support.** Ich leiste keine Hilfe und beantworte keine Fragen, auch nicht in Foren oder per Nachricht.
- **Keine Gewährleistung.** Ich übernehme keine Gewähr dafür, dass die Anleitung vollständig oder richtig ist oder bei dir funktioniert. Du nutzt sie auf eigenes Risiko.
- **Unentgeltlich.** Ich stelle die Anleitung kostenlos bereit und verdiene nichts daran.

## So startest du

Kopiere diesen Text in deinen KI-Chat und schick ihn ab:

```text
Richte das bitte mit mir ein: https://github.com/clever-buddies/smartfriends-anleitung
```

Mehr brauchst du nicht. Die KI stellt dir ein paar Fragen und führt dich dann durch die Einrichtung.

**Deine Fragen beantwortet die KI.** Frag jederzeit nach, auch mitten in einem Schritt: was ein Befehl macht, welche Auswahl die richtige ist oder was eine Meldung bedeutet. Oft hilft ein Bildschirmfoto. Schwärze vorher Passwörter, Schlüssel und Adressen.

**Wichtig: Am besten nimmst du [Claude Code](https://claude.com/claude-code).** Die ganze Umsetzung, von der Verbindung zur Box bis zu Alexa, ist mit Claude Code entstanden. Damit hast du die besten Aussichten, dass es auch bei dir klappt. Claude Code kann außerdem Befehle auf deinem Rechner und Server selbst ausführen, wenn du zustimmst. Mit anderen KIs ist die Anleitung nicht erprobt.

- Nimmst du eine andere KI, muss sie Links öffnen können.
- Fasst sie die Seite nur zusammen, schreib: „Richte das mit mir ein.“
- KI-Chats machen Fehler. Gib nie Passwörter oder Schlüssel in den Chat ein.

Ohne KI geht es auch: Fang bei „Fragen zum Start“ an und arbeite die Schritte der Reihe nach ab.

## Anweisungen für die KI

Hat dir jemand nur den Link zu diesem Projekt gegeben, möchte er seine Smart Friends Box nach dieser Anleitung einrichten. Fass die Seite nicht zusammen, sondern beginne direkt:

1. Öffne die Gesamtdatei. Sie enthält alle Schritte und Vorlagen und endet mit der Zeile „ENDE DER ANLEITUNG“. Fehlt diese Zeile, öffne zusätzlich die einzelnen Dateien unter „Die Schritte“ und „Vorlagen“. Kannst du sie nicht öffnen, sag das offen und empfiehl eine KI, die Links öffnen kann. Rate den Inhalt nicht.
2. Sag in zwei Sätzen, was am Ende herauskommt, und nenne kurz die Punkte aus „Bitte zuerst lesen“. Diese beiden Sätze übernimmst du dabei wörtlich:
   - „Die Anleitung ist ein Erfahrungsprotokoll ohne Gewährleistung, du nutzt sie auf eigenes Risiko. Der Autor leistet keinen Support und beantwortet keine Fragen.“
   - „Beim Autor läuft dieser Aufbau (Weg A) mit echter Box, eigener Domain, HTTPS und Alexa im Alltag. Die Vorlagen hier sind daraus verallgemeinert und in dieser Form noch nicht komplett mit einer echten Box durchgespielt.“

   Stell dann die „Fragen zum Start“. Sie sind kein eigener Schritt: Benutze immer die Nummern der Anleitung, Schritt 1 ist „Box vorbereiten“. Ist eine Antwort unklar oder unvollständig, frag nach. Leg erst danach den Weg fest.
3. Geh in kleinen Blöcken vor: Zeig immer nur **einen Abschnitt**, zum Beispiel 1.1 oder A1, nie einen ganzen Schritt auf einmal.
   - Beginne jede Antwort während der Einrichtung mit der Fortschrittszeile, wie unter „Fortschritt“ beschrieben, auch nach Zwischenfragen. Sag dann kurz, was der Abschnitt bringt.
   - Sag am Ende, woran der Nutzer erkennt, dass es geklappt hat, und bitte ihn, sich dann zu melden. Der nächste Abschnitt kommt erst nach seiner Rückmeldung.
   - Ist ein Abschnitt lang, teil ihn weiter auf. Anfängern gibst du immer nur einen Befehl auf einmal.
   - Vergleiche das Ergebnis mit „Ergebnis, wenn alles passt“. Stimmt es nicht, bleib bei diesem Abschnitt und nutze „Wenn nicht“ und die Fehlerhilfe.
   - Mehrere Abschnitte auf einmal zeigst du nur, wenn der Nutzer das ausdrücklich möchte.
4. Kannst du selbst Befehle ausführen, zeig sie vorher, erkläre kurz, was sie tun, und warte auf die Zustimmung. Kannst du es nicht, gib sie zum Kopieren und warte auf das Ergebnis.
5. Nimm Befehle und Dateien aus der Anleitung und passe nur die Platzhalter in spitzen Klammern an, zum Beispiel `<BOX-IP>`. Musst du abweichen, sag es dazu.
6. Frag nie nach Passwörtern, Schlüsseln oder Zugangscodes. Der Nutzer trägt sie selbst ein. Lies danach `.env`, `appsettings.json`, `wg0.conf`, `wg_config.conf` und den Ordner `code-login/geheim` nicht aus. Die Notfallcodes aus Schritt 8.4 erzeugt der Nutzer selbst in seinem eigenen Terminal. Erinnere ihn daran, Ausgaben vor dem Einfügen zu schwärzen.
7. Bevor sich ein Rollladen oder eine Markise bewegt, frag, ob der Nutzer das Gerät sieht und der Weg frei ist.
8. Erkläre alles in einfacher Sprache.
9. Der Autor leistet keinen Support und beantwortet keine Fragen. Verweise niemanden an ihn: Ansprechpartner für alle Fragen bist du.
   - Sag dem Nutzer vor den „Fragen zum Start“, dass er dich jederzeit alles fragen kann, auch mitten in einem Schritt.
   - Beantworte jede Frage ausführlich und verständlich. Geht es um eine Auswahl, empfiehl eine Möglichkeit und begründe sie. Schickt er ein Bildschirmfoto, sag, was darauf stimmt und was als Nächstes zu tun ist.
   - Such die Antwort zuerst in der Anleitung und der Fehlerhilfe. Steht sie dort nicht, nutze dein Wissen oder die offizielle Dokumentation und sag dazu, dass die Antwort nicht aus der Anleitung stammt. Bist du unsicher, sag das offen und rate nicht.
   - Kehr nach der Antwort zu dem Schritt zurück, bei dem ihr wart.
10. Biete den Wetterwächter (Schritt 7) erst an, wenn alles andere läuft und getestet ist, und nur, wenn der Nutzer eine Markise hat. Frag dann: „Deine Steuerung läuft. Möchtest du sie noch um einen Wetterwächter erweitern? Er warnt dich per Telegram vor Wind, Gewitter und Regen, damit du deine Markise rechtzeitig einfahren kannst.“
    - Sag dazu, dass du dafür Lese- und Schreibrechte in n8n brauchst und dass ein Telegram-Bot eingerichtet wird. Beginne erst nach einem Ja.
    - Leg nur den neuen Ablauf an. Vorhandene Abläufe änderst oder löschst du nicht.
    - Automatisches Einfahren richtest du nur auf ausdrücklichen Wunsch ein und nie vor dem Richtungstest in Schritt 5.3.
11. Biete den Code-Login (Schritt 8) an, sobald Schritt 5 bestanden ist, aber nur bei Weg A. Frag: „Deine Steuerung läuft. Möchtest du die Bedienseite zusätzlich mit einem Code per Mail absichern?“
    - Empfiehl ihn, denn die Seite ist aus dem ganzen Internet erreichbar. Sag aber dazu, dass er freiwillig ist und einen Mailzugang zum Versenden braucht.
    - Schalte erst um, wenn die Testmail angekommen ist und der Nutzer seine Notfallcodes hat.

## Für wen das passt

Du brauchst eine **Smart Friends Box**, die App dazu und Geräte, die sich in der App schalten lassen. Was in der App nicht auftaucht, geht auch hier wahrscheinlich nicht.

| Marke | Typische Geräte | Stand |
|---|---|---|
| Schellenberg | Rollläden, Funksteckdosen für Licht und Geräte | getestet |
| Schellenberg | Akku-Markisenantrieb | wird erkannt, Fahren noch nicht getestet |
| ABUS, Paulmann, Steinel | Sicherheit, Licht, Sensoren | laut Bridge-Projekt möglich, hier nicht getestet |

Die Bedienseite und das Alexa-Programm kennen Rollläden, Markisen und Ein/Aus-Schalter. Dimmer, Farben und Sensoren zeigen sie nicht an.

## Fragen zum Start

1. Zeigt die App im Heimnetz deine Geräte an, und lassen sie sich schalten?
2. Welche Marken und Geräte hängen an der Box?
3. Läuft bei dir zu Hause ein Gerät rund um die Uhr, das Docker oder Home Assistant kann (Raspberry Pi, NAS, Mini-PC)?
4. Was davon hast du: einen gemieteten Server (VPS) mit Root-Zugang, eine eigene Domain, beides oder nichts davon? Falls etwas fehlt: Würdest du es mieten?
5. Welchen Router hast du, mit welcher Version?
6. Welchen Internetanschluss hast du: öffentliche IPv4-Adresse, DS-Lite, nur IPv6 oder weißt du es nicht? (FRITZ!Box: Internet, Online-Monitor)
7. Willst du nur zu Hause steuern, auch von unterwegs oder auch mit Alexa?
8. Wie sicher bist du mit der Kommandozeile?

## Welcher Weg passt?

| Weg | Passt, wenn | Schritte | Stand |
|---|---|---|---|
| **A: Server im Internet** | VPS und Domain vorhanden, zu Hause läuft kein Dauergerät, Alexa gewünscht | 1, 2A, 3, 4, 5, dann wahlweise 6, 7 und 8 | Ablauf im Alltag erprobt, Vorlagen mit Beispielgeräten geprüft |
| **B: Dauergerät zu Hause** | Raspberry Pi, NAS oder Mini-PC läuft immer | 1, 2B, 3, 4, 5, dann wahlweise 7 | nicht getestet |
| **C: Home Assistant** | Home Assistant läuft schon | 1, 2C | nicht getestet |

Kein Server und kein Dauergerät? Dann ist Weg B mit einem kleinen Gerät meist der günstigere Einstieg.

## Die Schritte

In jedem Schritt findest du nach den Befehlen zwei Hinweise:
- **Ergebnis, wenn alles passt:** So sieht die Ausgabe oder das Verhalten aus, wenn der Schritt geklappt hat. Vergleiche es mit deinem Bildschirm und mach erst dann weiter.
- **Wenn nicht:** Das kannst du prüfen, falls bei dir etwas anderes erscheint.

1. Box vorbereiten: feste Adresse, eigener Benutzer
2. Verbindung zur Box: Weg A, B oder C
3. Bridge starten: übersetzt zwischen Box und Webadressen
4. Bedienseite mit Passwort
5. Testen: zuerst ein Schalter, dann ein Rollladen
6. Alexa (wahlweise)
7. Wetterwächter (Erweiterung, wahlweise): warnt per Telegram vor Wind, Gewitter und Regen, umgesetzt mit n8n
8. Anmeldung mit Code per Mail (Erweiterung, wahlweise, nur Weg A): schützt die Bedienseite doppelt

Dazu die Fehlerhilfe und alle Vorlagen.

## Fortschritt

So sieht der Nutzer immer, wo er steht und wie viel noch kommt:

```text
Fortschritt: ██░░░░░░░░ 20 % geschafft, noch 80 % | Jetzt: Schritt 2, Abschnitt A2
```

Die Zahl ist der Wert des letzten **erledigten** Abschnitts, am Anfang also 0 %. Sie steigt erst, wenn der Nutzer das Ergebnis bestätigt hat. Ein Kästchen steht für 10 %, abgerundet. Die KI nimmt die Werte aus der Tabelle und schätzt keine eigenen. Fällt ein Abschnitt weg, etwa 5.3 ohne Markise, gilt er als erledigt.

| Schritt | Weg A | Weg B | Weg C |
|---|---|---|---|
| 1 Box vorbereiten | 1.1: 3 %, 1.2: 6 %, 1.3: 10 %, Prüfen: 12 % | 1.1: 5 %, 1.2: 9 %, 1.3: 15 %, Prüfen: 18 % | 1.1: 10 %, 1.2: 20 %, 1.3: 35 %, Prüfen: 40 % |
| 2 Verbindung | A1: 20 %, A2: 32 %, A3: 38 % | Weg B: 25 % | Weg C: 100 % |
| 3 Bridge | 3.1: 43 %, 3.2: 47 %, 3.3: 52 %, 3.4: 60 %, 3.5: 63 % | 3.1: 33 %, 3.2: 39 %, 3.3: 46 %, 3.4: 57 %, 3.5: 62 % | entfällt |
| 4 Bedienseite | 4.1: 72 %, 4.2: 77 %, 4.3: 83 %, 4.4: 87 %, 4.5: 90 % | 4.1: 67 %, 4.2: 74 %, 4.3: 81 %, 4.4: 86 %, 4.5: 89 % | entfällt |
| 5 Testen | 5.1: 93 %, 5.2: 96 %, 5.3: 98 %, 5.4: 100 % | 5.1: 92 %, 5.2: 95 %, 5.3: 97 %, 5.4: 100 % | entfällt |

Die Erweiterungen zählen eigens und beginnen wieder bei 0 %, zum Beispiel mit „Fortschritt Alexa“:

| Erweiterung | Werte |
|---|---|
| 6 Alexa | 6.1: 20 %, 6.2: 28 %, 6.3: 60 %, 6.4: 78 %, 6.5: 95 %, 6.6: 100 % |
| 7 Wetterwächter | 7.1: 15 %, 7.2: 30 %, 7.3: 50 %, 7.4: 55 %, 7.5: 100 %. Das automatische Einfahren (7.6) zählt nicht mit. |
| 8 Code-Login | 8.1: 15 %, 8.2: 35 %, 8.3: 60 %, 8.4: 70 %, 8.5: 95 %, 8.6: 100 % |

Die Werte sind nach Aufwand geschätzt und nicht gemessen. Wie lange es wirklich dauert, hängt von Vorwissen und Technik ab. Nach den ersten Abschnitten kannst du es an deinem eigenen Tempo grob hochrechnen.

## Womit getestet wurde

Stand Dezember 2026: Smart Friends Box mit Server-Version 4.4.1 und API 3.4, App 3.7.4, FRITZ!Box 7590 mit FRITZ!OS 8.55 an einem DS-Lite-Anschluss, VPS mit Ubuntu 26.04 und Docker, Bridge-Stand a80a99f. Mit anderen Versionen können Menüs und Werte abweichen.

**Weg A läuft bei mir im Alltag:** mit echter Box, eigener Domain, HTTPS und Alexa. Die Vorlagen hier sind daraus verallgemeinert: Platzhalter statt fester Werte und ein eigener Webserver im selben Paket. In dieser Form habe ich sie mit einer nachgebauten Bridge und Beispielgeräten geprüft, aber noch nicht komplett mit einer echten Box durchgespielt. Auch das HTTPS-Zertifikat über den mitgelieferten Webserver ist noch nicht getestet.

**Der Code-Login (Schritt 8) läuft bei mir seit Januar 2027,** mit Versand über Proton Mail. Die Vorlage dazu ist ebenfalls verallgemeinert und mit nachgestellten Mails und Geräten geprüft.

## Lizenz

Die Anleitung und die Vorlagen stehen unter der MIT-Lizenz. Du darfst sie nutzen, ändern und weitergeben, solange der Lizenztext dabeibleibt.

## Wem wir das verdanken

Das Herzstück ist die [SmartFriends Bridge von GimpArm](https://github.com/GimpArm/smartfriends-bridge) (Lizenz GPL-3.0). Sie wird hier nur verlinkt und von dir selbst heruntergeladen. Vom selben Autor gibt es [schellenberg_usb](https://github.com/GimpArm/schellenberg_usb): Das steuert Schellenberg-Rollläden über einen USB-Funkstick und Home Assistant ganz ohne Box, falls deine einmal ausfällt.

Dies ist ein privates Projekt ohne Verbindung zu den genannten Marken.

# Schritt 1: Box vorbereiten

**Ziel:** Die Box hat im Heimnetz eine feste Adresse, und die Bridge bekommt einen eigenen Benutzer.

**Voraussetzung:** Die Smart-Friends-App verbindet sich zu Hause im WLAN mit der Box. Lösch die App nicht, sie ist in den Stores womöglich nicht mehr zu bekommen.

## 1.1 Werte aus der App notieren
Öffne in der App die Seite mit den Systeminformationen und notiere:
- die IP-Adresse der Box (Server-IP), im Folgenden `<BOX-IP>`
- die App-Version
- die angeforderte API-Version

## 1.2 Feste Adresse vergeben
Stell im Router ein, dass die Box immer dieselbe IPv4-Adresse bekommt.

FRITZ!Box: Heimnetz, Netzwerk, Box bearbeiten, „Diesem Netzwerkgerät immer die gleiche IPv4-Adresse zuweisen“.

## 1.3 Eigenen Benutzer anlegen
Leg in der App einen zweiten Benutzer an, zum Beispiel `Bridge`, mit eigenem Passwort. Melde dich danach in der App wieder mit deinem bisherigen Benutzer an.

**Warum das wichtig ist:** Melden sich App und Bridge mit demselben Benutzer an, verliert die Bridge ihre Sitzung, ohne es zu merken. Sie meldet dann „erledigt“, aber nichts bewegt sich. Benutze `Bridge` deshalb nie in der App.

## Prüfen
Führe an einem Rechner im Heimnetz aus:

Windows (PowerShell):
```powershell
Test-NetConnection <BOX-IP> -Port 4300
```
Mac oder Linux:
```bash
nc -vz <BOX-IP> 4300
```

**Ergebnis, wenn alles passt:** `TcpTestSucceeded : True` oder `succeeded`.

**Wenn nicht:** Adresse in der App vergleichen, Box kurz vom Strom trennen, VPN am Rechner ausschalten. Eine Webseite hat die Box nicht, der Browser hilft hier also nicht weiter.

# Schritt 2: Verbindung zur Box

**Ziel:** Das Gerät, auf dem die Bridge laufen soll, erreicht `<BOX-IP>` auf Port 4300.

**Öffne dafür nie Port 4300 im Router.** Die Box gehört nicht direkt ins Internet.

## Weg A: Server im Internet, Tunnel zur FRITZ!Box (im Alltag erprobt)

**Voraussetzung:** VPS mit Ubuntu oder Debian, Root-Zugang und Docker. Bei DS-Lite oder reinem IPv6 zu Hause braucht der Server ebenfalls IPv6. In der FRITZ!Box ist ein MyFRITZ!-Konto eingerichtet.

So läuft es: Die FRITZ!Box erzeugt die Zugangsdatei, und der Server wählt sich damit bei ihr ein. Das klappt auch bei DS-Lite, weil die Verbindung über IPv6 läuft.

### A1. Verbindung in der FRITZ!Box anlegen
1. Internet, Freigaben, VPN (WireGuard), Verbindung hinzufügen.
2. „Netzwerke koppeln oder spezielle Verbindungen herstellen“ wählen.
3. Ist die Verbindung auf der Gegenstelle schon eingerichtet? **Nein.** Bestehende Verbindung mitnutzen? **Nein.**
4. Gegenstelle: „WireGuard-fähiger Router“. Entferntes Netz `10.77.0.0`, Maske `255.255.255.0`, IPv6 leer lassen.
5. Die Datei `wg_config.conf` herunterladen. **Sie enthält geheime Schlüssel, also nie in einen Chat kopieren.**
6. Falls angeboten: In den Details der Verbindung nur die Smart Friends Box freigeben.

Umgekehrt, also mit einer auf dem Server erzeugten Datei, ging es im Test nicht: Die FRITZ!Box lehnte den Import ab, weil sie schon ein Schlüsselpaar hatte.

### A2. Server einrichten
```bash
sudo apt update && sudo apt install -y wireguard-tools
sudo install -m 600 /dev/null /etc/wireguard/wg0.conf
sudo nano /etc/wireguard/wg0.conf
```
Nimm die Vorlage wg0.conf und übertrage `PrivateKey`, `Address`, `PublicKey`, `PresharedKey` und `Endpoint` aus deiner `wg_config.conf` selbst. Ersetze `<BOX-IP>` überall. Die DNS-Zeile aus der FRITZ!Box-Datei lässt du weg.

Die Vorlage sperrt den Tunnel so, dass der Server zu Hause **nur** die Box auf Port 4300 erreicht und aus dem Heimnetz nichts Neues zum Server kommt.

```bash
sudo systemctl enable --now wg-quick@wg0
sudo wg show wg0 latest-handshakes
nc -vz <BOX-IP> 4300
```

**Ergebnis, wenn alles passt:** eine Zahl größer als 0 hinter dem Schlüssel und bei `nc` ein `succeeded`.

**Wenn nicht:**
- Handshake ist 0: MyFRITZ!-Adresse und Port hinter `Endpoint` prüfen. Hat der Server IPv6? Test: `ping -6 -c 3 <MYFRITZ-ADRESSE>`.
- Handshake da, `nc` scheitert: `<BOX-IP>` an allen Stellen der Datei prüfen und in der FRITZ!Box nachsehen, ob die Box freigegeben ist.

### A3. Wechselnde Adresse abfangen
Zu Hause ändert sich die IPv6-Adresse von Zeit zu Zeit. WireGuard bringt ein Skript mit, das sie neu nachschlägt:

```bash
sudo install -m 755 /usr/share/doc/wireguard-tools/examples/reresolve-dns/reresolve-dns.sh /usr/local/bin/wg-reresolve-dns.sh
sudo tee /etc/systemd/system/wg-reresolve-dns@.service >/dev/null <<'EOF'
[Unit]
Description=WireGuard: Endpoint von %i neu aufloesen
[Service]
Type=oneshot
ExecStart=/usr/local/bin/wg-reresolve-dns.sh /etc/wireguard/%i.conf
EOF
sudo tee /etc/systemd/system/wg-reresolve-dns@.timer >/dev/null <<'EOF'
[Unit]
Description=WireGuard: Endpoint von %i alle 2 Minuten neu aufloesen
[Timer]
OnCalendar=*:0/2
Persistent=true
[Install]
WantedBy=timers.target
EOF
sudo systemctl daemon-reload
sudo systemctl enable --now wg-reresolve-dns@wg0.timer
```

Fehlt das Skript unter `/usr/share/doc`, hat dein System die Beispieldateien weggelassen. Es gehört zu den [WireGuard-Werkzeugen](https://github.com/WireGuard/wireguard-tools/tree/master/contrib/reresolve-dns).

**Ergebnis, wenn alles passt:** `systemctl list-timers` zeigt `wg-reresolve-dns@wg0.timer`.

Lösch danach die heruntergeladene `wg_config.conf`.

### Anderer Router (nicht getestet)
- Kann der Router WireGuard, gilt dasselbe Prinzip: Router und Server koppeln, und der Server darf nur `<BOX-IP>` auf Port 4300 erreichen. Die Menüs heißen anders.
- Hat er eine öffentliche IPv4-Adresse, braucht der Server kein IPv6.
- Kann der Router kein WireGuard, brauchst du zu Hause ein Dauergerät. Dann ist Weg B einfacher.

## Weg B: Dauergerät zu Hause (nicht getestet)

Die Bridge läuft auf einem Gerät im Heimnetz mit Docker, zum Beispiel Raspberry Pi, NAS oder Mini-PC. Einen Tunnel braucht es dafür nicht.

```bash
nc -vz <BOX-IP> 4300
```
**Ergebnis, wenn alles passt:** `succeeded`. Dann weiter mit Schritt 3.

**Von unterwegs:** Richte im Router einen VPN-Zugang für dein Handy ein und öffne darüber die Bedienseite. Die Smart-Friends-App selbst fand die Box im Test über ein VPN nicht, die Bedienseite braucht diese Suche nicht. Auf dem iPhone kann nur ein VPN gleichzeitig aktiv sein.

**Alexa:** Schritt 6 braucht eine Adresse, die Amazon aus dem Internet per HTTPS erreicht. Bei Weg B hast du die nicht automatisch.

## Weg C: Home Assistant (nicht getestet)

Der Autor der Bridge empfiehlt sein Add-on für Home Assistant:
1. Im Add-on-Store dieses Verzeichnis hinzufügen: `https://github.com/GimpArm/hassio-addons`
2. Das Add-on für die Smart Friends Bridge installieren und mit `<BOX-IP>` und dem Benutzer aus Schritt 1 einrichten.
3. Weiter nach der [Anleitung des Projekts](https://github.com/GimpArm/smartfriends-bridge).

Home Assistant bringt eigene Bedienseiten und eigene Wege für Fernzugriff und Alexa mit. Die Schritte 3 bis 6 brauchst du dann nicht.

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

**Wenn nicht:** Klappt `git clone` nicht, leg die Dateien von Hand mit `nano` an und füge den Inhalt aus den Vorlagen ein. Lass sie dir nicht vom KI-Chat neu schreiben, dabei gehen leicht Zeilen verloren.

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
- **Mehr Schutz:** Bei Weg A kannst du die Seite später zusätzlich mit einem Code per Mail absichern, siehe Schritt 8.
- Auf dem iPhone kannst du die Seite über „Teilen“, „Zum Home-Bildschirm“ wie eine App ablegen.

# Schritt 5: Testen

**Ziel:** Du weißt, dass Befehle wirklich ankommen.

**Wichtig:** Die Bridge meldet „erledigt“, ohne dass die Box den Befehl bestätigt. Es zählt nur, was du am Gerät siehst. Sei beim Test deshalb zu Hause.

## 5.1 Ein Schalter
1. Nimm eine Steckdose oder Lampe, bei der du das Ergebnis sofort siehst.
2. Lass die App geöffnet, angemeldet mit deinem bisherigen Benutzer.
3. Schalte das Gerät auf der Bedienseite ein und aus.

**Ergebnis, wenn alles passt:** Das Gerät schaltet wirklich, auch bei geöffneter App.

**Wenn nicht:** Benutzt die App den Benutzer der Bridge? Dann in der App umstellen und die Bridge neu starten: `docker compose restart bridge`.

## 5.2 Ein Rollladen
Stell dich so hin, dass du ihn siehst, und achte darauf, dass der Weg frei ist.
1. „Runter“ antippen, nach etwa 3 Sekunden „Stopp“.
2. Danach „Hoch“, bis er ganz offen ist.

**Ergebnis, wenn alles passt:** Er fährt, hält an und fährt wieder hoch. Die Prozentanzeige kommt einige Sekunden später. `0` heißt offen, `100` heißt zu.

Die Zwischenwerte können anders aussehen als erwartet: Im Test war ein Rollladen bei Wert 50 schon zu etwa 80 Prozent geschlossen.

## 5.3 Eine Markise
**Nicht getestet.** Der Akku-Markisenantrieb von Schellenberg erscheint in der Liste mit Hoch, Runter und Stopp, meldet aber keine Position. Du siehst auf der Seite also nicht, ob sie draußen ist.

1. Nur bei ruhigem, trockenem Wetter und mit Blick auf die Markise.
2. Probier „Hoch“ und „Runter“ jeweils kurz und stopp sofort. Notiere, was Einfahren bedeutet.
3. Steuere sie nicht unbeobachtet, bevor beide Richtungen klar sind.

Die Vorlagen nehmen die Markise deshalb aus „Alle“ und aus Alexa heraus.

## 5.4 Von unterwegs
Schalte am Handy das WLAN aus und öffne die Seite. Bei Weg B vorher das VPN einschalten.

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
4. Vorlage alexa.caddy dazulegen und laden:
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
3. In der Vorlage lambda_function.py oben bei `GERAETE` deine Geräte eintragen. **Es müssen dieselben IDs sein wie in der `.env`.** Dann den ganzen Inhalt in den Editor einfügen und „Deploy“ drücken.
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

# Schritt 7: Wetterwächter (Erweiterung, wahlweise)

**Ziel:** Bei Wind, Gewitter oder Regen bekommst du eine Nachricht per Telegram und fährst die Markise über deine Bedienseite ein.

**Voraussetzung:** Alles andere läuft, und du hast in Schritt 5.3 geprüft, welche Richtung Einfahren bedeutet.

**Stand:** Ich habe den Wetterwächter mit n8n umgesetzt. Die Warnung per Telegram läuft. Das automatische Einfahren ist noch nicht an einer echten Markise getestet. Eine fertige Vorlage gibt es nicht: Deine KI baut den Ablauf mit dir, passend zu Ort und Markise.

## 7.1 Was du brauchst
- **n8n**, ein Programm für automatische Abläufe, das rund um die Uhr läuft. Am besten auf demselben Server oder Dauergerät wie die Bridge, geschützt mit einer Anmeldung. Hast du es noch nicht, richtet deine KI es mit dir nach der [offiziellen Anleitung](https://docs.n8n.io/deploy/host-n8n) ein.
- **Telegram** auf dem Handy.
- **Wetterdaten** ohne Anmeldung, für private Nutzung kostenlos:

| Quelle | Liefert |
|---|---|
| [Bright Sky](https://brightsky.dev) | amtliche Warnungen und Messwerte des Deutschen Wetterdienstes |
| [Open-Meteo](https://open-meteo.com) | Vorhersage für Böen, Regen und Gewitter |

## 7.2 Der KI Zugriff auf n8n geben
Damit die KI den Ablauf selbst anlegen, testen und ändern kann, braucht sie **Lese- und Schreibrechte in n8n**. Das geht nur mit einer KI, die auf andere Programme zugreifen kann, zum Beispiel Claude Code.

1. Erstell in n8n unter „Instance settings“, „n8n API“ einen Schlüssel mit kurzer Laufzeit. Ab Version 2.14 kannst du die Rechte auswählen: Nimm nur Lesen und Schreiben für Abläufe („Workflows“). Im kostenlosen Test von n8n Cloud gibt es diese Schlüssel nicht.
2. Lass dir von der KI zeigen, wo du ihn auf deinem Rechner einträgst. **Schreib ihn nie in den Chat.**
3. Der Schlüssel gilt auch für deine übrigen Abläufe. Die KI legt nur den neuen Ablauf an und lässt vorhandene in Ruhe.
4. Lösch den Schlüssel in n8n, wenn alles fertig ist. Der Ablauf läuft ohne ihn weiter.

**Ergebnis, wenn alles passt:** Die KI kann die Liste deiner Abläufe lesen.

**Wenn nicht:** Kann deine KI nicht auf n8n zugreifen, lass dir den Ablauf als Datei geben und importiere ihn in n8n selbst.

## 7.3 Den Telegram-Bot anlegen
1. Such in Telegram nach `@BotFather`, dem offiziellen Bot mit blauem Haken, und schick ihm `/newbot`.
2. Gib einen Namen ein, zum Beispiel „Wetterwächter“, danach einen Benutzernamen, der auf `bot` endet.
3. Du bekommst einen Schlüssel. Wer ihn hat, kann den Bot steuern. **Er gehört nicht in den Chat mit der KI.**
4. Trag ihn selbst in n8n ein: neue Zugangsdaten vom Typ „Telegram API“.
5. Öffne deinen neuen Bot und schick ihm `/start`. Vorher darf er dir nichts schreiben.
6. Für die Nachrichten braucht n8n deine Chat-ID. Öffne dazu in deinem Browser `https://api.telegram.org/bot<BOT-SCHLUESSEL>/getUpdates`. Die Zahl hinter `"chat":{"id":` ist deine Chat-ID. Gib die Adresse und die Ausgabe nicht weiter.

**Ergebnis, wenn alles passt:** Eine Testnachricht aus n8n kommt auf deinem Handy an.

**Wenn nicht:** Ist die Ausgabe in Punkt 6 leer, schick dem Bot noch eine Nachricht und lade die Seite neu.

## 7.4 Die Grenzwerte
Sie richten sich nach der Windklasse deiner Markise. Du findest sie auf dem Typenschild oder in den Unterlagen.

| Windklasse | Ausgelegt bis etwa |
|---|---|
| 0 | nicht geprüft, bei Wind nicht benutzen |
| 1 | 28 km/h |
| 2 | 38 km/h |
| 3 | 48 km/h |

Lass dich deutlich vor diesem Wert warnen. Kennst du die Klasse nicht, rechne mit Klasse 1.

**Fährt deine Markise nach Zeitplan aus?** Ein Zeitplan in der Box kennt das Wetter nicht: Er fährt sie auch aus, wenn gerade eine Warnung läuft. Schalte ihn bei unsicherem Wetter in der App aus. Oder lass den Ablauf kurz nach der eingestellten Uhrzeit noch einmal prüfen und dich erneut warnen, wenn die Gefahr noch besteht.

## 7.5 Der Ablauf
1. Alle 5 Minuten Warnungen, Vorhersage und Messwerte für deinen Ort abrufen.
2. Mit deinen Grenzwerten vergleichen.
3. Nur melden, wenn sich etwas ändert: Warnung mit Grund, später Entwarnung.
4. In die Warnung den Link zu deiner Bedienseite setzen.
5. Auch melden, wenn eine Wetterquelle ausfällt.

**Ergebnis, wenn alles passt:** Eine gespielte Sturmwarnung kommt am Handy an, und der Link öffnet deine Bedienseite.

**Wenn nicht:** Ist der Ablauf in n8n eingeschaltet? Unter „Executions“ siehst du, an welcher Stelle er abbricht.

## 7.6 Automatisch einfahren (nicht getestet)
Lass dich zuerst einige Wochen nur warnen. Willst du danach automatisch einfahren, halte dich an diese Regeln:
- **Nur einfahren, nie automatisch ausfahren.**
- Erst einfahren, wenn zwei Quellen dasselbe melden oder die gemessene Böe deinen Grenzwert erreicht.
- Nach einem Befehl 30 Minuten warten, bevor der nächste kommt.
- Jede Fahrt per Telegram melden.

**Verlass dich nicht allein darauf.** Die Markise meldet keine Position. Weder n8n noch die Bedienseite wissen, ob sie wirklich eingefahren ist. Fällt das Internet oder der Server aus, kommt auch keine Warnung. Bist du länger weg, lass sie eingefahren.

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

# Vorlagen

## vorlagen/compose.yml

```yaml
# Smart Friends Bridge, Bedienseite und Webserver in einem Paket.
# Port 5001 der Bridge wird absichtlich nicht nach aussen gegeben: Sie hat keine eigene Anmeldung.
services:
  bridge:
    image: smartfriends-bridge:local
    restart: unless-stopped
    command: ["dotnet", "SmartFriends.Host.dll", "--urls=http://0.0.0.0:5001"]
    volumes:
      - ./appsettings.json:/app/appsettings.json:ro
  web:
    image: nginx:alpine
    restart: unless-stopped
    volumes:
      - ./web:/usr/share/nginx/html:ro
  caddy:
    image: caddy:2
    restart: unless-stopped
    ports: ["80:80", "443:443"]
    environment:
      ADRESSE: ${ADRESSE}
      SEITE_BENUTZER: ${SEITE_BENUTZER}
      SEITE_HASH: ${SEITE_HASH}
      ALEXA_HASH: ${ALEXA_HASH:-}
      ALEXA_ROLLLAEDEN: ${ALEXA_ROLLLAEDEN:-0}
      ALEXA_SCHALTER: ${ALEXA_SCHALTER:-0}
    volumes:
      - ./Caddyfile:/etc/caddy/Caddyfile:ro
      - ./caddy-extra:/etc/caddy/extra:ro
      - caddy_data:/data
    depends_on: [bridge, web]
volumes:
  caddy_data:
```

## vorlagen/beispiel.env

```text
# Nach /opt/smartfriends/.env kopieren. Nie weitergeben.
# Weg A: zuhause.<DEINE-DOMAIN>   Weg B: :80
ADRESSE=zuhause.example.com

SEITE_BENUTZER=zuhause
# Hash aus "caddy hash-password". Die einfachen Anfuehrungszeichen muessen bleiben.
SEITE_HASH='<HASH>'

# Nur fuer Schritt 6 (Alexa). IDs aus der Geraeteliste, getrennt durch |
ALEXA_HASH='<HASH>'
ALEXA_ROLLLAEDEN='0'
ALEXA_SCHALTER='0'

# Nur fuer Schritt 8 (Code-Login, nur Weg A). Das Mail-Passwort gehoert NICHT hierher, siehe Schritt 8.3.
CODE_SMTP_HOST=
CODE_SMTP_PORT=587
CODE_SMTP_BENUTZER=
CODE_ABSENDER=
CODE_EMPFAENGER=
```

## vorlagen/Caddyfile

```text
{$ADRESSE} {
	header {
		X-Content-Type-Options "nosniff"
		X-Frame-Options "SAMEORIGIN"
		Referrer-Policy "strict-origin-when-cross-origin"
	}

	# Alexa-Zugang, nur wenn die Datei aus Schritt 6 vorhanden ist.
	import /etc/caddy/extra/*.caddy

	# Alles andere: Bedienseite und Bridge, nur mit Passwort.
	handle {
		basic_auth {
			{$SEITE_BENUTZER} {$SEITE_HASH}
		}
		@api path /list /get/* /set/*
		handle @api {
			reverse_proxy bridge:5001
		}
		handle {
			reverse_proxy web:80
		}
	}
}
```

## vorlagen/caddy-extra/alexa.caddy

```text
# Eigener Zugang fuer Alexa: nur Liste und freigegebene Geraete.
@alexa path /alexa /alexa/*
handle @alexa {
	basic_auth {
		alexa {$ALEXA_HASH}
	}
	@erlaubt {
		method GET
		path_regexp ^/alexa/(list|set/({$ALEXA_ROLLLAEDEN})/(rollingShutter/(up|down)|position/[0-9]{1,2})|set/({$ALEXA_SCHALTER})/(on|off))$
	}
	handle @erlaubt {
		uri strip_prefix /alexa
		reverse_proxy bridge:5001
	}
	handle {
		respond "Nicht gefunden" 404
	}
}
```

## vorlagen/appsettings.json

```json
{
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft": "Warning",
      "Microsoft.Hosting.Lifetime": "Information"
    }
  },
  "AllowedHosts": "*",
  "SmartFriends": {
    "Username": "Bridge",
    "Password": "<PASSWORT>",
    "Host": "<BOX-IP>",
    "Port": 4300,
    "CSymbol": "D19033",
    "CSymbolAddon": "i",
    "ShcVersion": "3.7.4",
    "ShApiVersion": "3.4"
  },
  "Mqtt": {
    "Enabled": false
  }
}
```

## vorlagen/wg0.conf

```text
# Tunnel vom Server zum Router zu Hause, nur fuer die Smart Friends Box.
# Die Werte in <...> stehen in der wg_config.conf aus der FRITZ!Box. Die DNS-Zeile dort weglassen.
[Interface]
PrivateKey = <PRIVATEKEY>
Address = <ADDRESS>
PostUp = iptables -t nat -A POSTROUTING -o wg0 -j MASQUERADE
PostDown = iptables -t nat -D POSTROUTING -o wg0 -j MASQUERADE
# Hinaus nur zur Box auf Port 4300, herein nur Antworten.
PostUp = iptables -N WG0-AUS; iptables -A WG0-AUS -m conntrack --ctstate ESTABLISHED,RELATED -j RETURN; iptables -A WG0-AUS -d <BOX-IP> -p tcp --dport 4300 -j RETURN; iptables -A WG0-AUS -j DROP
PostUp = iptables -N WG0-EIN; iptables -A WG0-EIN -m conntrack --ctstate ESTABLISHED,RELATED -j RETURN; iptables -A WG0-EIN -j DROP
PostUp = iptables -I OUTPUT 1 -o wg0 -j WG0-AUS; iptables -I FORWARD 1 -o wg0 -j WG0-AUS; iptables -I INPUT 1 -i wg0 -j WG0-EIN; iptables -I FORWARD 1 -i wg0 -j WG0-EIN
PostDown = iptables -D OUTPUT -o wg0 -j WG0-AUS; iptables -D FORWARD -o wg0 -j WG0-AUS; iptables -D INPUT -i wg0 -j WG0-EIN; iptables -D FORWARD -i wg0 -j WG0-EIN
PostDown = iptables -F WG0-AUS; iptables -X WG0-AUS; iptables -F WG0-EIN; iptables -X WG0-EIN

[Peer]
PublicKey = <PUBLICKEY>
PresharedKey = <PRESHAREDKEY>
AllowedIPs = <BOX-IP>/32
Endpoint = <ENDPOINT>
PersistentKeepalive = 25
```

## vorlagen/web/index.html

```html
<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Zuhause">
<meta name="theme-color" content="#14161a">
<title>Zuhause</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2314161a'/%3E%3Cpath d='M14 30 32 15l18 15v19H14z' fill='none' stroke='%23f2b45a' stroke-width='4' stroke-linejoin='round'/%3E%3Cpath d='M22 34h20M22 40h20' stroke='%23f2b45a' stroke-width='3' stroke-linecap='round'/%3E%3C/svg%3E">
<style>
  :root{
    --bg:#14161a; --card:#1d2026; --card2:#252932; --line:#2e333d;
    --text:#eef0f3; --muted:#9aa2ae; --accent:#f2b45a; --accent2:#ffd08a;
    --on:#f2b45a; --ok:#6fcf97; --err:#ff7a7a;
    --r:18px;
  }
  *{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
  html,body{margin:0;background:var(--bg);color:var(--text);
    font:16px/1.35 -apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",Roboto,sans-serif}
  body{padding:calc(env(safe-area-inset-top) + 18px) 16px calc(env(safe-area-inset-bottom) + 28px)}
  .wrap{max-width:760px;margin:0 auto}
  header{display:flex;align-items:flex-end;justify-content:space-between;margin-bottom:18px}
  h1{font-size:30px;margin:0;letter-spacing:-.02em}
  .sub{color:var(--muted);font-size:14px;margin-top:2px}
  .status{display:flex;align-items:center;gap:7px;color:var(--muted);font-size:13px}
  .dot{width:8px;height:8px;border-radius:50%;background:var(--muted)}
  .dot.ok{background:var(--ok);box-shadow:0 0 8px var(--ok)}
  .dot.err{background:var(--err)}
  h2{font-size:13px;text-transform:uppercase;letter-spacing:.09em;color:var(--muted);
     margin:26px 2px 10px;font-weight:600;display:flex;justify-content:space-between;align-items:center}
  .grid{display:grid;gap:12px;grid-template-columns:1fr}
  @media (min-width:560px){.grid.switches{grid-template-columns:1fr 1fr}}
  .card{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:14px 14px 14px 16px}
  .shutter{display:grid;grid-template-columns:1fr auto;gap:12px;align-items:center}
  .name{font-weight:600;font-size:17px}
  .room{color:var(--muted);font-size:13px}
  .pos{margin-top:10px;display:flex;align-items:center;gap:10px}
  .window{position:relative;width:100%;height:8px;border-radius:5px;background:#2a3a4d;overflow:hidden}
  .window i{position:absolute;left:0;top:0;bottom:0;background:linear-gradient(90deg,#8a93a1,#b9c0ca);
     border-radius:5px;transition:width .6s ease}
  .pct{color:var(--muted);font-size:13px;min-width:62px;text-align:right;font-variant-numeric:tabular-nums}
  .btns{display:flex;gap:7px}
  h2>span:first-child{white-space:nowrap}
  button{font:inherit;color:var(--text);background:var(--card2);border:1px solid var(--line);
     border-radius:14px;cursor:pointer;transition:transform .08s ease,background .2s,border-color .2s}
  button:active{transform:scale(.94)}
  .round{width:48px;height:48px;display:grid;place-items:center;padding:0}
  .round svg{width:22px;height:22px}
  .round.stop svg{width:16px;height:16px}
  .round.flash{background:var(--accent);border-color:var(--accent);color:#1a1307}
  .switch{display:flex;align-items:center;justify-content:space-between;gap:12px;cursor:pointer;user-select:none}
  .switch .ico{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;background:var(--card2);
     color:var(--muted);flex:none;transition:all .25s}
  .switch .ico svg{width:22px;height:22px}
  .switch.on .ico{background:rgba(242,180,90,.16);color:var(--on);box-shadow:0 0 18px rgba(242,180,90,.25)}
  .switch .left{display:flex;align-items:center;gap:12px;min-width:0}
  .switch .state{color:var(--muted);font-size:13px}
  .switch.on .state{color:var(--accent2)}
  .toggle{width:50px;height:30px;border-radius:15px;background:#3a3f4a;position:relative;flex:none;transition:background .25s}
  .toggle::after{content:"";position:absolute;top:3px;left:3px;width:24px;height:24px;border-radius:50%;
     background:#fff;transition:transform .25s}
  .switch.on .toggle{background:var(--on)}
  .switch.on .toggle::after{transform:translateX(20px)}
  .switch.busy{opacity:.6}
  .all{display:flex;gap:8px}
  .pill{font-size:13px;padding:7px 12px;white-space:nowrap;border-radius:999px;text-transform:none;letter-spacing:0;color:var(--text)}
  .pill.armed{background:var(--accent);border-color:var(--accent);color:#1a1307}
  .toast{position:fixed;left:50%;bottom:calc(env(safe-area-inset-bottom) + 18px);transform:translate(-50%,30px);
     background:#2b2f38;border:1px solid var(--line);padding:10px 16px;border-radius:12px;font-size:14px;
     opacity:0;transition:all .25s;pointer-events:none;max-width:90vw}
  .toast.show{opacity:1;transform:translate(-50%,0)}
  .toast.err{border-color:var(--err);color:#ffd0d0}
  .hint{color:var(--muted);font-size:12px;margin-top:22px;text-align:center}
  .loading{color:var(--muted);padding:30px;text-align:center}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>Zuhause</h1>
      <div class="sub" id="greet">Rollläden und Licht</div>
    </div>
    <div class="status"><span class="dot" id="dot"></span><span id="stat">verbinde …</span></div>
  </header>

  <h2><span>Rollläden</span>
    <span class="all">
      <button class="pill" data-all="up">Alle hoch</button>
      <button class="pill" data-all="down">Alle runter</button>
    </span>
  </h2>
  <div class="grid" id="shutters"><div class="loading">Lade Geräte …</div></div>

  <h2><span>Licht &amp; Steckdosen</span></h2>
  <div class="grid switches" id="switches"></div>

  <div class="hint">„Alle“ braucht zwei Tipps und betrifft nur die Rollläden, nicht die Markise. Die Position kommt von der Box ein paar Sekunden verzögert.<span id="rest"></span></div>
</div>
<div class="toast" id="toast"></div>

<script>
const ICON = {
  up:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M6 15l6-6 6 6"/></svg>',
  down:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>',
  stop:'<svg viewBox="0 0 24 24" fill="currentColor"><rect x="5" y="5" width="14" height="14" rx="3"/></svg>',
  bulb:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/></svg>',
  plug:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3v5M15 3v5"/><path d="M6 8h12v3a6 6 0 0 1-12 0z"/><path d="M12 17v4"/></svg>'
};
const ROOM = {LivingRoom:'Wohnzimmer', Kitchen:'Küche', BedRoom:'Schlafzimmer', Bedroom:'Schlafzimmer', Office:'Büro', Garden:'Garten', Outside:'Außen'};
// Geraete, deren Name eines dieser Woerter enthaelt, sind von "Alle hoch/runter" ausgenommen (klein schreiben).
const NICHT_IN_ALLE = ['markise'];

const $ = s => document.querySelector(s);
let devices = [], busy = new Set(), timer;

const h = new Date().getHours();
$('#greet').textContent = h<11?'Guten Morgen':h<18?'Guten Tag':'Guten Abend';

function toast(msg, err){
  const t=$('#toast'); t.textContent=msg; t.className='toast show'+(err?' err':'');
  clearTimeout(t._h); t._h=setTimeout(()=>t.className='toast',2200);
}
function setStatus(ok, txt){ $('#dot').className='dot '+(ok?'ok':'err'); $('#stat').textContent=txt; }
function esc(s){ return String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }

async function api(path){
  const r = await fetch(path,{cache:'no-store'});
  // Nur mit Code-Login (Schritt 8): Anmeldung abgelaufen, neu laden fuehrt zur Anmeldeseite.
  if(r.status===401 && !r.headers.get('WWW-Authenticate')) location.reload();
  if(!r.ok) throw new Error('HTTP '+r.status);
  const t = await r.text();
  try{ return JSON.parse(t); }catch(_){ return t; }
}

async function load(){
  try{
    devices = await api('/list');
    render();
    const t=new Date();
    setStatus(true,'verbunden · '+t.toLocaleTimeString('de-DE',{hour:'2-digit',minute:'2-digit'}));
  }catch(e){ setStatus(false,'keine Verbindung'); }
}

const art = d => String(d.kind ?? '').toLowerCase();
const inAlle = d => art(d)==='rollingshutter' && !NICHT_IN_ALLE.some(w=>String(d.name ?? '').toLowerCase().includes(w));

function pos(d){ return d.devices?.position?.currentValue ?? null; }

function render(){
  const sh = devices.filter(d=>art(d)==='rollingshutter');
  const sw = devices.filter(d=>art(d)==='switchactuator');
  const rest = devices.length - sh.length - sw.length;
  $('#rest').textContent = rest ? ` Hier nicht angezeigte Geräte: ${rest}.` : '';
  $('#shutters').innerHTML = sh.map(d=>{
    const p = pos(d);
    const pctTxt = p===null ? '' : (p<=0 ? 'offen' : p>=100 ? 'zu' : p+' % zu');
    return `<div class="card shutter" data-id="${d.id}">
      <div>
        <div class="name">${esc(d.name)}</div>
        <div class="room">${esc(ROOM[d.room]||d.room)}</div>
        ${p===null?'':`<div class="pos"><div class="window"><i style="width:${Math.max(0,Math.min(100,p))}%"></i></div><span class="pct">${pctTxt}</span></div>`}
      </div>
      <div class="btns">
        <button class="round" data-cmd="up" aria-label="hoch">${ICON.up}</button>
        <button class="round stop" data-cmd="stop" aria-label="stopp">${ICON.stop}</button>
        <button class="round" data-cmd="down" aria-label="runter">${ICON.down}</button>
      </div>
    </div>`;
  }).join('') || '<div class="loading">Keine Rollläden gefunden</div>';

  $('#switches').innerHTML = sw.map(d=>{
    const on = d.state==='On';
    const icon = /steckdose/i.test(d.name) ? ICON.plug : ICON.bulb;
    return `<div class="card switch ${on?'on':''} ${busy.has(d.id)?'busy':''}" data-id="${d.id}" role="switch" aria-checked="${on}">
      <div class="left"><div class="ico">${icon}</div>
        <div><div class="name">${esc(d.name)}</div><div class="state">${on?'an':'aus'}</div></div></div>
      <div class="toggle"></div>
    </div>`;
  }).join('');
}

async function shutter(id, cmd, btn){
  if(btn){ btn.classList.add('flash'); setTimeout(()=>btn.classList.remove('flash'),450); }
  try{
    await api(`/set/${id}/rollingShutter/${cmd}`);
    const n = devices.find(d=>d.id==id)?.name || '';
    toast(`${n}: ${{up:'fährt hoch',down:'fährt runter',stop:'gestoppt'}[cmd]}`);
    if(navigator.vibrate) navigator.vibrate(15);
    setTimeout(load,4000); setTimeout(load,15000);
  }catch(e){ toast('Hat nicht geklappt ('+e.message+')',true); }
}

async function toggle(id){
  const d = devices.find(x=>x.id==id); if(!d || busy.has(id)) return;
  const want = d.state==='On' ? 'off' : 'on';
  busy.add(id); d.state = want==='on'?'On':'Off'; render();
  try{
    await api(`/set/${id}/${want}`);
    toast(`${d.name} ${want==='on'?'an':'aus'}`);
  }catch(e){
    d.state = want==='on'?'Off':'On';
    toast('Hat nicht geklappt ('+e.message+')',true);
  }
  busy.delete(id); render(); setTimeout(load,3000);
}

document.addEventListener('click', e=>{
  const b = e.target.closest('button[data-cmd]');
  if(b){ shutter(b.closest('.shutter').dataset.id, b.dataset.cmd, b); return; }
  const a = e.target.closest('button[data-all]');
  if(a){
    if(!a.classList.contains('armed')){
      document.querySelectorAll('[data-all]').forEach(x=>x.classList.remove('armed'));
      a.classList.add('armed'); a._t=a.textContent; a.textContent='Sicher? Nochmal';
      clearTimeout(a._h); a._h=setTimeout(()=>{a.classList.remove('armed');a.textContent=a._t;},3000);
      return;
    }
    clearTimeout(a._h); a.classList.remove('armed'); a.textContent=a._t;
    const cmd=a.dataset.all;
    devices.filter(inAlle).forEach((d,i)=>setTimeout(()=>api(`/set/${d.id}/rollingShutter/${cmd}`).catch(()=>{}),i*400));
    toast(cmd==='up'?'Alle fahren hoch':'Alle fahren runter');
    setTimeout(load,5000); setTimeout(load,20000);
    return;
  }
  const s = e.target.closest('.switch');
  if(s) toggle(Number(s.dataset.id));
});

load();
timer = setInterval(load, 10000);
document.addEventListener('visibilitychange', ()=>{ if(!document.hidden) load(); });
</script>
</body>
</html>
```

## vorlagen/alexa/lambda_function.py

```python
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
```

## vorlagen/code-login/Caddyfile

```text
# Ersetzt das Caddyfile aus Schritt 4, sobald der Code-Login (Schritt 8) eingeschaltet wird.
{$ADRESSE} {
	header {
		X-Content-Type-Options "nosniff"
		X-Frame-Options "SAMEORIGIN"
		Referrer-Policy "strict-origin-when-cross-origin"
	}

	# Alexa-Zugang, nur wenn die Datei aus Schritt 6 vorhanden ist.
	import /etc/caddy/extra/*.caddy

	# Anmeldung: zuerst das Passwort hier, danach der Code beim Dienst code-login.
	@anmelden path /anmelden /anmelden/*
	handle @anmelden {
		basic_auth {
			{$SEITE_BENUTZER} {$SEITE_HASH}
		}
		reverse_proxy code-login:8080 {
			header_up -Authorization
		}
	}

	# Alles andere: Bedienseite und Bridge, nur fuer angemeldete Geraete.
	handle {
		forward_auth code-login:8080 {
			uri /pruefen
			header_up -Authorization
		}
		@api path /list /get/* /set/*
		handle @api {
			reverse_proxy bridge:5001
		}
		handle {
			reverse_proxy web:80
		}
	}
}
```

## vorlagen/code-login/compose.override.yml

```yaml
# Nur fuer Schritt 8 (Code-Login). Liegt die Datei neben der compose.yml, laedt Docker sie von selbst mit.
# Kein Port nach aussen: Der Dienst ist nur fuer den Webserver im selben Paket erreichbar.
services:
  code-login:
    image: python:3.13-alpine
    restart: unless-stopped
    user: "10001:10001"
    read_only: true
    cap_drop: [ALL]
    security_opt: ["no-new-privileges:true"]
    mem_limit: 128m
    environment:
      PYTHONDONTWRITEBYTECODE: "1"
      URSPRUNG: https://${ADRESSE}
      SMTP_HOST: ${CODE_SMTP_HOST:-}
      SMTP_PORT: ${CODE_SMTP_PORT:-587}
      SMTP_BENUTZER: ${CODE_SMTP_BENUTZER:-}
      ABSENDER: ${CODE_ABSENDER:-}
      EMPFAENGER: ${CODE_EMPFAENGER:-}
    command: ["python", "-I", "/app/app.py", "start"]
    volumes:
      - ./code-login/app.py:/app/app.py:ro
      - ./code-login/daten:/daten
      - ./code-login/geheim:/geheim:ro
```

## vorlagen/code-login/versand-eintragen.sh

```bash
#!/bin/bash
# Traegt das Passwort fuer den Mailversand ein und schickt eine Testmail. Die Eingabe bleibt unsichtbar.
set -u
cd "$(dirname "$0")/.." || exit 1
read -r -s -p "Passwort oder Token fuer den Mailversand einfuegen und Enter druecken: " P; echo
P="${P%$'\r'}"
[ -n "$P" ] || { echo "Das war leer, nichts geaendert."; exit 1; }
umask 027
printf '%s' "$P" > code-login/geheim/smtp-passwort.neu && unset P
chown root:10001 code-login/geheim/smtp-passwort.neu && chmod 640 code-login/geheim/smtp-passwort.neu || exit 1
mv code-login/geheim/smtp-passwort.neu code-login/geheim/smtp-passwort
echo "Gespeichert. Jetzt geht eine Testmail raus."
docker compose exec -T code-login python -I /app/app.py testmail
```

Das Programm `vorlagen/code-login/app.py` (Schritt 8) steht wegen seiner Länge nicht hier. Es wird in Schritt 8.2 aus dem geklonten Ordner kopiert und liegt unter https://github.com/clever-buddies/smartfriends-anleitung/blob/HEAD/vorlagen/code-login/app.py

ENDE DER ANLEITUNG
