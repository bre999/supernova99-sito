# Pagine privacy (4 lingue) e 404.html
import os, html
from common import LANGS, DOMAIN, EMAIL, PIVA, OUT, logo

e = html.escape
HOSTS = {
    "github": dict(svc="GitHub Pages", co="GitHub, Inc.", who="GitHub", url="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement"),
    "cloudflare": dict(svc="Cloudflare Pages", co="Cloudflare, Inc.", who="Cloudflare", url="https://www.cloudflare.com/privacypolicy/"),
}
H = HOSTS["github"]  # impostato da genera.py con --hosting
def texts():
  GH = H['url']; SVC = H['svc']; CO = H['co']; WHO = H['who']
  return {
"it": dict(t="Informativa privacy", up="Ultimo aggiornamento: dicembre 2026", back="Torna al sito", piva="P.IVA", sec=[
 ("Titolare", f"Paolo Brescia, Supernova99, libero professionista, Monopoli (BA), Italia. Email: {EMAIL}."),
 ("Cosa non raccolgo", "Questo sito non usa cookie, non usa strumenti di statistica o di tracciamento e non ha moduli. Caratteri e script sono ospitati sul sito stesso: aprendo la pagina il tuo browser non contatta servizi di terzi."),
 ("Hosting", f'Il sito è ospitato su {SVC} ({CO}). Per la sicurezza e il funzionamento del servizio, {WHO} può registrare dati tecnici delle visite, tra cui l\'indirizzo IP, secondo la <a href="{GH}" rel="noopener">propria informativa</a>. Base giuridica: legittimo interesse alla sicurezza del sito (art. 6.1.f GDPR).'),
 ("Se mi contatti", "Se mi scrivi via email, mi chiami o usi WhatsApp, uso i dati che mi mandi (nome, recapiti, contenuto del messaggio) solo per risponderti e, se lo chiedi, per preparare un preventivo (art. 6.1.b GDPR). Li conservo per il tempo necessario a gestire la richiesta e a rispettare gli obblighi di legge, e non li cedo a terzi. Se usi WhatsApp si applica anche l'informativa di WhatsApp."),
 ("I tuoi diritti", f'Puoi chiedere accesso, rettifica, cancellazione, limitazione, opposizione e portabilità dei tuoi dati (artt. 15-22 GDPR) scrivendo a {EMAIL}. Puoi anche presentare reclamo al <a href="https://www.garanteprivacy.it" rel="noopener">Garante per la protezione dei dati personali</a>.'),
]),
"en": dict(t="Privacy notice", up="Last updated: December 2026", back="Back to the site", piva="VAT no.", sec=[
 ("Controller", f"Paolo Brescia, Supernova99, freelance professional, Monopoli (BA), Italy. Email: {EMAIL}."),
 ("What I don't collect", "This site uses no cookies, no analytics or tracking tools and no forms. Fonts and scripts are hosted on the site itself: opening the page, your browser contacts no third-party services."),
 ("Hosting", f'The site is hosted on {SVC} ({CO}). For the security and operation of the service, {WHO} may log technical visit data, including IP addresses, under <a href="{GH}" rel="noopener">its own privacy statement</a>. Legal basis: legitimate interest in the security of the site (Art. 6(1)(f) GDPR).'),
 ("If you contact me", "If you email me, call me or use WhatsApp, I use the data you send (name, contact details, message) only to reply and, if you ask, to prepare a quote (Art. 6(1)(b) GDPR). I keep it as long as needed to handle the request and meet legal obligations, and I do not share it with third parties. If you use WhatsApp, WhatsApp's privacy policy also applies."),
 ("Your rights", f'You can request access, rectification, erasure, restriction, objection and portability (Arts. 15-22 GDPR) by writing to {EMAIL}. You can also lodge a complaint with the Italian data protection authority, the <a href="https://www.garanteprivacy.it" rel="noopener">Garante per la protezione dei dati personali</a>, or with the authority of your country.'),
]),
"de": dict(t="Datenschutzerklärung", up="Letzte Aktualisierung: Dezember 2026", back="Zurück zur Website", piva="USt-IdNr.", sec=[
 ("Verantwortlicher", f"Paolo Brescia, Supernova99, Freiberufler, Monopoli (BA), Italien. E-Mail: {EMAIL}."),
 ("Was ich nicht erfasse", "Diese Website verwendet keine Cookies, keine Analyse- oder Tracking-Tools und keine Formulare. Schriften und Skripte liegen auf der Website selbst: Beim Öffnen der Seite kontaktiert Ihr Browser keine Dienste Dritter."),
 ("Hosting", f'Die Website wird über {SVC} ({CO}) bereitgestellt. Zur Sicherheit und für den Betrieb des Dienstes kann {WHO} technische Besuchsdaten, einschliesslich IP-Adressen, gemäss <a href="{GH}" rel="noopener">eigener Datenschutzerklärung</a> protokollieren. Rechtsgrundlage: berechtigtes Interesse an der Sicherheit der Website (Art. 6 Abs. 1 lit. f DSGVO).'),
 ("Wenn Sie mich kontaktieren", "Wenn Sie mir eine E-Mail schreiben, mich anrufen oder WhatsApp nutzen, verwende ich Ihre Angaben (Name, Kontaktdaten, Nachricht) nur, um zu antworten und, auf Wunsch, ein Angebot zu erstellen (Art. 6 Abs. 1 lit. b DSGVO). Ich bewahre sie so lange auf, wie es für die Anfrage und gesetzliche Pflichten nötig ist, und gebe sie nicht an Dritte weiter. Bei WhatsApp gilt zusätzlich die Datenschutzerklärung von WhatsApp."),
 ("Ihre Rechte", f'Sie können Auskunft, Berichtigung, Löschung, Einschränkung, Widerspruch und Datenübertragbarkeit (Art. 15-22 DSGVO) verlangen, per E-Mail an {EMAIL}. Sie können sich ausserdem bei der italienischen Datenschutzbehörde, dem <a href="https://www.garanteprivacy.it" rel="noopener">Garante per la protezione dei dati personali</a>, oder bei der Behörde Ihres Landes beschweren.'),
]),
"fr": dict(t="Politique de confidentialité", up="Dernière mise à jour : décembre 2026", back="Retour au site", piva="N° TVA", sec=[
 ("Responsable", f"Paolo Brescia, Supernova99, professionnel indépendant, Monopoli (BA), Italie. E-mail : {EMAIL}."),
 ("Ce que je ne collecte pas", "Ce site n'utilise ni cookies, ni outils de statistiques ou de suivi, ni formulaires. Les polices et les scripts sont hébergés sur le site lui-même : en ouvrant la page, votre navigateur ne contacte aucun service tiers."),
 ("Hébergement", f'Le site est hébergé sur {SVC} ({CO}). Pour la sécurité et le fonctionnement du service, {WHO} peut enregistrer des données techniques de visite, dont l\'adresse IP, selon <a href="{GH}" rel="noopener">sa propre politique de confidentialité</a>. Base juridique : intérêt légitime à la sécurité du site (art. 6.1.f RGPD).'),
 ("Si vous me contactez", "Si vous m'écrivez, m'appelez ou utilisez WhatsApp, j'utilise les données envoyées (nom, coordonnées, message) uniquement pour vous répondre et, si vous le demandez, préparer un devis (art. 6.1.b RGPD). Je les conserve le temps nécessaire au traitement de la demande et aux obligations légales, sans les transmettre à des tiers. Avec WhatsApp, la politique de confidentialité de WhatsApp s'applique également."),
 ("Vos droits", f'Vous pouvez demander l\'accès, la rectification, l\'effacement, la limitation, l\'opposition et la portabilité (art. 15-22 RGPD) en écrivant à {EMAIL}. Vous pouvez aussi déposer une réclamation auprès de l\'autorité italienne, le <a href="https://www.garanteprivacy.it" rel="noopener">Garante per la protezione dei dati personali</a>, ou de l\'autorité de votre pays.'),
]),
}

def privacy(lang):
    p = texts()[lang]; depth = "" if lang == "it" else "../"; fp = depth + "fonts"
    piva = f'{p["piva"]} IT{PIVA}' if PIVA else f'{p["piva"]} ___________'
    secs = "".join(f'<section><h2>{e(h)}</h2><p>{b}</p></section>' for h, b in p["sec"])
    return f'''<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p["t"])} · Supernova99</title><meta name="robots" content="noindex">
<link rel="icon" href="{depth}favicon.svg" type="image/svg+xml">
<style>
@font-face{{font-family:'Space Grotesk';font-weight:300 700;font-display:swap;src:url({fp}/space-grotesk-latin-wght-normal.woff2) format('woff2')}}
@font-face{{font-family:Inter;font-weight:100 900;font-display:swap;src:url({fp}/inter-latin-wght-normal.woff2) format('woff2')}}
@font-face{{font-family:Inter;font-weight:100 900;font-display:swap;src:url({fp}/inter-latin-ext-wght-normal.woff2) format('woff2');unicode-range:U+0100-02AF,U+1E00-1EFF}}
:root{{color-scheme:dark}}*{{box-sizing:border-box}}
body{{margin:0;background:radial-gradient(70% 50% at 80% 0%,#1a0f0c,transparent 60%),#06070B;color:#F6EFE6;font:17px/1.7 Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}}
.w{{max-width:760px;margin:0 auto;padding:40px 24px 80px}}.logo{{height:44px;display:block}}
h1{{font:600 clamp(36px,6vw,60px)/1.05 'Space Grotesk',sans-serif;letter-spacing:-.035em;margin:56px 0 8px}}
.up{{color:#9AA3B2;font-size:14px;margin:0 0 40px}}
section{{padding:24px 0;border-top:1px solid rgba(246,239,230,.12)}}
h2{{font:600 22px 'Space Grotesk',sans-serif;margin:0 0 8px;letter-spacing:-.01em}}p{{margin:0;color:#CFC8BF}}
a{{color:#FFBA08}}.bk{{display:inline-flex;margin-top:40px;color:#F6EFE6;text-decoration:none;font-weight:600;padding:14px 26px;border-radius:999px;box-shadow:inset 0 0 0 1px rgba(246,239,230,.3)}}.bk:hover{{color:#FFBA08;box-shadow:inset 0 0 0 1px #FFBA08}}
.ft{{margin-top:56px;color:#9AA3B2;font-size:14px}}
</style></head><body><main class="w">
<a href="./" aria-label="Supernova99">{logo("p", "#06070B", dark=True)}</a>
<h1>{e(p["t"])}</h1><p class="up">{e(p["up"])}</p>
{secs}
<a class="bk" href="./">← {e(p["back"])}</a>
<p class="ft">Supernova99 di Paolo Brescia · {piva}</p>
</main></body></html>
'''


def write_extra(out=OUT):
    for l in LANGS:
        d = out if l == "it" else os.path.join(out, l)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "privacy.html"), "w", encoding="utf-8").write(privacy(l))
    open(os.path.join(out, "404.html"), "w", encoding="utf-8").write(PAGE_404)

PAGE_404 = f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>404 · Supernova99</title><meta name="robots" content="noindex">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>@font-face{{font-family:'Space Grotesk';font-weight:300 700;src:url(/fonts/space-grotesk-latin-wght-normal.woff2) format('woff2')}}
body{{margin:0;min-height:100vh;display:grid;place-items:center;text-align:center;background:radial-gradient(50% 50% at 50% 40%,#2a1408,#06070B 70%);color:#F6EFE6;font:17px/1.6 system-ui,sans-serif}}
h1{{font:600 clamp(90px,20vw,200px)/1 'Space Grotesk',sans-serif;letter-spacing:-.06em;margin:0;background:linear-gradient(100deg,#E63946,#FF6B35,#FFBA08);-webkit-background-clip:text;background-clip:text;color:transparent}}
p{{color:#CFC8BF;margin:12px 0 28px}}a{{color:#06070B;background:#F6EFE6;text-decoration:none;font-weight:600;padding:14px 28px;border-radius:999px;display:inline-block}}</style></head>
<body><div><h1>404</h1><p>Pagina non trovata · Page not found · Seite nicht gefunden · Page introuvable</p><a href="/">supernova99.it</a></div></body></html>
'''
