"""Setzt die Sicherheitsrichtlinie (Content Security Policy) in alle Seiten des Verbundarchiv-Rechners.

Die Richtlinie erlaubt nur die eingebetteten Skripte dieser Seiten (Prüfsumme je Skript), eingebettete
Stile und Schriften und die Abfrage von version.json auf der eigenen Website. Nach jeder Änderung an
einem Skript erneut ausführen:  python3 csp_einsetzen.py
"""
import base64, hashlib, re
from pathlib import Path

HIER = Path(__file__).resolve().parent
SEITE = "https://simonschmitz3-89.github.io"
MARKE = re.compile(r'<meta http-equiv="Content-Security-Policy"[^>]*>')

def richtlinie(html: str) -> str:
    hashes = []
    for m in re.finditer(r"<script(\s[^>]*)?>(.*?)</script[^>]*>", html, re.S | re.I):
        if m.group(1) and re.search(r"\bsrc\s*=", m.group(1), re.I):
            raise SystemExit("Externes Skript gefunden – nicht erlaubt")
        hashes.append("'sha256-" + base64.b64encode(hashlib.sha256(m.group(2).encode("utf-8")).digest()).decode() + "'")
    teile = ["default-src 'none'"]
    if hashes:
        # Kein 'unsafe-eval': Formeln wertet seit 01.01.2027 ein eigener Formelrechner ohne Codeausführung aus (evalF).
        teile += ["script-src " + " ".join(hashes), f"connect-src {SEITE}"]
    teile += ["style-src 'unsafe-inline'", "font-src 'self' data:", "img-src 'self' data: blob:",
              "base-uri 'none'", "form-action 'none'", "object-src 'none'"]
    return '<meta http-equiv="Content-Security-Policy" content="' + "; ".join(teile) + '">'

for datei in sorted(HIER.glob("*.html")):
    html = MARKE.sub("", datei.read_text(encoding="utf-8"))
    meta = richtlinie(html)
    html, n = re.subn(r'(<meta charset="utf-8">)', r"\1" + meta.replace("\\", "\\\\"), html, count=1)
    if n != 1:
        raise SystemExit(f"{datei.name}: <meta charset> nicht gefunden")
    datei.write_text(html, encoding="utf-8")
    print(f"{datei.name}: Richtlinie gesetzt ({meta.count('sha256-')} Skripte)")
