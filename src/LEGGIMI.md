# Sorgenti del sito supernova99.it

In questa cartella c'è tutto quello che serve per rigenerare il sito.
I file nella radice del repository (pagine HTML, `js/app.js`, `fonts/`…) sono **generati**: non modificarli a mano, cambia i sorgenti qui e rigenera.

## Cosa c'è

| File | A cosa serve |
|---|---|
| `app.js` | Scena 3D (particelle, forme, animazioni) e scorrimento morbido. Da qui nasce `js/app.js`. |
| `genera.py` | Comando unico che rigenera tutte le pagine HTML nelle 4 lingue. |
| `texts_v2.py` | Testi della home in IT, EN, DE, FR (titolo, servizi, metodo, perché, contatti, descrizioni per Google). |
| `common.py` | Dati comuni: contatti, partita IVA, testi di base (menu, footer…), icone, logo, favicon. |
| `build_pages.py` | Struttura, stile e script della home (`index.html` nelle 4 lingue). |
| `build_extra.py` | Pagine privacy nelle 4 lingue e pagina 404. |
| `package.json`, `package-lock.json` | Versioni esatte delle librerie (Three.js, Lenis, esbuild, font). |
| `copia-font.mjs` | Copia i file dei caratteri in `fonts/`. |

Restano fuori dalla generazione e si modificano a mano: `og.jpg` (immagine di anteprima per i link), `firma/` (logo della firma email), `.well-known/` (solo sul ramo cloudflare).
`_headers` e `tools/csp.py` **non vanno modificati a mano**: `_headers` lo riscrive `tools/csp.py`.

## Serve

- Node.js 20 o più recente
- Python 3 (su Windows il comando può chiamarsi `python` invece di `python3`)

## Rigenerare tutto

Dalla radice del repository:

```bash
# 1. librerie (solo la prima volta, o se cambia package-lock.json)
cd src
npm ci

# 2. scena 3D -> js/app.js
npm run build:js

# 3. (solo se servono di nuovo) caratteri -> fonts/
npm run fonts

# 4. pagine HTML nelle 4 lingue
cd ..
python3 src/genera.py --hosting github        # sul ramo main (sito su GitHub Pages)
python3 src/genera.py --hosting cloudflare    # sul ramo cloudflare (sito su Cloudflare Pages)

# 5. impronte di sicurezza degli script -> _headers   (sempre, prima di pubblicare)
python3 tools/csp.py

# 6. controlla cosa è cambiato e pubblica
git status
git diff
git add -A
git commit -m "Descrizione della modifica"
git push
```

`--hosting` cambia solo il paragrafo "Hosting" delle pagine privacy. Usa `github` sul ramo `main` e `cloudflare` sul ramo `cloudflare`.

## Cosa modificare per i cambi più comuni

- **Un testo della home** → `texts_v2.py` (tutte e 4 le lingue), poi passi 4–6.
- **Menu, footer, contatti, partita IVA** → `common.py`, poi passi 4–6.
- **Privacy** → `build_extra.py`, poi passi 4–6.
- **Forme o animazioni 3D** → `app.js`, poi passi 2 e 6.
- **Script scritti dentro le pagine** (in `build_pages.py`) → poi passi 4, **5** e 6: senza il passo 5 il browser blocca gli script modificati.

## Nota sul ramo main

`genera.py` produce le descrizioni brevi per Google già presenti sul ramo `cloudflare`. Se lo esegui sul ramo `main`, nelle 4 home cambiano solo quelle descrizioni (testo per Google, nessuna differenza visibile nella pagina); gli script restano identici e `_headers` non cambia.
