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
