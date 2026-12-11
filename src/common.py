# Dati comuni del sito Supernova99: contatti, testi base, icone, logo, favicon
import json, os, html

# il sito generato va nella cartella che contiene src/ (la radice del repository)
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN = "https://supernova99.it"
EMAIL = "paolo@supernova99.it"
PHONE_TXT = "+39 393 107 5428"
PHONE = "+393931075428"
PIVA = "09172000722"
LANGS = ["it", "en", "de", "fr"]
LNAME = {"it": "Italiano", "en": "English", "de": "Deutsch", "fr": "Français"}

ICON = {
 "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
 "wrench": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
 "layers": '<path d="M12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
 "box": '<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5"/><path d="M12 22V12"/>',
 "globe": '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
 "buoy": '<circle cx="12" cy="12" r="10"/><path d="m4.93 4.93 4.24 4.24"/><path d="m14.83 9.17 4.24-4.24"/><path d="m14.83 14.83 4.24 4.24"/><path d="m9.17 14.83-4.24 4.24"/><circle cx="12" cy="12" r="4"/>',
 "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 "chat": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2z"/>',
 "pin": '<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
 "mail": '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
 "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
 "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
 "lang": '<path d="m5 8 6 6"/><path d="m4 14 6-6 2-3"/><path d="M2 5h12"/><path d="M7 2h1"/><path d="m22 22-5-10-5 10"/><path d="M14 18h6"/>',
}
def ic(name, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>'

T = {
"it": dict(
 title="Supernova99 · Consulenza IT e sviluppo software · Paolo Brescia",
 desc="Audit tecnici, sistemazione di siti ed e-commerce, software gestionale su misura e configuratori 3D. Paolo Brescia, consulente IT e sviluppatore a Monopoli (Puglia).",
 nav=["Servizi", "Metodo", "Contatti"], cta="Scrivimi",
 kicker="Consulenza IT e sviluppo software",
 h1a="Siti, e-commerce e software su misura.", h1b="Fatti bene, spiegati chiari.",
 sub="Sono Paolo Brescia, consulente IT e sviluppatore. Trovo cosa non va, ti dico quanto costa sistemarlo e lo sistemo. Parli sempre con chi scrive il codice.",
 cta2="Cosa faccio",
 chips=["Monopoli, Puglia", "Anche da remoto", "Oltre 5 anni di esperienza"],
 s_title="Cosa faccio", s_sub="Dal controllo di un sito che esiste già al software costruito da zero.",
 services=[
  ("search", "Audit tecnico", "Controllo il sito su sei fronti: usabilità, velocità, sicurezza, accessibilità, SEO e automazioni di marketing. Ricevi un rapporto con i problemi in ordine di priorità e il costo per risolverli."),
  ("wrench", "Sistemazione di siti ed e-commerce", "Prendo in carico siti già online: correggo gli errori, aggiorno, metto in sicurezza e rendo tutto più veloce. Senza rifare da capo quello che funziona."),
  ("layers", "Software su misura", "Gestionali, magazzino, app web installabili su computer e telefono: strumenti costruiti su come lavora la tua azienda, non il contrario."),
  ("box", "Configuratori 3D", "Anteprime interattive nel browser che mostrano al cliente il prodotto mentre lo sceglie: colori, materiali, dettagli."),
  ("globe", "Visibilità su Google e sulle IA", "Struttura, contenuti e dati del sito messi in ordine perché i motori di ricerca lo trovino e gli assistenti IA lo citino."),
  ("buoy", "Assistenza continuativa", "Un monte ore annuale per aggiornamenti, piccoli interventi e urgenze. Sai sempre a chi scrivere e quanto spendi."),
 ],
 m_title="Come lavoro", m_sub="Quattro passaggi, nessuna sorpresa.",
 steps=[
  ("Analisi", "Studio il sito o il problema e ti consegno un quadro scritto di cosa funziona e cosa no."),
  ("Proposta", "Un preventivo diviso in fasi, con prezzi chiari. Decidi tu da dove partire."),
  ("Realizzazione", "Lavoro sulla fase concordata e ti aggiorno strada facendo, in parole semplici."),
  ("Assistenza", "Dopo la consegna resto il tuo riferimento per aggiornamenti e nuove esigenze."),
 ],
 w_title="Perché con me",
 why=[
  ("user", "Un solo referente", "Niente centralini né passaggi di mano: chi ti risponde è chi fa il lavoro."),
  ("chat", "Spiegazioni senza gergo", "Ti dico cosa non va e perché conta, così puoi decidere davvero."),
  ("pin", "Vicino o a distanza", "Base a Monopoli, in Puglia. Per lavorare insieme basta anche solo una connessione."),
 ],
 c_title="Parliamo del tuo progetto",
 c_sub="Raccontami cosa ti serve, anche in due righe. Ti risponde direttamente Paolo.",
 c_mail="Scrivi un'email", c_tel="Chiama", c_wa="WhatsApp",
 f_role="Supernova99 di Paolo Brescia · Libero professionista",
 f_place="Monopoli (BA), Italia", f_piva="P.IVA",
 f_privacy="Questo sito non usa cookie e non traccia i visitatori.",
 f_lang="Lingua",
 skip="Vai al contenuto",
),
"en": dict(
 title="Supernova99 · IT consulting and software development · Paolo Brescia",
 desc="Technical audits, website and e-commerce fixes, custom business software and 3D configurators. Paolo Brescia, IT consultant and developer based in Monopoli, Italy.",
 nav=["Services", "Process", "Contact"], cta="Get in touch",
 kicker="IT consulting and software development",
 h1a="Websites, e-commerce and custom software.", h1b="Built right, explained clearly.",
 sub="I'm Paolo Brescia, an IT consultant and developer. I find what's wrong, tell you what it costs to fix, and fix it. You always talk to the person writing the code.",
 cta2="What I do",
 chips=["Monopoli, Italy", "Remote-friendly", "5+ years of experience"],
 s_title="What I do", s_sub="From checking a site you already have to software built from scratch.",
 services=[
  ("search", "Technical audit", "I check your site on six fronts: usability, speed, security, accessibility, SEO and marketing automation. You get a report with issues ranked by priority and the cost of fixing them."),
  ("wrench", "Website and e-commerce fixes", "I take over sites that are already live: fix errors, update, secure and speed everything up. No starting over on what already works."),
  ("layers", "Custom software", "Management tools, inventory, web apps you can install on desktop and phone: built around how your business works, not the other way round."),
  ("box", "3D configurators", "Interactive in-browser previews that show customers the product as they configure it: colours, materials, details."),
  ("globe", "Visibility on Google and AI", "Your site's structure, content and data put in order so search engines find it and AI assistants cite it."),
  ("buoy", "Ongoing support", "A yearly block of hours for updates, small changes and urgent issues. You always know who to write to and what you'll spend."),
 ],
 m_title="How I work", m_sub="Four steps, no surprises.",
 steps=[
  ("Analysis", "I study the site or the problem and hand you a written picture of what works and what doesn't."),
  ("Proposal", "A quote split into phases with clear prices. You decide where to start."),
  ("Delivery", "I work on the agreed phase and keep you updated along the way, in plain language."),
  ("Support", "After delivery I stay your point of contact for updates and new needs."),
 ],
 w_title="Why work with me",
 why=[
  ("user", "One point of contact", "No call centres, no hand-offs: the person who answers is the person doing the work."),
  ("chat", "No jargon", "I tell you what's wrong and why it matters, so you can make a real decision."),
  ("pin", "Local or remote", "Based in Monopoli, in Puglia, Italy. All we need to work together is an internet connection."),
 ],
 c_title="Let's talk about your project",
 c_sub="Tell me what you need, even in two lines. Paolo answers you directly.",
 c_mail="Send an email", c_tel="Call", c_wa="WhatsApp",
 f_role="Supernova99 di Paolo Brescia · Freelance professional",
 f_place="Monopoli (BA), Italy", f_piva="VAT no.",
 f_privacy="This site uses no cookies and does not track visitors.",
 f_lang="Language",
 skip="Skip to content",
),
"de": dict(
 title="Supernova99 · IT-Beratung und Softwareentwicklung · Paolo Brescia",
 desc="Technische Audits, Optimierung von Websites und Onlineshops, individuelle Business-Software und 3D-Konfiguratoren. Paolo Brescia, IT-Berater und Entwickler aus Monopoli, Italien.",
 nav=["Leistungen", "Ablauf", "Kontakt"], cta="Kontakt aufnehmen",
 kicker="IT-Beratung und Softwareentwicklung",
 h1a="Websites, Onlineshops und Software nach Mass.", h1b="Sauber umgesetzt, klar erklärt.",
 sub="Ich bin Paolo Brescia, IT-Berater und Entwickler. Ich finde, was nicht funktioniert, sage Ihnen, was die Behebung kostet, und setze sie um. Sie sprechen immer direkt mit dem, der den Code schreibt.",
 cta2="Meine Leistungen",
 chips=["Monopoli, Italien", "Auch aus der Ferne", "Über 5 Jahre Erfahrung"],
 s_title="Meine Leistungen", s_sub="Von der Prüfung einer bestehenden Website bis zur Software von Grund auf.",
 services=[
  ("search", "Technisches Audit", "Ich prüfe Ihre Website in sechs Bereichen: Benutzerfreundlichkeit, Geschwindigkeit, Sicherheit, Barrierefreiheit, SEO und Marketing-Automatisierung. Sie erhalten einen Bericht mit priorisierten Problemen und den Kosten für deren Behebung."),
  ("wrench", "Optimierung von Websites und Onlineshops", "Ich übernehme bestehende Websites: Fehler beheben, aktualisieren, absichern und beschleunigen. Was funktioniert, bleibt."),
  ("layers", "Software nach Mass", "Verwaltungs- und Lagersoftware, Web-Apps für Computer und Smartphone: gebaut für die Arbeitsweise Ihres Unternehmens, nicht umgekehrt."),
  ("box", "3D-Konfiguratoren", "Interaktive Vorschauen im Browser, die Ihren Kunden das Produkt zeigen, während sie es zusammenstellen: Farben, Materialien, Details."),
  ("globe", "Sichtbarkeit bei Google und KI", "Struktur, Inhalte und Daten Ihrer Website so geordnet, dass Suchmaschinen sie finden und KI-Assistenten sie zitieren."),
  ("buoy", "Laufende Betreuung", "Ein jährliches Stundenkontingent für Updates, kleine Anpassungen und dringende Fälle. Sie wissen immer, an wen Sie sich wenden und was es kostet."),
 ],
 m_title="So arbeite ich", m_sub="Vier Schritte, keine Überraschungen.",
 steps=[
  ("Analyse", "Ich untersuche die Website oder das Problem und gebe Ihnen eine schriftliche Übersicht: was funktioniert und was nicht."),
  ("Angebot", "Ein Angebot in Phasen mit klaren Preisen. Sie entscheiden, womit wir beginnen."),
  ("Umsetzung", "Ich arbeite an der vereinbarten Phase und halte Sie verständlich auf dem Laufenden."),
  ("Betreuung", "Nach der Übergabe bleibe ich Ihr Ansprechpartner für Updates und neue Anforderungen."),
 ],
 w_title="Warum mit mir",
 why=[
  ("user", "Ein Ansprechpartner", "Keine Hotline, keine Weitergabe: Wer Ihnen antwortet, macht auch die Arbeit."),
  ("chat", "Ohne Fachchinesisch", "Ich erkläre, was nicht stimmt und warum es wichtig ist, damit Sie wirklich entscheiden können."),
  ("pin", "Vor Ort oder aus der Ferne", "Mein Sitz ist Monopoli in Apulien, Italien. Für die Zusammenarbeit genügt eine Internetverbindung."),
 ],
 c_title="Sprechen wir über Ihr Projekt",
 c_sub="Schreiben Sie mir, was Sie brauchen, gern auch nur in zwei Zeilen. Paolo antwortet Ihnen persönlich.",
 c_mail="E-Mail schreiben", c_tel="Anrufen", c_wa="WhatsApp",
 f_role="Supernova99 di Paolo Brescia · Freiberufler",
 f_place="Monopoli (BA), Italien", f_piva="USt-IdNr.",
 f_privacy="Diese Website verwendet keine Cookies und erfasst keine Besucherdaten.",
 f_lang="Sprache",
 skip="Zum Inhalt springen",
),
"fr": dict(
 title="Supernova99 · Conseil informatique et développement logiciel · Paolo Brescia",
 desc="Audits techniques, remise en ordre de sites et de boutiques en ligne, logiciels de gestion sur mesure et configurateurs 3D. Paolo Brescia, consultant informatique et développeur à Monopoli, Italie.",
 nav=["Services", "Méthode", "Contact"], cta="Me contacter",
 kicker="Conseil informatique et développement logiciel",
 h1a="Sites, boutiques en ligne et logiciels sur mesure.", h1b="Bien faits, clairement expliqués.",
 sub="Je suis Paolo Brescia, consultant informatique et développeur. Je trouve ce qui ne va pas, je vous dis combien coûte la correction, et je la réalise. Vous parlez toujours à la personne qui écrit le code.",
 cta2="Ce que je fais",
 chips=["Monopoli, Italie", "Aussi à distance", "Plus de 5 ans d'expérience"],
 s_title="Ce que je fais", s_sub="De l'analyse d'un site existant au logiciel construit de zéro.",
 services=[
  ("search", "Audit technique", "J'examine votre site sur six axes : ergonomie, vitesse, sécurité, accessibilité, SEO et automatisation marketing. Vous recevez un rapport avec les problèmes classés par priorité et le coût de leur correction."),
  ("wrench", "Remise en ordre de sites et boutiques", "Je reprends des sites déjà en ligne : je corrige les erreurs, je mets à jour, je sécurise et j'accélère. Sans refaire ce qui fonctionne."),
  ("layers", "Logiciels sur mesure", "Gestion, stocks, applications web installables sur ordinateur et téléphone : des outils pensés pour votre façon de travailler, et non l'inverse."),
  ("box", "Configurateurs 3D", "Des aperçus interactifs dans le navigateur qui montrent le produit au client pendant qu'il le compose : couleurs, matières, détails."),
  ("globe", "Visibilité sur Google et les IA", "Structure, contenus et données du site organisés pour que les moteurs de recherche le trouvent et que les assistants IA le citent."),
  ("buoy", "Suivi continu", "Un forfait d'heures annuel pour les mises à jour, les petites modifications et les urgences. Vous savez toujours à qui écrire et combien vous dépensez."),
 ],
 m_title="Ma méthode", m_sub="Quatre étapes, aucune surprise.",
 steps=[
  ("Analyse", "J'étudie le site ou le problème et je vous remets un état des lieux écrit : ce qui marche et ce qui ne marche pas."),
  ("Proposition", "Un devis découpé en phases, aux prix clairs. Vous choisissez par où commencer."),
  ("Réalisation", "Je travaille sur la phase convenue et je vous tiens informé, en termes simples."),
  ("Suivi", "Après la livraison, je reste votre interlocuteur pour les mises à jour et les nouveaux besoins."),
 ],
 w_title="Pourquoi moi",
 why=[
  ("user", "Un seul interlocuteur", "Ni standard, ni intermédiaire : celui qui vous répond est celui qui fait le travail."),
  ("chat", "Sans jargon", "Je vous explique ce qui ne va pas et pourquoi c'est important, pour que vous puissiez vraiment décider."),
  ("pin", "Sur place ou à distance", "Basé à Monopoli, dans les Pouilles, en Italie. Une connexion internet suffit pour travailler ensemble."),
 ],
 c_title="Parlons de votre projet",
 c_sub="Dites-moi ce dont vous avez besoin, même en deux lignes. Paolo vous répond personnellement.",
 c_mail="Envoyer un e-mail", c_tel="Appeler", c_wa="WhatsApp",
 f_role="Supernova99 di Paolo Brescia · Professionnel indépendant",
 f_place="Monopoli (BA), Italie", f_piva="N° TVA",
 f_privacy="Ce site n'utilise aucun cookie et ne suit pas les visiteurs.",
 f_lang="Langue",
 skip="Aller au contenu",
),
}

STAR = "M0,-34L7,-12L24,-24L12,-7L34,0L12,7L24,24L7,12L0,34L-7,12L-24,24L-12,7L-34,0L-12,-7L-24,-24L-7,-12Z"
STAR_S = "M0,-38L7,-14L27,-27L14,-7L38,0L14,7L27,27L7,14L0,38L-7,14L-27,27L-14,7L-38,0L-14,-7L-27,-27L-7,-14Z"
CUT = "M0,-16L4,-6L11,-11L6,-4L16,0L6,4L11,11L4,6L0,16L-4,6L-11,11L-6,4L-16,0L-6,-4L-11,-11L-4,-6Z"
INNER = "M0,-10L2.5,-4L7,-7L4,-2.5L10,0L4,2.5L7,7L2.5,4L0,10L-2.5,4L-7,7L-4,2.5L-10,0L-4,-2.5L-7,-7L-2.5,-4Z"

def defs(p):
    return f'''<defs><linearGradient id="{p}m" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF6B35"/><stop offset="1" stop-color="#E63946"/></linearGradient>
<linearGradient id="{p}s" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFBA08"/><stop offset="1" stop-color="#FF6B35"/></linearGradient>
<linearGradient id="{p}i" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFBA08"/><stop offset="1" stop-color="#FFD166"/></linearGradient>
<radialGradient id="{p}c"><stop offset="0" stop-color="#fff"/><stop offset=".4" stop-color="#FFBA08"/><stop offset="1" stop-color="#FF6B35" stop-opacity="0"/></radialGradient></defs>'''

def core(p, cut):
    return f'''<path d="{STAR_S}" fill="url(#{p}s)" opacity=".25" transform="rotate(22.5)"/><path d="{STAR}" fill="url(#{p}m)"/><path d="{CUT}" fill="{cut}"/><path d="{INNER}" fill="url(#{p}i)" opacity=".7"/><circle r="6" fill="url(#{p}c)" opacity=".8"/><circle r="2.5" fill="#FFF8F0"/><circle r="1.2" fill="#fff"/>'''

def logo(p, cut, dark=False):
    navy = "#FFF8F0" if dark else "#1D3557"
    tag = "#9CA3AF" if dark else "#6B7280"
    return f'''<svg class="logo" viewBox="0 0 300 64" role="img" aria-label="Supernova99">{defs(p)}
<g transform="translate(30,32) scale(.4)"><circle r="58" fill="none" stroke="#FF6B35" stroke-width="2.4" opacity=".35"/><g stroke-width="2.4" stroke-linecap="round" opacity=".6"><line y1="-58" y2="-68" stroke="#FF6B35"/><line x1="58" x2="68" stroke="#FFBA08"/><line y1="58" y2="68" stroke="#FF6B35"/><line x1="-58" x2="-68" stroke="#FFBA08"/></g>{core(p, cut)}</g>
<text x="66" y="34" font-family="'Space Grotesk',system-ui,sans-serif" font-weight="700" font-size="25" letter-spacing="2.5" fill="{navy}">SUPERNOVA<tspan fill="#FF6B35" letter-spacing="1">99</tspan></text>
<text x="67" y="50" font-family="Inter,system-ui,sans-serif" font-weight="500" font-size="8.4" letter-spacing="3.2" fill="{tag}">TECH · SOFTWARE · INNOVATION</text></svg>'''

HERO_STAR = f'''<svg class="nova" viewBox="-100 -100 200 200" aria-hidden="true">{defs("h")}
<g class="r1"><circle r="88" fill="none" stroke="#FF6B35" stroke-width=".6" stroke-dasharray="4 8" opacity=".3"/><circle cy="-88" r="2.2" fill="#FFBA08"/></g>
<g class="r2" fill="none" stroke-width="1" stroke-linecap="round"><path d="M0,-74A74,74 0 0,1 64,-37" stroke="#FF6B35" opacity=".45"/><path d="M64,37A74,74 0 0,1 0,74" stroke="#FFBA08" opacity=".45"/><path d="M0,74A74,74 0 0,1 -64,37" stroke="#FF6B35" opacity=".45"/><path d="M-64,-37A74,74 0 0,1 0,-74" stroke="#FFBA08" opacity=".45"/><g stroke="none"><circle cy="-74" r="2" fill="#FF6B35"/><circle cx="64" cy="37" r="2" fill="#FFBA08"/><circle cy="74" r="2" fill="#FF6B35"/><circle cx="-64" cy="-37" r="2" fill="#FFBA08"/></g></g>
<circle r="58" fill="none" stroke="#FF6B35" stroke-width="1.2" opacity=".35"/>
<g stroke-width="1.4" stroke-linecap="round" opacity=".7"><line y1="-58" y2="-66" stroke="#FF6B35"/><line x1="58" x2="66" stroke="#FFBA08"/><line y1="58" y2="66" stroke="#FF6B35"/><line x1="-58" x2="-66" stroke="#FFBA08"/></g>
<g class="r3"><circle r="46" fill="none" stroke="#FFBA08" stroke-width=".9" stroke-dasharray="2 6" opacity=".6"/></g>
<g class="st">{core("h", "#FFF8F0")}</g></svg>'''

FAVICON = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-50 -50 100 100">{defs("f")}<circle r="44" fill="#FFF8F0"/><circle r="40" fill="none" stroke="#FF6B35" stroke-width="2.5" opacity=".5"/><g transform="scale(1.1)">{core("f", "#FFF8F0")}</g></svg>'''


def write_static(out=OUT):
    """favicon.svg, robots.txt e sitemap.xml"""
    with open(os.path.join(out, "favicon.svg"), "w") as f:
        f.write(FAVICON)
    with open(os.path.join(out, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    urls = "".join(f'<url><loc>{DOMAIN}/{"" if l=="it" else l+"/"}</loc>' + "".join(f'<xhtml:link rel="alternate" hreflang="{a}" href="{DOMAIN}/{"" if a=="it" else a+"/"}"/>' for a in LANGS) + '</url>' for l in LANGS)
    with open(os.path.join(out, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}</urlset>\n')
