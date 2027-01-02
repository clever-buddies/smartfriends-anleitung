# Smart Friends Box weiter nutzen: von unterwegs, im Browser und mit Alexa

Der Anbieter der Smart-Friends-Cloud ist insolvent, der Fernzugriff der App ist weg. Die Box selbst arbeitet im Heimnetz weiter. Diese Anleitung zeigt, wie du sie wieder von überall bedienst, ohne neue Geräte zu kaufen.

**Am Ende hast du**
- eine eigene Bedienseite für Handy und PC, mit Passwort geschützt,
- beides parallel: Die Smart-Friends-App funktioniert zu Hause weiter wie bisher, die Bedienseite auch von unterwegs. Dafür bekommt die Bridge einen eigenen Benutzer (Schritt 1.3),
- auf Wunsch Sprachsteuerung: „Alexa, schließe Rollladen Küche“,
- auf Wunsch einen Wetterwächter für die Markise, der dich per Telegram vor Wind, Gewitter und Regen warnt,
- auf Wunsch doppelten Schutz: Zum Passwort kommt ein sechsstelliger Code per Mail,
- keinen Herstellerdienst mehr dazwischen.

![Handy und Echo erreichen den Server im Internet. Von dort führt ein Tunnel ins Heimnetz zur Smart Friends Box, die Rollladen und Licht per Funk schaltet.](grafik/uebersicht.png)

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

1. Öffne die [Gesamtdatei](ANLEITUNG-KOMPLETT.md). Sie enthält alle Schritte und Vorlagen und endet mit der Zeile „ENDE DER ANLEITUNG“. Fehlt diese Zeile, öffne zusätzlich die einzelnen Dateien unter „Die Schritte“ und „Vorlagen“. Kannst du sie nicht öffnen, sag das offen und empfiehl eine KI, die Links öffnen kann. Rate den Inhalt nicht.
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

1. [Box vorbereiten](schritte/1-box-vorbereiten.md): feste Adresse, eigener Benutzer
2. [Verbindung zur Box](schritte/2-verbindung.md): Weg A, B oder C
3. [Bridge starten](schritte/3-bridge.md): übersetzt zwischen Box und Webadressen
4. [Bedienseite mit Passwort](schritte/4-bedienseite.md)
5. [Testen](schritte/5-testen.md): zuerst ein Schalter, dann ein Rollladen
6. [Alexa](schritte/6-alexa.md) (wahlweise)
7. [Wetterwächter](schritte/7-wetterwaechter.md) (Erweiterung, wahlweise): warnt per Telegram vor Wind, Gewitter und Regen, umgesetzt mit n8n
8. [Anmeldung mit Code per Mail](schritte/8-code-login.md) (Erweiterung, wahlweise, nur Weg A): schützt die Bedienseite doppelt

Dazu die [Fehlerhilfe](schritte/fehlerhilfe.md) und alle [Vorlagen](vorlagen/).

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

Die Anleitung und die Vorlagen stehen unter der [MIT-Lizenz](LICENSE). Du darfst sie nutzen, ändern und weitergeben, solange der Lizenztext dabeibleibt.

## Wem wir das verdanken

Das Herzstück ist die [SmartFriends Bridge von GimpArm](https://github.com/GimpArm/smartfriends-bridge) (Lizenz GPL-3.0). Sie wird hier nur verlinkt und von dir selbst heruntergeladen. Vom selben Autor gibt es [schellenberg_usb](https://github.com/GimpArm/schellenberg_usb): Das steuert Schellenberg-Rollläden über einen USB-Funkstick und Home Assistant ganz ohne Box, falls deine einmal ausfällt.

Dies ist ein privates Projekt ohne Verbindung zu den genannten Marken.
