"""Tests ohne Netz und ohne echtes Schalten, mit eigenen Beispielgeraeten: python -m unittest test_lambda"""
import os
import unittest
import urllib.error

import lambda_function as l


def bitte(ns, name, gid=None, token="gut", instance=None, **payload):
    kopf = {"namespace": ns, "name": name, "messageId": "1", "payloadVersion": "3", "correlationToken": "ct"}
    if instance:
        kopf["instance"] = instance
    d = {"header": kopf, "payload": payload}
    scope = {"type": "BearerToken", "token": token}
    if gid is None:
        d["payload"] = {"scope": scope}
    else:
        d["endpoint"] = {"endpointId": gid, "scope": scope}
    return l.lambda_handler({"directive": d}, None)


class T(unittest.TestCase):
    def setUp(self):
        os.environ.update(BASIS_URL="https://x/alexa", ALEXA_SCHLUESSEL="s", ERLAUBTER_NUTZER="ich")
        l.GERAETE = {"1": ("Rollladen Links", "rollladen"), "2": ("Rollladen Rechts", "rollladen"),
                     "3": ("Lampe", "licht"), "4": ("Zigbee-Lampe", "licht")}
        l.MESSPUNKTE = {"2": [(0, 0), (50, 80), (100, 100)]}
        l._geprueft.clear()
        self.gesendet, self.kaputt = [], False

        def holen(url, kopf, timeout):
            if "amazon" in url:
                return {"user_id": "ich" if kopf["Authorization"] == "bearer gut" else "fremd"}
            if self.kaputt:
                raise urllib.error.URLError("weg")
            if url.endswith("/list"):
                return [{"id": 1, "devices": {"position": {"currentValue": 30}}},
                        {"id": 2, "devices": {"position": {"currentValue": 50}}},
                        {"id": 3, "state": "Off", "devices": {"switchActuator": {"currentValue": "On"}}},
                        {"id": 4, "state": "Off", "devices": {"switchActuator": {"commands": {"Off": 0, "On": 1}}}}]
            self.gesendet.append(url.split("/alexa")[1])
            return True
        l._holen = holen

    def typ(self, r):
        return r["event"]["payload"].get("type")

    def fahre(self, gid, name, **p):
        return bitte("Alexa.RangeController", name, gid, instance=l.INSTANZ, **p)

    def stand(self, gid):
        return bitte("Alexa", "ReportState", gid)["context"]["properties"][0]["value"]

    def test_suche(self):
        self.assertEqual(len(bitte("Alexa.Discovery", "Discover")["event"]["payload"]["endpoints"]), 4)

    def test_fremde_und_offen_abgelehnt(self):
        self.assertEqual(self.typ(bitte("Alexa.PowerController", "TurnOn", "3", token="x")), "INVALID_AUTHORIZATION_CREDENTIAL")
        for wert in ("", "offen"):
            os.environ["ERLAUBTER_NUTZER"] = wert
            self.assertEqual(self.typ(bitte("Alexa.PowerController", "TurnOn", "3")), "INVALID_AUTHORIZATION_CREDENTIAL")
        self.assertEqual(self.gesendet, [])

    def test_schalter(self):
        bitte("Alexa.PowerController", "TurnOn", "3")
        bitte("Alexa.PowerController", "TurnOff", "4")
        self.assertEqual(self.gesendet, ["/set/3/on", "/set/4/off"])

    def test_zustand(self):
        self.assertEqual([self.stand(g) for g in "1234"], [30, 80, "ON", "OFF"])

    def test_rollladen_ohne_abgleich(self):
        for v in (0, 100, 25):
            self.fahre("1", "SetRangeValue", rangeValue=v)
        self.fahre("1", "AdjustRangeValue", rangeValueDelta=10)
        self.assertEqual(self.gesendet, ["/set/1/rollingShutter/up", "/set/1/rollingShutter/down",
                                         "/set/1/position/25", "/set/1/position/40"])

    def test_rollladen_mit_abgleich(self):
        self.fahre("2", "SetRangeValue", rangeValue=80)
        self.assertEqual(self.gesendet, ["/set/2/position/50"])

    def test_ablehnen(self):
        self.assertEqual(self.typ(bitte("Alexa.PowerController", "TurnOn", "99")), "NO_SUCH_ENDPOINT")
        self.assertEqual(self.typ(bitte("Alexa.PowerController", "TurnOn", "1")), "INVALID_DIRECTIVE")
        self.assertEqual(self.typ(self.fahre("1", "SetRangeValue", rangeValue=101)), "VALUE_OUT_OF_RANGE")
        self.kaputt = True
        self.assertEqual(self.typ(bitte("Alexa.PowerController", "TurnOn", "3")), "ENDPOINT_UNREACHABLE")
        self.assertEqual(self.gesendet, [])


if __name__ == "__main__":
    unittest.main()
