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
Nimm die Vorlage [wg0.conf](../vorlagen/wg0.conf) und übertrage `PrivateKey`, `Address`, `PublicKey`, `PresharedKey` und `Endpoint` aus deiner `wg_config.conf` selbst. Ersetze `<BOX-IP>` überall. Die DNS-Zeile aus der FRITZ!Box-Datei lässt du weg.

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
