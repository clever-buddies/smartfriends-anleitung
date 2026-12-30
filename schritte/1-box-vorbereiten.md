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
