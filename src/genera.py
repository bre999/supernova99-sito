#!/usr/bin/env python3
"""Rigenera tutte le pagine del sito Supernova99 nella radice del repository.

Uso:
    python3 src/genera.py --hosting github       (ramo main, sito su GitHub Pages)
    python3 src/genera.py --hosting cloudflare   (ramo cloudflare, sito su Cloudflare Pages)

Scrive: index.html e privacy.html nelle 4 lingue, 404.html, favicon.svg,
robots.txt, sitemap.xml, CNAME, .nojekyll.
Non tocca: js/app.js (si genera con npm, vedi LEGGIMI.md), fonts/, og.jpg,
firma/, _headers, tools/, .well-known/.
Dopo aver rigenerato, esegui sempre:  python3 tools/csp.py
"""
import argparse, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common, build_pages, build_extra  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--hosting", choices=sorted(build_extra.HOSTS), required=True,
                    help="servizio che ospita il sito: cambia il paragrafo Hosting della privacy")
    ap.add_argument("--out", default=common.OUT, help="cartella di destinazione (predefinita: radice del repository)")
    a = ap.parse_args()

    build_extra.H = build_extra.HOSTS[a.hosting]
    os.makedirs(a.out, exist_ok=True)
    build_pages.write_pages(a.out)
    build_extra.write_extra(a.out)
    common.write_static(a.out)
    with open(os.path.join(a.out, "CNAME"), "w") as f:
        f.write("supernova99.it\n")
    open(os.path.join(a.out, ".nojekyll"), "w").close()
    print(f"pagine rigenerate in {a.out} (hosting: {a.hosting})")
    print("ora esegui:  python3 tools/csp.py")


if __name__ == "__main__":
    main()
