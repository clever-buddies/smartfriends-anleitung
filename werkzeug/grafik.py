"""Zeichnet grafik/uebersicht.svg im Stil einer Montageanleitung. Aufruf im Hauptordner: python werkzeug/grafik.py
Die Bilder der Bedienseite (grafik/bedienseite-*.png) zeigen vorlagen/web/index.html mit Beispielgeraeten."""
import base64
import pathlib

GRAFIK = pathlib.Path(__file__).resolve().parent.parent / "grafik"

ROT = "#d43a1a"
o = []
a = o.append


def linie(x1, y1, x2, y2, extra=""):
    a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {extra}/>')


def rahmen(x, y, b, h, extra=""):
    a(f'<rect x="{x}" y="{y}" width="{b}" height="{h}" {extra}/>')


def text(x, y, t, g=24, extra=""):
    a(f'<text x="{x}" y="{y}" font-size="{g}" {extra}>{t}</text>')


def ziffer(x, y, n):
    a(f'<circle cx="{x}" cy="{y}" r="19" fill="#111"/>')
    text(x, y + 9, n, 25, 'text-anchor="middle" style="fill:#fff" font-weight="700"')


a('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1950" width="1600" height="1950" role="img" '
  'aria-label="Handy und Echo erreichen über Server und Tunnel die Smart Friends Box, diese schaltet per Funk. Darunter die Bedienseite auf Handy und Tablet">')
a('<style>text{font-family:Bahnschrift,"DIN Alternate",Arial,sans-serif;fill:#111;stroke:none}</style>')
a('<rect width="1600" height="1950" fill="#fff"/>')
a('<g fill="none" stroke="#111" stroke-width="3.5" stroke-linejoin="miter">')
text(70, 84, "Smart Friends Box ohne Hersteller-Cloud", 46, 'font-weight="700"')
text(70, 122, "So kommt der Befehl vom Handy zum Rollladen", 27)

# Boden
linie(40, 640, 1560, 640, 'stroke-width="5"')
for x in range(50, 1560, 22):
    linie(x + 12, 643, x, 657, 'stroke-width="1.5"')
# Tunnel, woertlich genommen
T = "M557 642 V745 H1010 V642"
a(f'<path d="{T}" stroke-width="54"/><path d="{T}" stroke="#fff" stroke-width="47"/>')

# Haus im Schnitt
a('<path d="M110 640 V330 M620 330 V640" stroke-width="9"/>')
a('<path d="M70 345 L365 185 L660 345" stroke-width="9"/>')
linie(110, 330, 620, 330)
# Fenster mit Rollladen
rahmen(160, 385, 140, 170)
linie(230, 480, 230, 555)
rahmen(152, 370, 156, 18, 'fill="#111"')
for y in range(388, 480, 11):
    rahmen(163, y, 134, 11, 'fill="#fff" stroke-width="2"')
linie(150, 558, 310, 558, 'stroke-width="6"')
# Lampe
linie(385, 330, 385, 385)
a('<path d="M355 420 L370 385 H400 L415 420 Z"/><path d="M375 421 a10 10 0 0 0 20 0"/>')
# Tisch, Box, Router
linie(425, 570, 600, 570, 'stroke-width="6"')
linie(440, 572, 440, 638)
linie(588, 572, 588, 638)
rahmen(446, 532, 66, 36, 'fill="#fff"')
a('<circle cx="458" cy="550" r="3" fill="#111"/>')
rahmen(530, 546, 56, 22, 'fill="#fff"')
linie(538, 546, 534, 518)
linie(578, 546, 582, 518)
# Markise
a('<path d="M624 392 L760 446 V466 l-11 8 l-11 -8 l-11 8 l-11 -8 l-11 8 l-11 -8 l-11 8 l-11 -8 l-11 8 l-11 -8 L624 466 Z" fill="#fff" stroke="none"/>')
a('<path d="M624 392 L760 446 L760 462 L624 408 Z" fill="#fff"/>')
for i in range(1, 6):
    x = 624 + i * 23
    linie(x, 392 + i * 9.1, x, 408 + i * 9.1)
a('<path d="M624 480 L752 452" stroke-width="2.5"/>')

# Server
rahmen(905, 430, 210, 208, 'fill="#fff" stroke-width="5"')
linie(905, 500, 1115, 500)
linie(905, 570, 1115, 570)
for y in (465, 535):
    a(f'<circle cx="1095" cy="{y}" r="4" fill="#111"/>')
for x in range(925, 1100, 12):
    linie(x, 588, x, 622, 'stroke-width="2"')

# Handy und Echo
rahmen(1370, 372, 92, 172, 'rx="9" fill="#fff" stroke-width="5"')
for y in (400, 434, 468):
    linie(1386, y + 9, 1412, y + 9, 'stroke-width="3"')
    a(f'<path d="M1424 {y+12} l6 -8 l6 8 M1441 {y+5} l6 8 l6 -8" stroke-width="2.5"/>')
linie(1404, 526, 1428, 526)
a('<path d="M1372 638 V600 a44 13 0 0 1 88 0 V638" fill="#fff" stroke-width="5"/>')
a('<ellipse cx="1416" cy="600" rx="44" ry="13" fill="#fff"/>')

# Alte Cloud
a('<g stroke="#8a8a8a" stroke-dasharray="9 8"><path d="M925 300 h170 a34 34 0 0 0 6 -67 a50 50 0 0 0 -92 -26 a40 40 0 0 0 -66 24 a35 35 0 0 0 -18 69 Z"/>'
  '<path d="M560 285 C660 205 760 225 850 250"/></g>')
a('<path d="M925 190 L1095 315 M1095 190 L925 315" stroke-width="5"/>')
text(1155, 245, "Hersteller-Cloud", 24)
text(1155, 275, "abgeschaltet", 24)

# Weg des Befehls
a(f'<g stroke="{ROT}" stroke-width="6">')
a('<path d="M1368 465 H1117"/><path d="M1370 612 H1240 V535 H1117"/>')
a('<path d="M1010 640 V745 H557 V570"/><path d="M530 557 H514"/>')
a(f'<path d="M1134 455 L1117 465 L1134 475 M1134 525 L1117 535 L1134 545 M790 733 L770 745 L790 757" stroke-width="5"/>')
a('<g stroke-dasharray="3 9" stroke-linecap="round" stroke-width="4.5"><path d="M452 530 L312 470"/><path d="M468 530 L408 432"/><path d="M500 530 L618 470"/></g></g>')

# Beschriftung
ziffer(478, 604, "1"); text(505, 612, "Box", 24)
ziffer(690, 800, "2"); text(720, 809, "Tunnel ins Heimnetz", 24)
text(925, 474, "Bedienseite", 25); text(925, 544, "Bridge", 25)
ziffer(880, 535, "3"); ziffer(880, 465, "4")
ziffer(230, 604, "5"); text(257, 612, "testen", 24)
ziffer(1489, 612, "6")
text(905, 415, "Server im Internet", 24)
text(1180, 447, "mit Passwort", 22)
text(1252, 598, "über Amazon", 19)
text(1370, 357, "Handy", 24); text(1515, 620, "Alexa", 24)
text(160, 358, "Rollladen", 22); text(425, 415, "Licht", 22)
text(645, 372, "Markise", 22)
text(330, 526, "Funk", 20, f'style="fill:{ROT}"')
# Bedienseite auf Handy und Tablet
def geraet(x, y, b, h, name, rand, radius):
    bild = base64.b64encode((GRAFIK / f"bedienseite-{name}.png").read_bytes()).decode()
    rahmen(x, y, b + 2 * rand, h + 2 * rand, f'rx="{radius}" fill="#fff" stroke-width="5"')
    a(f'<clipPath id="{name}"><rect x="{x + rand}" y="{y + rand}" width="{b}" height="{h}" rx="{radius - rand}"/></clipPath>')
    a(f'<image x="{x + rand}" y="{y + rand}" width="{b}" height="{h}" clip-path="url(#{name})" href="data:image/png;base64,{bild}"/>')


ziffer(89, 895, "4")
text(122, 906, "So sieht deine Bedienseite aus", 34, 'font-weight="700"')
text(70, 962, "Handy", 24); text(530, 962, "Tablet und PC", 24)
geraet(70, 980, 390, 776, "handy", 16, 38)
geraet(530, 980, 980, 776, "tablet", 16, 32)
text(530, 1828, "Dieselbe Seite im Browser, zu Hause und unterwegs. Gezeigt sind Beispielgeräte.", 24)
text(530, 1866, "Die Smart-Friends-App läuft zu Hause parallel weiter.", 24, 'font-weight="700"')
text(70, 1922, "Die Ziffern entsprechen den Schritten der Anleitung. Gezeichnet ist Weg A, der Server im Internet.", 21)
a('</g></svg>')
ziel = GRAFIK / "uebersicht.svg"
ziel.write_text("\n".join(o) + "\n", encoding="utf-8", newline="\n")
