"""Tests ohne echten Mailversand. Aufruf in diesem Ordner: python -m unittest test_app (unter Windows vorher: pip install tzdata)"""
import http.client, os, re, tempfile, threading, unittest, urllib.parse, pathlib, sqlite3
U = "https://zuhause.test"
os.environ.update(URSPRUNG=U, SMTP_HOST="x", ABSENDER="a@zuhause.test", EMPFAENGER="b@zuhause.test", DATEN=tempfile.mkdtemp())
import app

class Browser:
    def __init__(s, port, ua="iPhone"): s.port, s.ua, s.k = port, ua, {}
    def geh(s, m, p, daten=None, kopf=None):
        c = http.client.HTTPConnection("127.0.0.1", s.port, timeout=10)
        h = {"User-Agent": s.ua, "Cookie": "; ".join(f"{a}={b}" for a, b in s.k.items())}
        if m == "POST": h.update({"Origin": U, "Content-Type": "application/x-www-form-urlencoded"})
        h.update(kopf or {}); h = {a: b for a, b in h.items() if b is not None}
        c.request(m, p, urllib.parse.urlencode(daten or {}) if m == "POST" else None, h)
        r = c.getresponse(); t = r.read().decode(); s.roh = r.headers.get_all("Set-Cookie") or []
        for x in s.roh:
            n, w = x.split(";")[0].split("=", 1)
            if "Max-Age=0" in x: s.k.pop(n, None)
            else: s.k[n] = w
        c.close(); return r.status, t, r.headers
    def pruef(s, uri="/", m="GET"): return s.geh("GET", "/pruefen", kopf={"X-Forwarded-Uri": uri, "X-Forwarded-Method": m})

class T(unittest.TestCase):
    def setUp(s):
        s.d = tempfile.mkdtemp(); app.DATEN = pathlib.Path(s.d); app.einrichten()
        s.zeit = 1_800_000_000; app.jetzt = lambda: s.zeit
        s.mails = []; s.kaputt = False
        def senden(b, t, h=None):
            if s.kaputt: raise OSError("weg")
            s.mails.append((b, t, h))
        app.mail_senden = senden; app.melde = lambda t: s.log.append(t); s.log = []
        s.srv = app.server(("127.0.0.1", 0)); s.port = s.srv.server_address[1]
        threading.Thread(target=s.srv.serve_forever, daemon=True).start(); s.b = Browser(s.port)
    def tearDown(s): s.srv.shutdown(); s.srv.server_close()
    def code(s): return s.mails[-1][0][:6]
    def falsch(s): return f"{(int(s.code())+1)%10**6:06d}"
    def hol(s, b=None): r = (b or s.b).geh("POST", "/anmelden/code"); s.assertEqual(r[0], 303); return s.code()
    def rein(s, b=None, **f):
        b = b or s.b; c = s.hol(b); r = b.geh("POST", "/anmelden/pruefen", {"code": c, **f}); s.assertEqual(r[0], 303); return r

    def test_ohne_anmeldung(s):
        st, _, h = s.b.pruef("/"); s.assertEqual((st, h["Location"]), (302, "/anmelden"))
        for u in ("/list", "/LIST", "/get/1", "/set/1/on", "/set/1/on?x=1"):
            st, _, h = s.b.pruef(u); s.assertEqual(st, 401, u); s.assertIsNone(h["WWW-Authenticate"])
        s.assertEqual(s.b.pruef("/", "POST")[0], 401)
    def test_get_schickt_keine_mail(s):
        for p in ("/anmelden", "/anmelden/code", "/anmelden/pruefen"): s.b.geh("GET", p)
        s.assertEqual(s.mails, [])
    def test_ablauf_30_tage(s):
        _, _, h = s.rein(vertraut="1"); s.assertEqual(h["Location"], "/")
        ck = [x for x in s.b.roh if x.startswith("__Host-zuhause=")][0]
        for t in ("Secure", "HttpOnly", "SameSite=Strict", "Path=/", "Max-Age=2592000"): s.assertIn(t, ck)
        s.assertEqual(s.b.pruef("/set/1/on")[0], 200)
        s.zeit += 30*86400-5; s.assertEqual(s.b.pruef()[0], 200)
        s.zeit += 10; s.assertEqual(s.b.pruef()[0], 302)
    def test_ohne_haken_12_stunden(s):
        s.rein(); s.assertNotIn("Max-Age=2592000", "".join(s.b.roh)); s.zeit += 12*3600+1; s.assertEqual(s.b.pruef("/list")[0], 401)
    def test_neu_laden_zeigt_codefeld(s):
        s.hol(); st, t, _ = s.b.geh("GET", "/anmelden"); s.assertIn('inputmode="numeric"', t); s.assertEqual(len(s.mails), 1)
    def test_falsch_und_sperre(s):
        c = s.hol()
        for i in range(5):
            st, t, _ = s.b.geh("POST", "/anmelden/pruefen", {"code": s.falsch()}); s.assertEqual(st, 403)
        s.assertEqual(s.b.geh("POST", "/anmelden/pruefen", {"code": c})[0], 403)
    def test_abgelaufen(s):
        c = s.hol(); s.zeit += 601; s.assertEqual(s.b.geh("POST", "/anmelden/pruefen", {"code": c})[0], 403)
    def test_nur_einmal(s):
        c = s.hol(); alt = dict(s.b.k); s.b.geh("POST", "/anmelden/pruefen", {"code": c}); s.b.k = alt
        s.assertEqual(s.b.geh("POST", "/anmelden/pruefen", {"code": c})[0], 403)
    def test_anderer_browser(s):
        c = s.hol(); z = Browser(s.port); s.assertEqual(z.geh("POST", "/anmelden/pruefen", {"code": c})[0], 403)
    def test_gleichzeitig(s):
        c = s.hol(); k = dict(s.b.k); erg = []; start = threading.Barrier(12)
        def los():
            z = Browser(s.port); z.k = dict(k); start.wait(); erg.append(z.geh("POST", "/anmelden/pruefen", {"code": c})[0])
        th = [threading.Thread(target=los) for _ in range(12)]; [x.start() for x in th]; [x.join() for x in th]
        s.assertEqual((erg.count(303), erg.count(403)), (1, 11))
    def test_neuer_code_ersetzt(s):
        alt = s.hol(); neu = s.hol()
        if alt != neu: s.assertEqual(s.b.geh("POST", "/anmelden/pruefen", {"code": alt})[0], 403)
        s.assertEqual(s.b.geh("POST", "/anmelden/pruefen", {"code": neu[:3]+" "+neu[3:]})[0], 303)
    def test_mailgrenzen(s):
        for _ in range(5): s.hol()
        s.assertEqual(s.b.geh("POST", "/anmelden/code")[0], 429); s.assertEqual(len(s.mails), 5)
        for _ in range(3):
            s.zeit += 901
            for _ in range(5): s.hol()
        s.zeit += 901; s.assertEqual(s.b.geh("POST", "/anmelden/code")[0], 429); s.zeit += 86400; s.hol()
    def test_sperre_trifft_angemeldete_nicht(s):
        s.rein(vertraut="1"); z = Browser(s.port)
        for _ in range(6): z.geh("POST", "/anmelden/code")
        s.assertEqual(s.b.pruef()[0], 200)
    def test_fremde_seite(s):
        for h in ({"Origin": "https://boese.test"}, {"Origin": "null"}, {"Origin": None}, {"Origin": None, "Sec-Fetch-Site": "cross-site"}):
            s.assertEqual(s.b.geh("POST", "/anmelden/code", kopf=h)[0], 403)
        s.assertEqual(s.mails, [])
    def test_notfall_ohne_mail(s):
        cs = app.notfallcodes_erzeugen(); s.assertEqual(len(set(cs)), 8); s.kaputt = True
        st, t, _ = s.b.geh("POST", "/anmelden/code"); s.assertEqual(st, 502); s.assertIn("details open", t)
        s.assertEqual(s.b.geh("POST", "/anmelden/notfall", {"code": cs[0].lower().replace("-", " ")})[0], 303); s.assertEqual(s.b.pruef()[0], 200)
        z = Browser(s.port); s.assertEqual(z.geh("POST", "/anmelden/notfall", {"code": cs[0]})[0], 403)
        app.notfallcodes_erzeugen(); s.assertEqual(z.geh("POST", "/anmelden/notfall", {"code": cs[1]})[0], 403)
    def test_notfall_leer_und_grenze(s):
        cs = app.notfallcodes_erzeugen(); s.assertEqual(s.b.geh("POST", "/anmelden/notfall", {"code": "-"})[0], 403)
        for _ in range(9): s.b.geh("POST", "/anmelden/notfall", {"code": "AAAA"})
        s.assertEqual(s.b.geh("POST", "/anmelden/notfall", {"code": cs[0]})[0], 403)
        s.zeit += 901; s.assertEqual(s.b.geh("POST", "/anmelden/notfall", {"code": cs[0]})[0], 303)
    def test_neustart(s):
        s.rein(vertraut="1"); s.srv.shutdown(); s.srv.server_close(); app.einrichten()
        s.srv = app.server(("127.0.0.1", 0)); threading.Thread(target=s.srv.serve_forever, daemon=True).start()
        s.b.port = s.srv.server_address[1]; s.assertEqual(s.b.pruef()[0], 200)
    def test_abmelden(s):
        s.rein(vertraut="1"); z = Browser(s.port, "Windows"); s.rein(z, vertraut="1"); k = dict(s.b.k)
        s.b.geh("POST", "/anmelden/abmelden"); s.b.k = k; s.assertEqual(s.b.pruef()[0], 302); s.assertEqual(z.pruef()[0], 200)
        z.geh("POST", "/anmelden/alle-abmelden"); s.assertEqual(z.pruef()[0], 302)
    def test_fremder_kann_nicht_alle_abmelden(s):
        s.rein(vertraut="1"); Browser(s.port).geh("POST", "/anmelden/alle-abmelden"); s.assertEqual(s.b.pruef()[0], 200)
    def test_nichts_im_klartext(s):
        cs = app.notfallcodes_erzeugen(); c = s.hol(); s.b.geh("POST", "/anmelden/pruefen", {"code": s.falsch()}); s.b.geh("POST", "/anmelden/pruefen", {"code": c})
        roh = b"".join(p.read_bytes() for p in pathlib.Path(s.d).glob("*.sqlite*"))
        for g in (s.b.k["__Host-zuhause"], cs[0], cs[0].replace("-", "")): s.assertNotIn(g.encode(), roh)
        s.assertFalse([x for x in s.log if c in x or s.b.k["__Host-zuhause"] in x])
    def test_muell(s):
        s.assertEqual(s.b.geh("POST", "/anmelden/pruefen", {"code": "x"*3000})[0], 413)
        s.b.k["__Host-zuhause"] = "' OR 1=1 --"; s.assertEqual(s.b.pruef()[0], 302)
        s.assertEqual(s.b.geh("POST", "/anmelden/pruefen", {"code": "²³١٢٣٤"})[0], 403)
        s.assertEqual(s.b.geh("GET", "/etc")[0], 404)

if __name__ == "__main__": unittest.main()
