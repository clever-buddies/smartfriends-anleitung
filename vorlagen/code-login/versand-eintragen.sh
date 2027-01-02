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
