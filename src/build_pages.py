# Pagine principali (index.html) nelle 4 lingue
import json, os, html
from urllib.parse import quote
from texts_v2 import V2
from common import T, ic, logo, LANGS, LNAME, DOMAIN, EMAIL, PHONE, PHONE_TXT, PIVA, OUT

D = {"it": dict(copied="Copiato", copy="Copia", top="Torna su", local="ora locale"),
     "en": dict(copied="Copied", copy="Copy", top="Back to top", local="local time"),
     "de": dict(copied="Kopiert", copy="Kopieren", top="Nach oben", local="Ortszeit"),
     "fr": dict(copied="Copié", copy="Copier", top="Haut de page", local="heure locale")}
for _l in ('it','en','de','fr'):
    T[_l].update(V2[_l])
W = {
 "it": dict(lab="Lavori", title="Lavori scelti", sub="Progetti che ho costruito da solo, dall'idea alla messa in produzione.", audit="Richiedi un audit", subj="Richiesta audit", body="Ciao Paolo, vorrei un audit del mio sito: ", priv="Privacy", visit="Visita",
   cases=[("Gestionale · PWA", "Greenbed OS", "Gestionale e magazzino per Green Bed, azienda di materassi con più punti vendita. Oltre 20 moduli e 40 tabelle: ordini, magazzino, documenti di trasporto, contratti in PDF. In produzione.", "React · TypeScript · PostgreSQL", ""),
          ("Gioco multiplayer", "PaperParty", "Party game di deduzione che si gioca nel browser, in tempo reale con più giocatori, senza installare nulla.", "WebSocket · tempo reale", "https://paperparty.app"),
          ("Metodo", "Audit tecnici", "Analisi di siti ed e-commerce in sei aree, con un rapporto che ordina i problemi per priorità e ne indica il costo. Ogni risultato è verificabile con test pubblici.", "UX · velocità · sicurezza · accessibilità · SEO · automazioni", "")]),
 "en": dict(lab="Work", title="Selected work", sub="Projects I built on my own, from the idea to production.", audit="Request an audit", subj="Audit request", body="Hi Paolo, I'd like an audit of my website: ", priv="Privacy", visit="Visit",
   cases=[("Business software · PWA", "Greenbed OS", "Management and inventory system for Green Bed, a mattress company with several stores. Over 20 modules and 40 tables: orders, stock, delivery notes, PDF contracts. In production.", "React · TypeScript · PostgreSQL", ""),
          ("Multiplayer game", "PaperParty", "A social deduction party game played in the browser, in real time with several players, with nothing to install.", "WebSocket · real time", "https://paperparty.app"),
          ("Method", "Technical audits", "Analysis of websites and online shops across six areas, with a report that ranks issues by priority and states what fixing them costs. Every finding can be checked with public tests.", "UX · speed · security · accessibility · SEO · automation", "")]),
 "de": dict(lab="Projekte", title="Ausgewählte Projekte", sub="Projekte, die ich allein umgesetzt habe, von der Idee bis zum Produktivbetrieb.", audit="Audit anfragen", subj="Audit-Anfrage", body="Hallo Paolo, ich möchte ein Audit meiner Website: ", priv="Datenschutz", visit="Ansehen",
   cases=[("Unternehmenssoftware · PWA", "Greenbed OS", "Verwaltungs- und Lagersystem für Green Bed, ein Matratzenunternehmen mit mehreren Filialen. Über 20 Module und 40 Tabellen: Aufträge, Lager, Lieferscheine, PDF-Verträge. Im Produktivbetrieb.", "React · TypeScript · PostgreSQL", ""),
          ("Multiplayer-Spiel", "PaperParty", "Ein Partyspiel mit sozialer Deduktion, das im Browser läuft, in Echtzeit mit mehreren Spielern, ohne Installation.", "WebSocket · Echtzeit", "https://paperparty.app"),
          ("Methode", "Technische Audits", "Analyse von Websites und Onlineshops in sechs Bereichen, mit einem Bericht, der die Probleme nach Priorität ordnet und die Kosten der Behebung nennt. Jedes Ergebnis ist mit öffentlichen Tests überprüfbar.", "UX · Geschwindigkeit · Sicherheit · Barrierefreiheit · SEO · Automatisierung", "")]),
 "fr": dict(lab="Réalisations", title="Réalisations choisies", sub="Des projets que j'ai construits seul, de l'idée à la mise en production.", audit="Demander un audit", subj="Demande d'audit", body="Bonjour Paolo, je souhaite un audit de mon site : ", priv="Confidentialité", visit="Voir",
   cases=[("Logiciel de gestion · PWA", "Greenbed OS", "Logiciel de gestion et de stock pour Green Bed, une entreprise de matelas avec plusieurs magasins. Plus de 20 modules et 40 tables : commandes, stock, bons de livraison, contrats en PDF. En production.", "React · TypeScript · PostgreSQL", ""),
          ("Jeu multijoueur", "PaperParty", "Un jeu de déduction sociale qui se joue dans le navigateur, en temps réel à plusieurs, sans rien installer.", "WebSocket · temps réel", "https://paperparty.app"),
          ("Méthode", "Audits techniques", "Analyse de sites et de boutiques en ligne sur six axes, avec un rapport qui classe les problèmes par priorité et indique le coût de leur correction. Chaque résultat est vérifiable par des tests publics.", "UX · vitesse · sécurité · accessibilité · SEO · automatisation", "")]),
}
X = {
 "it": dict(hint="Clicca per un impulso", marq=["Audit", "E-commerce", "Software su misura", "Configuratori 3D", "SEO e IA", "Assistenza"], c_big="Accendiamo il tuo progetto.", lab=["Servizi", "Metodo", "Perché io", "Contatti"]),
 "en": dict(hint="Click for a pulse", marq=["Audits", "E-commerce", "Custom software", "3D configurators", "SEO & AI", "Support"], c_big="Let's light up your project.", lab=["Services", "Process", "Why me", "Contact"]),
 "de": dict(hint="Klicken für einen Impuls", marq=["Audits", "Onlineshops", "Software nach Mass", "3D-Konfiguratoren", "SEO & KI", "Betreuung"], c_big="Bringen wir Ihr Projekt zum Leuchten.", lab=["Leistungen", "Ablauf", "Warum ich", "Kontakt"]),
 "fr": dict(hint="Cliquez pour une impulsion", marq=["Audits", "E-commerce", "Logiciels sur mesure", "Configurateurs 3D", "SEO & IA", "Suivi"], c_big="Allumons votre projet.", lab=["Services", "Méthode", "Pourquoi moi", "Contact"]),
}
SP = "polygon(50% 0,61% 39%,100% 50%,61% 61%,50% 100%,39% 61%,0 50%,39% 39%)"
e = html.escape

def words(text, start=0):
    out, i = [], start
    for w in text.split(" "):
        out.append(f'<span class="wm"><span class="wi" style="--i:{i}">{e(w)}</span></span>'); i += 1
    return " ".join(out), i

def head_split(text):
    h, _ = words(text)
    return f'<span class="sr">{e(text)}</span><span aria-hidden="true">{h}</span>'

def page(lang):
    t, x = T[lang], X[lang]
    depth = "" if lang == "it" else "../"
    fp = depth + "fonts"
    url = DOMAIN + "/" + ("" if lang == "it" else lang + "/")
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN}/{"" if l=="it" else l+"/"}">' for l in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}/">'
    lh = lambda l: "./" if l == lang else (depth + ("" if l == "it" else l + "/")) or "./"
    cur = ' aria-current="page"'
    langmenu = "".join(f'<a href="{lh(l)}" hreflang="{l}" lang="{l}"{cur if l==lang else ""}>{l.upper()}<span>{LNAME[l]}</span></a>' for l in LANGS)
    ld = {"@context":"https://schema.org","@type":"ProfessionalService","name":"Supernova99","alternateName":"Supernova99 di Paolo Brescia","url":url,"email":EMAIL,"telephone":PHONE,
          "founder":{"@type":"Person","name":"Paolo Brescia"},"address":{"@type":"PostalAddress","addressLocality":"Monopoli","addressRegion":"BA","addressCountry":"IT"},"description":t["desc"],"image":DOMAIN+"/og.jpg"}
    if PIVA: ld["vatID"] = "IT" + PIVA
    h1a, n = words(t["h1a"]); h1b, _ = words(t["h1b"], n)
    rows = "".join(f'<li class="row rv" tabindex="0"><span class="n">{i+1:02d}</span><div class="rt"><h3>{e(h)}</h3><p>{e(p)}</p></div><span class="ar">{ic("arrow")}</span></li>' for i,(k,h,p) in enumerate(t["services"]))
    steps = "".join(f'<li class="st rv"><span class="sn">{i+1}</span><div><h3>{e(h)}</h3><p>{e(p)}</p></div></li>' for i,(h,p) in enumerate(t["steps"]))
    why = "".join(f'<li class="wy rv"><h3>{e(h)}</h3><p>{e(p)}</p></li>' for (k,h,p) in t["why"])
    mq = "".join(f'<span>{e(m)}</span><i></i>' for m in x["marq"])
    chips = "".join(f'<li>{e(c)}</li>' for c in t["chips"])
    piva = f'{t["f_piva"]} IT{PIVA}' if PIVA else f'{t["f_piva"]} ___________'
    lab = lambda s: f'<div class="lab rv"><b></b>{e(s)}</div>'
    w = W[lang]; dd = D[lang]
    amail = f"mailto:{EMAIL}?subject={quote(w['subj'])}&body={quote(w['body'])}"
    cases = "".join(f'<li class="case rv"><div class="ct1"><span class="tg">{e(tg)}</span><span class="cn">{i+1:02d}</span></div><h3>{e(ti)}</h3><p>{e(ds)}</p><div class="cm"><span>{e(mt)}</span>{f'<a href="{lk}" rel="noopener" class="lk">{e(w["visit"])} {ic("arrow")}</a>' if lk else ""}</div></li>' for i,(tg,ti,ds,mt,lk) in enumerate(w["cases"]))
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="claude:search" content="Immersive one-page website for Supernova99, the freelance IT consulting and software practice of Paolo Brescia in Monopoli, Italy. Tens of thousands of orange and gold particles form the eight-pointed brand star, then flow into a galaxy, a cube, a helix, a globe and the number 99 as you scroll, reacting to the mouse. Dark editorial layout with masked text reveals, service rows and contact buttons. Available in Italian, English, German and French.">
<meta name="description" content="{e(t["desc"])}">
<link rel="canonical" href="{url}">{alt}
<meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:title" content="{e(t["title"])}"><meta property="og:description" content="{e(t["desc"])}">
<meta property="og:image" content="{DOMAIN}/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0A0807">
<link rel="icon" href="{depth}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{fp}/space-grotesk-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="modulepreload" href="{depth}js/app.js">
<style>
/* VOICE: un professionista sicuro, essenziale; il sito stesso è la prova di cosa so fare.
   IDEA: una nube di particelle che diventa, sezione dopo sezione, il simbolo di quello che faccio.
   PICTURE: 64.000 particelle (stella del logo, galassia, cubo, elica, globo, "99") con flusso, profondità e mouse.
   COLOUR+TYPE: nero caldo #06070B, arancio/oro/corallo Supernova99, testo avorio; Space Grotesk + Inter.
   LAYOUT: editoriale asimmetrico, la forma alterna lato a ogni sezione; righe e filetti al posto delle schede. */
@font-face{{font-family:'Space Grotesk';font-weight:300 700;font-display:swap;src:url({fp}/space-grotesk-latin-wght-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212}}
@font-face{{font-family:'Space Grotesk';font-weight:300 700;font-display:swap;src:url({fp}/space-grotesk-latin-ext-wght-normal.woff2) format('woff2');unicode-range:U+0100-02AF,U+1E00-1EFF,U+2C60-2C7F,U+A720-A7FF}}
@font-face{{font-family:Inter;font-weight:100 900;font-display:swap;src:url({fp}/inter-latin-wght-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212}}
@font-face{{font-family:Inter;font-weight:100 900;font-display:swap;src:url({fp}/inter-latin-ext-wght-normal.woff2) format('woff2');unicode-range:U+0100-02AF,U+1E00-1EFF,U+2C60-2C7F,U+A720-A7FF}}
:root{{color-scheme:dark;--o:#FF6B35;--g:#FFBA08;--c:#E63946;--bg:#0A0807;--ink:#F6EFE6;--mut:#A39A90;--soft:#D4CBC0;--line:rgba(246,239,230,.11);--ease:cubic-bezier(.16,1,.3,1)}}
::selection{{background:var(--o);color:#fff}}
html{{scrollbar-width:thin;scrollbar-color:#3a2c24 var(--bg)}}
*{{box-sizing:border-box;min-width:0}}
html.lenis,html.lenis body{{height:auto}}.lenis.lenis-smooth{{scroll-behavior:auto!important}}
body{{margin:0;color:var(--ink);font:17px/1.65 Inter,system-ui,sans-serif;overflow-x:clip;-webkit-font-smoothing:antialiased;background:radial-gradient(80% 60% at 75% 15%,#1f110b 0%,transparent 60%),radial-gradient(60% 50% at 5% 95%,#170d0a 0%,transparent 60%),var(--bg);background-attachment:fixed}}
h1,h2,h3{{font-family:'Space Grotesk',system-ui,sans-serif;margin:0;font-weight:600;color:var(--ink)}}
a{{color:inherit}}.wrap{{max-width:1320px;margin:0 auto;padding:0 clamp(20px,4vw,56px)}}.i{{width:20px;height:20px;flex:none}}
:focus-visible{{outline:2px solid var(--g);outline-offset:4px;border-radius:6px}}
.sr{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}
.skip{{position:absolute;left:-999px;top:8px;background:var(--o);color:#fff;padding:8px 14px;border-radius:8px;z-index:99}}.skip:focus{{left:8px}}
#nova{{position:fixed;inset:0;width:100vw;height:100vh;height:100lvh;display:block;z-index:0;pointer-events:none}}
.no3d #nova{{display:none}}
main,footer,.top{{position:relative;z-index:2}}
.wm{{display:inline-block;overflow:hidden;vertical-align:top;padding:0 .06em .26em;margin:0 -.06em -.26em}}
.wi{{display:inline-block;transform:translateY(110%) rotate(4deg);transform-origin:0 100%;transition:transform 1.2s var(--ease);transition-delay:calc(var(--i)*55ms + var(--b,0ms))}}
.in .wi,.go .hero .wi{{transform:none}}
.rv{{opacity:0;transform:translateY(40px);transition:opacity 1s var(--ease),transform 1.2s var(--ease);transition-delay:var(--d,0ms)}}.rv.in{{opacity:1;transform:none}}
.btn{{position:relative;display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:56px;padding:0 30px;border-radius:999px;font:600 16px/1 Inter,sans-serif;text-decoration:none;white-space:nowrap;overflow:hidden;isolation:isolate;transition:transform .5s var(--ease),color .4s}}
.btn .i{{width:18px;height:18px;transition:transform .5s var(--ease)}}.btn:hover .i{{transform:translateX(4px)}}
.bp{{background:var(--ink);color:#0b0b0f}}.bp::after{{content:"";position:absolute;top:0;bottom:0;left:-60%;width:40%;z-index:1;background:linear-gradient(100deg,transparent,rgba(255,255,255,.55),transparent);transform:skewX(-20deg);transition:left .9s var(--ease);pointer-events:none}}.bp:hover::after{{left:130%}}.bp>*{{position:relative;z-index:2}}.bp::before{{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(110deg,var(--c),var(--o),var(--g));transform:translateY(101%);transition:transform .55s var(--ease)}}.bp:hover{{color:#fff}}.bp:hover::before{{transform:none}}
.bs{{color:var(--ink);box-shadow:inset 0 0 0 1px rgba(246,239,230,.3)}}.bs:hover{{box-shadow:inset 0 0 0 1px var(--g);color:var(--g)}}
.lab{{display:inline-flex;align-items:center;gap:12px;font-size:14px;font-weight:500;color:var(--mut);margin-bottom:28px}}
.lab b{{width:12px;height:12px;background:linear-gradient(135deg,var(--o),var(--g));clip-path:{SP}}}
.h2{{font-size:clamp(38px,5.2vw,76px);line-height:1;letter-spacing:-.035em}}
.h2 .o{{color:var(--o)}}
.sec{{min-height:100vh;min-height:100svh;display:flex;align-items:center;padding:clamp(90px,12vh,140px) 0}}
.sec>.wrap{{width:100%}}.col{{width:min(600px,46%)}}.R .col{{margin-left:auto}}
.grain{{position:fixed;inset:-50%;z-index:85;pointer-events:none;opacity:.075;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");animation:gr 1s steps(4) infinite}}
@keyframes gr{{0%{{transform:translate(0,0)}}25%{{transform:translate(-3%,2%)}}50%{{transform:translate(2%,-3%)}}75%{{transform:translate(-2%,-1%)}}100%{{transform:translate(1%,3%)}}}}
.idx{{position:fixed;right:clamp(16px,2.2vw,36px);top:50%;transform:translateY(-50%);z-index:60;opacity:0;transition:opacity 1s var(--ease) 1.2s}}.go .idx{{opacity:1}}
.idx ol{{list-style:none;margin:0;padding:0;display:grid;gap:14px;justify-items:end}}
.idx li{{display:flex;align-items:center;gap:10px;font:500 11px/1 'Space Grotesk',sans-serif;color:rgba(246,239,230,.35);transition:color .5s}}
.idx .il{{max-width:0;overflow:hidden;white-space:nowrap;opacity:0;transition:max-width .7s var(--ease),opacity .5s}}
.idx .ix{{position:relative;padding-right:22px}}.idx .ix::after{{content:"";position:absolute;right:0;top:50%;width:12px;height:1px;background:currentColor;transition:width .6s var(--ease),background .5s}}
.idx li.on{{color:var(--ink)}}.idx li.on .il{{max-width:160px;opacity:1}}.idx li.on .ix::after{{width:18px;background:var(--o)}}
@media(max-width:1099px){{.idx{{display:none}}}}
.cursor{{position:fixed;left:0;top:0;z-index:90;pointer-events:none;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;box-shadow:inset 0 0 0 1px rgba(246,239,230,.35);transition:width .45s var(--ease),height .45s var(--ease),margin .45s var(--ease),box-shadow .45s,opacity .3s;opacity:0}}
.cdot{{position:fixed;left:0;top:0;z-index:91;pointer-events:none;width:5px;height:5px;margin:-2.5px 0 0 -2.5px;border-radius:50%;background:var(--g);opacity:0;transition:opacity .3s}}
.cursor.on,.cdot.on{{opacity:1}}.cursor.big{{width:64px;height:64px;margin:-32px 0 0 -32px;box-shadow:inset 0 0 0 1px rgba(255,186,8,.7)}}.cursor.btn-on,.cdot.btn-on{{opacity:0}}

@media(max-width:999px){{.col{{width:100%}}.sec{{min-height:auto;padding:90px 0}}}}
@media (hover:none){{.cursor,.cdot{{display:none}}}}
@media (prefers-reduced-motion:reduce){{.grain{{display:none}}*,*::before,*::after{{transition:none!important;animation:none!important}}.rv,.wi{{opacity:1;transform:none}}}}
</style>
<noscript><style>.rv,.wi,.hero .fade{{opacity:1!important;transform:none!important}}#nova{{display:none}}</style></noscript>
<script>try{{if('scrollRestoration' in history)history.scrollRestoration='manual';if(location.hash)history.replaceState(null,'',location.pathname+location.search);}}catch(e){{}}addEventListener('load',()=>scrollTo(0,0));scrollTo(0,0)</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{e(t["skip"])}</a>
<canvas id="nova" aria-hidden="true"></canvas>
<div class="cursor" id="cur" aria-hidden="true"></div><div class="cdot" id="cdot" aria-hidden="true"></div>
<div class="grain" aria-hidden="true"></div>
<nav class="idx" aria-hidden="true"><ol>{"".join(f'<li data-for="{sid}"><span class="ix">{i+1:02d}</span><span class="il">{e(nm)}</span></li>' for i,(sid,nm) in enumerate(zip(["hero","servizi","metodo","perche","contatti"], ["Supernova99"]+x["lab"])))}</ol></nav>

<style>
.top{{position:fixed;left:0;right:0;top:0;z-index:70;transition:transform .6s var(--ease),background .4s}}
.top.hide{{transform:translateY(-100%)}}.top.sc{{background:linear-gradient(rgba(6,7,11,.85),rgba(6,7,11,0))}}
.top .wrap{{display:flex;align-items:center;justify-content:space-between;gap:20px;height:84px}}
.logo{{height:44px;width:auto;display:block}}
.nl{{display:flex;gap:34px;list-style:none;margin:0;padding:0}}
.nl a{{position:relative;text-decoration:none;font-size:15px;color:#D9D3CB;display:inline-block;overflow:hidden;height:1.5em;line-height:1.5}}
.nl a span{{display:block;transition:transform .5s var(--ease)}}.nl a span::after{{content:attr(data-t);display:block;color:var(--g)}}.nl a:hover span{{transform:translateY(-100%)}}
.tr{{display:flex;align-items:center;gap:10px}}
.lg{{position:relative}}.lg summary{{list-style:none;cursor:pointer;display:flex;align-items:center;gap:7px;height:44px;padding:0 14px;border-radius:999px;box-shadow:inset 0 0 0 1px var(--line);font:600 13px Inter,sans-serif}}
.lg summary::-webkit-details-marker{{display:none}}.lg summary .i{{width:16px;height:16px;color:var(--g)}}
.lg nav{{position:absolute;right:0;top:52px;background:#101219;border:1px solid var(--line);border-radius:16px;padding:6px;min-width:200px;box-shadow:0 20px 60px rgba(0,0,0,.6)}}
.lg nav a{{display:flex;gap:12px;padding:11px 12px;border-radius:10px;text-decoration:none;font:600 14px Inter,sans-serif}}.lg nav a span{{font-weight:400;color:var(--mut)}}.lg nav a:hover{{background:rgba(255,107,53,.14)}}.lg nav a[aria-current]{{color:var(--g)}}
.top .bp{{min-height:44px;padding:0 20px;font-size:14px}}
@media(max-width:900px){{.nl{{display:none}}}}@media(max-width:480px){{.top .bp{{display:none}}.logo{{height:38px}}}}
</style>
<header class="top" id="top"><div class="wrap">
<a href="#" aria-label="Supernova99">{logo("l", "#06070B", dark=True)}</a>
<ul class="nl">{"".join(f'<li><a href="#{h}"><span data-t="{e(n)}">{e(n)}</span></a></li>' for h,n in zip(["servizi","metodo","contatti"], t["nav"]))}</ul>
<div class="tr"><details class="lg"><summary aria-label="{e(t["f_lang"])}">{ic("lang")}{lang.upper()}</summary><nav>{langmenu}</nav></details><a class="btn bp mag" href="#contatti"><span>{e(t["cta"])}</span></a></div>
</div></header>

<main id="main">
<style>
.hero{{position:relative}}
.hero .col{{width:min(660px,52%)}}
.kick{{display:inline-flex;align-items:center;gap:10px;font-size:14px;color:var(--mut);margin-bottom:30px}}
.kick b{{width:10px;height:10px;border-radius:50%;background:var(--g);box-shadow:0 0 0 0 rgba(255,186,8,.5);animation:ping 2.4s infinite}}@keyframes ping{{to{{box-shadow:0 0 0 14px rgba(255,186,8,0)}}}}
.hero h1{{font-size:clamp(42px,5.3vw,94px);line-height:.94;letter-spacing:-.05em;--b:250ms}}
.hero h1 .l2 .wi{{padding-bottom:.2em;margin-bottom:-.2em;background:linear-gradient(100deg,#FF8A5B,var(--o) 25%,var(--g) 45%,#FFE3A3 50%,var(--g) 55%,var(--o) 75%,#FF8A5B);background-size:300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:shim 9s linear infinite}}
@keyframes shim{{from{{background-position:0% 0}}to{{background-position:-300% 0}}}}
.hero h1 .l2{{display:block}}
.fade{{opacity:0;transform:translateY(24px);transition:opacity 1s var(--ease),transform 1.2s var(--ease)}}.go .fade{{opacity:1;transform:none}}
.hero .lead{{max-width:520px;margin:34px 0 0;font-size:clamp(17px,1.35vw,19px);color:var(--soft);transition-delay:.7s}}
.acts{{display:flex;flex-wrap:wrap;gap:12px;margin-top:40px;transition-delay:.85s}}
.meta{{position:absolute;left:0;right:0;bottom:30px;display:flex;justify-content:space-between;align-items:end;gap:20px;font-size:13px;color:var(--mut);transition-delay:1.1s}}
.meta ul{{display:flex;flex-wrap:wrap;gap:6px 28px;list-style:none;margin:0;padding:0}}
.clk{{display:inline-flex;align-items:center;gap:8px}}.clk b{{width:6px;height:6px;border-radius:50%;background:#3ecf8e;box-shadow:0 0 0 3px rgba(62,207,142,.15)}}.clk span{{color:var(--ink);font-variant-numeric:tabular-nums}}.clk em{{font-style:normal;opacity:.7}}
.meta .sc{{display:flex;align-items:center;gap:12px}}.meta .sc i{{width:1px;height:46px;background:linear-gradient(var(--g),transparent);animation:drip 2s var(--ease) infinite}}
@keyframes drip{{0%{{transform:scaleY(0);transform-origin:top}}50%{{transform:scaleY(1);transform-origin:top}}51%{{transform-origin:bottom}}100%{{transform:scaleY(0);transform-origin:bottom}}}}
@media(max-width:999px){{.hero{{min-height:100svh;align-items:flex-end;padding:52vh 0 120px}}.hero .col{{width:100%}}.meta .sc{{display:none}}}}
@media(max-width:520px){{.hero{{padding:48vh 0 110px}}.hero h1{{font-size:clamp(36px,11vw,50px)}}.acts .btn{{flex:1 1 auto;padding:0 18px;white-space:nowrap}}.kick{{margin-bottom:18px}}.hero .lead{{margin-top:20px;font-size:16px}}.acts{{margin-top:26px}}}}
@media(max-width:520px) and (max-height:780px){{.hero{{padding-top:40vh}}.hero h1{{font-size:clamp(32px,9.6vw,42px)}}.meta{{display:none}}}}
</style>
<section class="hero sec" id="hero" data-shape="0" data-side="1" data-dim="1"><div class="wrap">
<div class="col">
<div class="kick fade"><b></b><span>{e(t["kicker"])}</span></div>
<h1 aria-label="{e(t["h1a"])} {e(t["h1b"])}"><span aria-hidden="true"><span class="l1">{h1a}</span> <span class="l2">{h1b}</span></span></h1>
<p class="lead fade">{e(t["sub"])}</p>
<div class="acts fade"><a class="btn bp mag" href="#contatti"><span>{e(t["cta"])}</span>{ic("arrow")}</a><a class="btn bs mag" href="{amail}">{e(w["audit"])}</a></div>
</div>
<div class="meta fade wrap"><ul>{chips}<li class="clk"><b></b>Monopoli <span id="clock">--:--</span> <em>{e(dd["local"])}</em></li></ul><div class="sc"><i></i>{e(x["hint"])}</div></div>
</div></section>

<style>
.mq{{padding:18vh 0;overflow:hidden;pointer-events:none}}
.mr{{display:flex;width:max-content;will-change:transform}}
.mr span{{font:600 clamp(64px,11vw,180px)/1 'Space Grotesk',sans-serif;letter-spacing:-.05em;white-space:nowrap;padding:0 .3em;color:transparent;-webkit-text-stroke:1px rgba(246,239,230,.35)}}
.mr i{{width:clamp(26px,3.4vw,50px);aspect-ratio:1;align-self:center;background:linear-gradient(135deg,var(--c),var(--o),var(--g));clip-path:{SP};flex:none}}
.m2 span{{color:var(--ink);-webkit-text-stroke:0}}
</style>
<section class="mq" aria-hidden="true" data-shape="1" data-side="0" data-dim=".55"><div class="mr m1" data-dir="-1">{mq*3}</div><div class="mr m2" data-dir="1">{mq*3}</div></section>

<style>
.svl{{list-style:none;margin:0;padding:0;border-bottom:1px solid var(--line)}}
.row{{position:relative;display:grid;grid-template-columns:56px minmax(0,1fr) 40px;gap:18px;align-items:start;padding:26px 0 24px;border-top:1px solid var(--line);cursor:default}}
.row::before{{content:"";position:absolute;left:0;top:-1px;height:1px;width:100%;background:linear-gradient(90deg,var(--c),var(--o),var(--g));transform:scaleX(0);transform-origin:left;transition:transform .8s var(--ease)}}
.row:hover::before,.row.act::before{{transform:scaleX(1)}}.row:focus-visible{{outline:none}}.row:focus-visible::before{{transform:scaleX(1);height:2px}}.row.act .n{{color:var(--g)}}.row.act h3,.row.act p{{transform:translateX(10px)}}.row.act p{{color:var(--soft)}}.row.act .ar{{transform:none;color:var(--o)}}
.row .n{{font:500 14px 'Space Grotesk';color:var(--mut);padding-top:8px;transition:color .4s}}.row:hover .n{{color:var(--g)}}
.row h3{{font-size:clamp(22px,2vw,30px);letter-spacing:-.02em;line-height:1.15;transition:transform .6s var(--ease),color .4s}}.row:hover h3{{transform:translateX(10px)}}
.row p{{margin:10px 0 0;color:var(--mut);font-size:15.5px;max-width:520px;transition:transform .6s var(--ease),color .4s}}.row:hover p{{transform:translateX(10px);color:var(--soft)}}
.row .ar{{padding-top:8px;color:var(--mut);transform:rotate(-45deg);transition:transform .6s var(--ease),color .4s}}.row:hover .ar{{transform:none;color:var(--o)}}
.sh{{margin-bottom:46px}}.sh p{{color:var(--mut);margin:20px 0 0;max-width:480px}}
</style>
<section class="sec" id="servizi" data-shape="2" data-side="1" data-dim=".28"><div class="wrap"><div class="col">
<div class="sh">{lab(x["lab"][0])}<h2 class="h2 rv" aria-label="{e(t["s_title"])}">{head_split(t["s_title"])}</h2><p class="rv">{e(t["s_sub"])}</p></div>
<ol class="svl">{rows}</ol>
</div></div></section>

<style>
.stl{{list-style:none;margin:0;padding:0;position:relative}}
.stl::before{{content:"";position:absolute;left:27px;top:10px;bottom:10px;width:1px;background:var(--line)}}
.stl .pr{{position:absolute;left:27px;top:10px;width:1px;height:calc(100% - 20px);background:linear-gradient(var(--c),var(--o),var(--g));transform-origin:top;transform:scaleY(var(--k,0));box-shadow:0 0 12px var(--o)}}
.st{{position:relative;display:grid;grid-template-columns:56px minmax(0,1fr);gap:22px;padding:0 0 42px}}
.st:last-child{{padding-bottom:0}}
.sn{{position:relative;width:56px;height:56px;border-radius:50%;display:grid;place-items:center;font:600 20px 'Space Grotesk';background:#0c0d12;box-shadow:inset 0 0 0 1px var(--line);transition:box-shadow .6s,color .6s}}
.st.lit .sn{{box-shadow:inset 0 0 0 1px var(--o),0 0 24px rgba(255,107,53,.45);color:var(--g)}}
.st h3{{font-size:clamp(22px,2vw,28px);letter-spacing:-.02em;margin:12px 0 8px}}.st p{{margin:0;color:var(--mut);max-width:460px}}
</style>
<section class="sec R" id="metodo" data-shape="3" data-side="-1" data-dim=".3"><div class="wrap"><div class="col">
<div class="sh">{lab(x["lab"][1])}<h2 class="h2 rv" aria-label="{e(t["m_title"])}">{head_split(t["m_title"])}</h2><p class="rv">{e(t["m_sub"])}</p></div>
<ol class="stl"><span class="pr" id="trk" aria-hidden="true"></span>{steps}</ol>
</div></div></section>

<style>
.wyl{{list-style:none;margin:0;padding:0;display:grid;gap:0}}
.wy{{padding:28px 0;border-top:1px solid var(--line)}}.wy:last-child{{border-bottom:1px solid var(--line)}}
.wy h3{{font-size:clamp(24px,2.3vw,34px);letter-spacing:-.025em}}.wy p{{margin:10px 0 0;color:var(--mut);max-width:500px}}
</style>
<section class="sec" id="perche" data-shape="4" data-side="1" data-dim=".3"><div class="wrap"><div class="col">
<div class="sh">{lab(x["lab"][2])}<h2 class="h2 rv" aria-label="{e(t["w_title"])}">{head_split(t["w_title"])}</h2></div>
<ul class="wyl">{why}</ul>
</div></div></section>

<style>
.ct{{min-height:100vh;min-height:100svh;display:flex;align-items:flex-end;padding:52vh 0 80px;text-align:center}}
.ct .h2{{font-size:clamp(44px,8vw,128px);line-height:.95;letter-spacing:-.05em;max-width:1200px;margin:0 auto}}
.ct .sub{{max-width:560px;margin:26px auto 0;font-size:18px;color:var(--soft)}}
.cl{{display:flex;justify-content:center;flex-wrap:wrap;gap:12px;margin-top:40px}}
.raw{{margin-top:26px;display:flex;justify-content:center;flex-wrap:wrap;gap:8px 12px}}
.cp{{position:relative;display:inline-flex;align-items:center;gap:10px;background:none;border:0;color:var(--mut);font:500 15px Inter,sans-serif;padding:8px 14px;border-radius:999px;cursor:pointer;white-space:nowrap;transition:color .3s,box-shadow .3s}}
.cp i{{font-style:normal;font-size:11.5px;font-weight:600;color:var(--g);opacity:0;transform:translateX(-6px);transition:opacity .3s,transform .4s var(--ease)}}
.cp:hover,.cp:focus-visible{{color:var(--ink);box-shadow:inset 0 0 0 1px var(--line)}}.cp:hover i,.cp:focus-visible i{{opacity:1;transform:none}}
.toast{{position:fixed;left:50%;bottom:28px;z-index:95;transform:translate(-50%,20px);opacity:0;padding:12px 20px;border-radius:999px;background:var(--ink);color:#0b0b0f;font:600 14px Inter,sans-serif;transition:opacity .35s,transform .5s var(--ease);pointer-events:none}}.toast.on{{opacity:1;transform:translate(-50%,0)}}
.ct .lab{{justify-content:center}}
@media(max-width:520px){{.ct{{padding-top:48vh}}.cl .btn{{width:100%}}}}
</style>
<section class="ct" id="contatti" data-shape="5" data-side="0" data-dim="1" data-y=".48"><div class="wrap" style="width:100%">
{lab(x["lab"][3])}
<h2 class="h2 rv" aria-label="{e(x["c_big"])}">{head_split(x["c_big"])}</h2>
<p class="sub rv">{e(t["c_sub"])}</p>
<div class="cl rv"><a class="btn bp mag" href="{amail}">{ic("mail")}<span>{e(w["audit"])}</span></a><a class="btn bs mag" href="mailto:{EMAIL}">{ic("mail")}<span>{e(t["c_mail"])}</span></a><a class="btn bs mag" href="tel:{PHONE}">{ic("phone")}<span>{e(t["c_tel"])}</span></a><a class="btn bs mag" href="https://wa.me/{PHONE[1:]}" rel="noopener">{ic("chat")}<span>{e(t["c_wa"])}</span></a></div>
<div class="raw rv"><button class="cp" data-v="{EMAIL}" type="button">{EMAIL}<i>{e(dd["copy"])}</i></button><button class="cp" data-v="{PHONE_TXT}" type="button">{PHONE_TXT}<i>{e(dd["copy"])}</i></button></div><div class="toast" id="toast" role="status" aria-live="polite"></div>
</div></section>
</main>

<style>
footer{{border-top:1px solid var(--line);font-size:14.5px;color:var(--mut);background:rgba(6,7,11,.75)}}
.fw{{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:28px;padding-top:44px;padding-bottom:30px}}footer .logo{{height:46px}}
.fi{{display:grid;gap:3px;text-align:right}}.fi b{{color:var(--ink);font-weight:600}}
.fb{{border-top:1px solid var(--line);padding-top:18px;padding-bottom:26px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px 24px;font-size:13px}}
.fl{{display:flex;gap:4px;flex-wrap:wrap}}.fl a{{text-decoration:none;padding:4px 10px;border-radius:8px;font-weight:600}}.fl a:hover,.fl a[aria-current]{{color:var(--g)}}
@media(max-width:700px){{.fi{{text-align:left}}}}
.wm-big{{display:flex;justify-content:center;font:700 clamp(54px,15.5vw,250px)/.82 'Space Grotesk',sans-serif;letter-spacing:-.06em;padding:clamp(30px,5vw,70px) 0 0;overflow:hidden;user-select:none}}
.wm-big span{{color:transparent;-webkit-text-stroke:1px rgba(246,239,230,.16);background:linear-gradient(100deg,var(--c),var(--o),var(--g)) no-repeat;background-size:var(--wf,0%) 100%;-webkit-background-clip:text;background-clip:text;transition:background-size 1.6s var(--ease)}}
.wm-big .n9{{-webkit-text-stroke-color:rgba(255,107,53,.45)}}
.wm-big.in span{{--wf:100%}}
.totop{{text-decoration:none;font-weight:600;color:var(--ink);padding:4px 10px;border-radius:8px}}.totop:hover{{color:var(--g)}}
footer a:not(.totop):not(.btn){{background:linear-gradient(currentColor,currentColor) 0 100%/0 1px no-repeat;transition:background-size .5s var(--ease),color .3s}}footer a:not(.totop):hover{{background-size:100% 1px}}
.lk{{background:linear-gradient(var(--g),var(--g)) 0 100%/0 1px no-repeat;transition:background-size .5s var(--ease),color .3s}}.lk:hover{{background-size:100% 1px}}
</style>
<footer><div class="wm-big" aria-hidden="true"><span>SUPERNOVA</span><span class="n9">99</span></div><div class="wrap fw">{logo("d", "#06070B", dark=True)}<div class="fi"><b>{e(t["f_role"])}</b><span>{e(t["f_place"])}</span><span>{piva}</span></div></div>
<div class="wrap fb"><span>© <span id="yr">2026</span> Supernova99 · {e(t["f_privacy"])} · <a href="privacy.html">{e(w["priv"])}</a></span>
<a class="totop" href="#top">↑ {e(dd["top"])}</a><nav class="fl" aria-label="{e(t["f_lang"])}">{"".join(f'<a href="{lh(l)}" hreflang="{l}" lang="{l}"{cur if l==lang else ""}>{LNAME[l]}</a>' for l in LANGS)}</nav></div></footer>

<script type="module" src="{depth}js/app.js"></script>
<script>
{{
const R=document.documentElement,reduce=matchMedia('(prefers-reduced-motion: reduce)').matches,fine=matchMedia('(hover:hover) and (pointer:fine)').matches;
document.getElementById('yr').textContent=new Date().getFullYear();
const go=()=>R.classList.add('go');setTimeout(go,350);
const ck=document.getElementById('clock');const tick=()=>{{try{{ck.textContent=new Intl.DateTimeFormat('it-IT',{{hour:'2-digit',minute:'2-digit',timeZone:'Europe/Rome'}}).format(new Date())}}catch(e){{}}}};tick();setInterval(tick,15000);
const toast=document.getElementById('toast');document.querySelectorAll('.cp').forEach(b=>b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(b.dataset.v);toast.textContent='{e(dd["copied"])} · '+b.dataset.v;toast.classList.add('on');setTimeout(()=>toast.classList.remove('on'),1800)}}catch(e){{location.href=(b.dataset.v.includes('@')?'mailto:':'tel:')+b.dataset.v.replace(/\\s/g,'')}}}}));
new IntersectionObserver((es,o)=>es.forEach(x=>{{if(x.isIntersecting){{x.target.classList.add('in');o.unobserve(x.target)}}}}),{{threshold:.4}}).observe(document.querySelector('.wm-big'));
const kk=document.querySelector('.kick span');if(kk&&!reduce){{const fin=kk.textContent,ch='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789#%&*+';let f=0;const tot=fin.length;const iv=setInterval(()=>{{f++;kk.textContent=[...fin].map((c,i)=>c===' '?' ':i<f*1.4-8?c:ch[Math.floor(Math.random()*ch.length)]).join('');if(f*1.4-8>tot){{clearInterval(iv);kk.textContent=fin}}}},38)}}
const idx=[...document.querySelectorAll('.idx li')];const sio=new IntersectionObserver(es=>es.forEach(x=>{{if(x.isIntersecting)idx.forEach(l=>l.classList.toggle('on',l.dataset.for===x.target.id))}}),{{rootMargin:'-45% 0px -45% 0px'}});
['hero','servizi','metodo','perche','contatti'].forEach(id=>{{const el=document.getElementById(id);if(el)sio.observe(el)}});
const rows=[...document.querySelectorAll('.row')],svl=document.querySelector('.svl');
const setRow=i=>{{rows.forEach((r,j)=>r.classList.toggle('act',j===i));dispatchEvent(new CustomEvent('nova:row',{{detail:i}}))}};
rows.forEach((r,i)=>{{r.addEventListener('focus',()=>setRow(i));r.addEventListener('blur',()=>setTimeout(()=>{{if(!svl.contains(document.activeElement))setRow(-1)}},0))}});
if(fine){{rows.forEach((r,i)=>r.addEventListener('pointerenter',()=>{{setRow(i);dispatchEvent(new CustomEvent('nova:hover',{{detail:1}}))}}));svl.addEventListener('pointerleave',()=>{{setRow(-1);dispatchEvent(new CustomEvent('nova:hover',{{detail:0}}))}})}}
else{{const rio=new IntersectionObserver(es=>es.forEach(x=>{{if(x.isIntersecting)setRow(rows.indexOf(x.target))}}),{{rootMargin:'-35% 0px -50% 0px'}});rows.forEach(r=>rio.observe(r));
new IntersectionObserver(es=>es.forEach(x=>{{if(!x.isIntersecting)setRow(-1)}})).observe(svl)}}
if(!window.WebGLRenderingContext)R.classList.add('no3d');
const top=document.getElementById('top'),trk=document.getElementById('trk'),stl=trk.parentNode,sts=[...document.querySelectorAll('.st')];
const mrs=[...document.querySelectorAll('.mr')];let off=0,last=scrollY,v=0,ly=scrollY;
function frame(){{
  const y=scrollY;top.classList.toggle('sc',y>30);
  if(Math.abs(y-ly)>6){{top.classList.toggle('hide',y>ly&&y>innerHeight*.8);ly=y}}
  const r=stl.getBoundingClientRect();const k=Math.min(1,Math.max(0,(innerHeight*.6-r.top)/r.height));trk.style.setProperty('--k',k.toFixed(3));
  sts.forEach(s=>s.classList.toggle('lit',s.getBoundingClientRect().top<innerHeight*.6));
  v+=((y-last)-v)*.12;last=y;off+=(reduce?0:.8)+Math.abs(v)*.5;
  mrs.forEach(m=>{{const w=m.scrollWidth/3,d=+m.dataset.dir,x=off%w;m.style.transform='translateX('+(d<0?-x:x-w)+'px) skewX('+Math.max(-14,Math.min(14,-v*.5)).toFixed(2)+'deg)'}});
  requestAnimationFrame(frame);
}}
requestAnimationFrame(frame);
const io=new IntersectionObserver(es=>es.forEach(x=>{{if(x.isIntersecting){{x.target.classList.add('in');io.unobserve(x.target)}}}}),{{threshold:.2,rootMargin:'0px 0px -8% 0px'}});
document.querySelectorAll('.rv').forEach((el,i)=>{{if(el.classList.contains('row')||el.classList.contains('wy')||el.classList.contains('st'))el.style.setProperty('--d',(([...el.parentNode.children].indexOf(el))%6)*70+'ms');io.observe(el)}});
addEventListener('click',ev=>{{if(!ev.target.closest('a,button,summary,nav'))dispatchEvent(new CustomEvent('nova:burst'))}});
if(fine&&!reduce){{
  const c=document.getElementById('cur'),dt=document.getElementById('cdot');let cx=innerWidth/2,cy=innerHeight/2,tx=cx,ty=cy;
  addEventListener('pointermove',e=>{{tx=e.clientX;ty=e.clientY;c.classList.add('on');dt.classList.add('on');dt.style.transform='translate('+tx+'px,'+ty+'px)'}});
  document.addEventListener('pointerleave',()=>{{c.classList.remove('on');dt.classList.remove('on')}});
  (function cl(){{cx+=(tx-cx)*.18;cy+=(ty-cy)*.18;c.style.transform='translate('+cx+'px,'+cy+'px)';requestAnimationFrame(cl)}})();
  document.querySelectorAll('.btn').forEach(a=>{{a.addEventListener('pointerenter',()=>{{c.classList.add('btn-on');dt.classList.add('btn-on')}});a.addEventListener('pointerleave',()=>{{c.classList.remove('btn-on');dt.classList.remove('btn-on')}})}});
  document.querySelectorAll('a:not(.btn),summary,.row,.case,.cp').forEach(a=>{{a.addEventListener('pointerenter',()=>c.classList.add('big'));a.addEventListener('pointerleave',()=>c.classList.remove('big'))}});
  document.querySelectorAll('.mag').forEach(b=>{{
    b.addEventListener('pointermove',e=>{{const r=b.getBoundingClientRect();b.style.transform='translate('+((e.clientX-r.left-r.width/2)*.3)+'px,'+((e.clientY-r.top-r.height/2)*.4)+'px)'}});
    b.addEventListener('pointerleave',()=>{{b.style.transform=''}});
  }});
}}
const lg=document.querySelector('.lg');document.addEventListener('click',ev=>{{if(lg.open&&!lg.contains(ev.target))lg.open=false}});
document.addEventListener('keydown',ev=>{{if(ev.key==='Escape')lg.open=false}});
}}
</script>
</body>
</html>
'''

def write_pages(out=OUT):
    for l in LANGS:
        d = out if l == "it" else os.path.join(out, l)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(l))
