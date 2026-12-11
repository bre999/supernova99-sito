#!/usr/bin/env python3
"""Genera il file _headers (intestazioni di sicurezza e cache) per il sito.

Il sito ha script scritti dentro le pagine HTML. La Content-Security-Policy
li autorizza uno per uno tramite la loro impronta (sha256): se uno script
cambia, cambia anche l'impronta. Questo programma rilegge tutte le pagine e
riscrive _headers con le impronte giuste.

Uso:   python3 tools/csp.py          riscrive _headers
       python3 tools/csp.py --check  esce con errore se _headers non e' aggiornato
Il servizio di pubblicazione lo esegue da solo a ogni aggiornamento del sito.
"""
import base64, glob, hashlib, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = re.compile(r"<script(?P<attrs>[^>]*)>(?P<body>.*?)</script>", re.S | re.I)


def inline_hashes():
    found = []
    for path in sorted(glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)):
        html = open(path, encoding="utf-8", newline="").read()
        for m in SCRIPT.finditer(html):
            attrs, body = m.group("attrs"), m.group("body")
            if re.search(r"\bsrc\s*=", attrs, re.I) or not body.strip():
                continue
            if re.search(r"type\s*=\s*[\"']?application/(ld\+)?json", attrs, re.I):
                continue  # dati, non codice: il browser non li esegue
            body = body.replace("\r\n", "\n").replace("\r", "\n")  # come fa il browser
            digest = hashlib.sha256(body.encode("utf-8")).digest()
            h = "'sha256-" + base64.b64encode(digest).decode() + "'"
            if h not in found:
                found.append(h)
    return found


def build():
    csp = "; ".join([
        "default-src 'none'",
        "script-src 'self' " + " ".join(inline_hashes()),
        "style-src 'self' 'unsafe-inline'",
        "img-src 'self' data:",
        "font-src 'self'",
        "connect-src 'self'",
        "manifest-src 'self'",
        "base-uri 'self'",
        "form-action 'none'",
        "frame-ancestors 'none'",
        "upgrade-insecure-requests",
    ])
    return f"""# File generato da tools/csp.py: non modificarlo a mano.
/*
  Content-Security-Policy: {csp}
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  X-Frame-Options: DENY
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: accelerometer=(), camera=(), geolocation=(), gyroscope=(), magnetometer=(), microphone=(), payment=(), usb=()

/fonts/*
  Cache-Control: public, max-age=31536000, immutable

/firma/*
  Cache-Control: public, max-age=2592000

/og.jpg
  Cache-Control: public, max-age=2592000

/favicon.svg
  Cache-Control: public, max-age=2592000

/js/*
  Cache-Control: public, max-age=604800
"""


if __name__ == "__main__":
    out = os.path.join(ROOT, "_headers")
    new = build()
    if "--check" in sys.argv:
        old = open(out, encoding="utf-8").read() if os.path.exists(out) else ""
        sys.exit(0 if old == new else "_headers non aggiornato: esegui python3 tools/csp.py")
    open(out, "w", encoding="utf-8", newline="\n").write(new)
    print("scritto", out)
