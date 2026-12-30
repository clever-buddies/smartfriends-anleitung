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
