"""Build the printed notices (Aushang / annonce) of ValaisIT.ch.

Makes 8 A4 notices with 10 tear-off strips each: the trio and one notice per
character, in German and in French. The character notices also come in A5, with
7 strips and less text, two copies side by side on a landscape A4 sheet. Texts,
colours and pictures follow the website (design-system.md); change them there
first, then here.

    python print/build.py              # HTML + PDF
    python print/build.py --html-only  # HTML only, open it in a browser

HTML goes to print/build/, PDFs to print/pdf/ (neither is in the repository).
The PDFs need Python Playwright with a Chromium browser:
    pip install playwright && python -m playwright install chromium

Fonts come from Google Fonts, as on the site, so rendering needs a network
connection. Offline, pass --fonts DIR with Space Grotesk 700 and Inter
400/500/600/700 as WOFF2 files named like the @fontsource packages
(space-grotesk-latin-700-normal.woff2, inter-latin-400-normal.woff2, ...).
"""
import argparse
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUILD = ROOT / "print" / "build"
OUT = ROOT / "print" / "pdf"

# Colour tokens from css/style.css
PAPER, INK, RED, WHITE = "#F5F3EE", "#16171D", "#C8102E", "#FFFFFF"
DISPLAY = "font-family: 'Space Grotesk', Inter, sans-serif"

PHONE = "079 305 53 50"
NNBSP = "&#8239;"  # narrow no-break space before ? ! : in French

# Sheet sizes in CSS pixels (96 per inch)
A4 = (794, 1123)
A4_LANDSCAPE = (1123, 794)

ORDER = ["bouquetin", "marmotte", "mouton"]
PICTURES = {
    "bouquetin": "site/images/steinbock-laptop.webp",
    "marmotte": "site/images/murmeltier-handy.webp",
    "mouton": "site/images/schaf-tablet.webp",
}

T = {
    "de": {
        "file": "Aushang_Computerhilfe_{}",
        "names": {"trio": "Trio", "bouquetin": "Steinbock", "marmotte": "Murmeltier", "mouton": "Schaf"},
        "kicker": "Guttet, Susten, Leukerbad &amp; Umgebung",
        "h1": f'Lokale Computer<span style="color: {RED}">hilfe</span>',
        "lede": "Ehemaliger PostFinance-Informatiker hilft Ihnen bei Computer, Handy und KI – "
                "geduldig, verständlich und gleich um die Ecke.",
        "lede_a5": "Ehemaliger PostFinance-Informatiker hilft Ihnen geduldig, verständlich und gleich um die Ecke.",
        "more": "Ausserdem",
        "pills": ["Webseiten", "Sicherheit", "Neues Gerät"],
        "modes": "Bei Ihnen zu Hause · Telefon · WhatsApp · Fernwartung",
        "sticker": "Erste Diagnose<br>gratis und unverbindlich",
        "strip": "Computerhilfe",
        "chars": {
            "bouquetin": ("Computer", "Der Computer bockt? Ich bringe ihn zur Vernunft.",
                          "Windows, Office, Fotos, Drucker, Internet und WLAN.",
                          "Ein Steinbock mit mächtigen Hörnern sitzt vor einem Walliser Chalet am Laptop."),
            "marmotte": ("Android-Handy", "Handy im Winterschlaf? Ich wecke es auf.",
                         "Einrichten, verstehen, Apps, WhatsApp, Fotos sichern.",
                         "Ein lachendes Murmeltier mit Sonnenbrille tippt auf der Alpwiese auf einem Handy."),
            "mouton": ("Künstliche Intelligenz", "KI, eine verstrickte Sache? Ich entwirre sie mit Ihnen.",
                       "ChatGPT, Claude &amp; Co. im Alltag nutzen – Schritt für Schritt, ganz ohne Vorkenntnisse.",
                       "Ein Schwarznasenschaf tippt im herbstlichen Lärchenwald auf ein Tablet."),
        },
    },
    "fr": {
        "file": "Annonce_Aide_informatique_{}",
        "names": {"trio": "Trio", "bouquetin": "Bouquetin", "marmotte": "Marmotte", "mouton": "Mouton"},
        "kicker": "Guttet, Susten, Leukerbad &amp; environs",
        "h1": f'<span style="color: {RED}">Aide</span> informatique locale',
        "lede": "Ancien informaticien de PostFinance, je vous aide avec votre ordinateur, votre téléphone "
                "et l’intelligence artificielle – avec patience, en mots simples et à deux pas de chez vous.",
        "lede_a5": "Ancien informaticien de PostFinance, je vous aide avec patience, en mots simples "
                   "et à deux pas de chez vous.",
        "more": "Et aussi",
        "pills": ["Sites web", "Sécurité", "Nouvel appareil"],
        "modes": "Chez vous · Téléphone · WhatsApp · À distance",
        "sticker": "Premier diagnostic<br>gratuit et sans engagement",
        "strip": "Aide informatique",
        "chars": {
            "bouquetin": ("Ordinateur", f"Votre ordinateur vous rend chèvre{NNBSP}? Je le ramène à la raison.",
                          "Windows, Office, photos, imprimante, Internet et Wi-Fi.",
                          "Un bouquetin aux grandes cornes, attablé devant un chalet valaisan, regarde son ordinateur portable."),
            "marmotte": ("Natel Android", f"Votre natel hiberne{NNBSP}? Je le réveille.",
                         "Configuration, prise en main, applications, WhatsApp, sauvegarde des photos.",
                         "Une marmotte hilare à lunettes de soleil pianote sur un smartphone dans un alpage."),
            "mouton": ("Intelligence artificielle", f"L’IA vous embrouille{NNBSP}? Je la détricote avec vous.",
                       "ChatGPT, Claude &amp; Cie au quotidien – maille après maille, sans connaissances préalables.",
                       "Un mouton nez noir tapote une tablette sur un banc dans une forêt de mélèzes en automne."),
        },
    },
}


def label(text, size=13):
    return (f'<div style="font-weight: 700; font-size: {size}px; letter-spacing: 0.14em; '
            f'text-transform: uppercase; white-space: nowrap">{text}</div>')


def pill(text, size=15):
    return (f'<div style="border: 2px solid {INK}; border-radius: 999px; padding: 6px 14px; font-weight: 600; '
            f'font-size: {size}px; white-space: nowrap; background: {WHITE}">{text}</div>')


def strip(L, cut=True):
    border = f"border-right: 2px dashed {INK}" if cut else ""
    return (f'<div style="display: flex; align-items: center; justify-content: center; box-sizing: border-box; '
            f'{border}">'
            f'<div style="writing-mode: vertical-rl; transform: rotate(180deg); display: flex; flex-direction: column; '
            f'justify-content: center; gap: 3px; white-space: nowrap; text-align: center">'
            f'<div style="{DISPLAY}; font-weight: 700; font-size: 15px; color: {RED}">{L["strip"]}</div>'
            f'<div style="font-weight: 700; font-size: 18px">{PHONE}</div>'
            f'<div style="font-weight: 600; font-size: 13px">Valais<span style="color: {RED}">IT</span>.ch</div>'
            f'</div></div>')


def header(L, h1size):
    return f'''<div style="display: flex; flex-direction: column; gap: 12px">
<div style="display: flex; justify-content: space-between; align-items: center">
{label(L["kicker"], 14)}
<div style="{DISPLAY}; font-weight: 700; font-size: 19px">Valais<span style="color: {RED}">IT</span>.ch</div>
</div>
<h1 style="margin: 6px 0 0; {DISPLAY}; font-weight: 700; font-size: {h1size}px; line-height: 0.98; letter-spacing: -0.035em">{L["h1"]}</h1>
<p style="margin: 0; font-size: 19px; line-height: 1.4; max-width: 660px">{L["lede"]}</p>
</div>'''


def contact(L):
    return f'''<div style="background: {INK}; color: {WHITE}; border-radius: 28px; padding: 20px 24px; display: flex; justify-content: space-between; align-items: center; gap: 16px">
<div style="display: flex; flex-direction: column; gap: 5px">
<div style="font-size: 15px; font-weight: 500; white-space: nowrap">{L["modes"]}</div>
<div style="{DISPLAY}; font-weight: 700; font-size: 30px; line-height: 1.05; letter-spacing: -0.02em; white-space: nowrap">Philippe Noth · {PHONE}</div>
</div>
<div style="background: {RED}; color: {WHITE}; border-radius: 14px; padding: 10px 13px; {DISPLAY}; font-weight: 700; font-size: 16px; line-height: 1.2; text-align: center; white-space: nowrap; transform: rotate(-4deg); margin-right: 6px">{L["sticker"]}</div>
</div>'''


def page(L, inner, title):
    strips = "".join(strip(L) for _ in range(10))
    return f'''<div style="width: 794px; height: 1123px; box-sizing: border-box; display: flex; flex-direction: column; background: {PAPER}; color: {INK}; font-family: Inter, system-ui, sans-serif; overflow: hidden">
<div style="height: 953px; box-sizing: border-box; padding: 38px 40px 26px; display: flex; flex-direction: column; justify-content: space-between">
{inner}
</div>
<div style="height: 170px; box-sizing: border-box; background: {WHITE}; border-top: 2px dashed {INK}; display: grid; grid-template-columns: repeat(10, minmax(0, 1fr))">
{strips}
</div>
</div>'''


def picture(k, alt, extra):
    return f'<img src="../../{PICTURES[k]}" alt="{alt}" style="display: block; object-fit: cover; {extra}">'


def trio(L, lang):
    cards = []
    for k in ORDER:
        tag, slogan, detail, alt = L["chars"][k]
        cards.append(f'''<div style="display: flex; flex-direction: column; gap: 11px">
<div style="border-radius: 20px; overflow: hidden; aspect-ratio: 3 / 4">{picture(k, alt, "width: 100%; height: 100%")}</div>
{label(tag, 12)}
<div style="{DISPLAY}; font-weight: 700; font-size: 19px; line-height: 1.15; letter-spacing: -0.01em">{slogan}</div>
<div style="font-size: 14.5px; line-height: 1.4">{detail}</div>
</div>''')
    h1size = 71 if lang == "de" else 58
    inner = header(L, h1size) + f'''
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 18px; align-items: start">
{"".join(cards)}
</div>
<div style="display: flex; align-items: center; gap: 9px">
<div style="margin-right: 4px">{label(L["more"])}</div>
{"".join(pill(p) for p in L["pills"])}
</div>
{contact(L)}'''
    return page(L, inner, L["names"]["trio"])


def single(L, lang, k):
    tag, slogan, detail, alt = L["chars"][k]
    others = [L["chars"][o][0] for o in ORDER if o != k] + L["pills"]
    h1size = 64 if lang == "de" else 54
    inner = header(L, h1size) + f'''
<div style="display: flex; gap: 26px; align-items: stretch">
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; justify-content: space-between; padding: 4px 0 2px">
<div style="display: flex; flex-direction: column; gap: 16px">
{label(tag)}
<div style="{DISPLAY}; font-weight: 700; font-size: 34px; line-height: 1.12; letter-spacing: -0.02em">{slogan}</div>
<div style="font-size: 18px; line-height: 1.45">{detail}</div>
</div>
<div style="display: flex; flex-direction: column; gap: 10px">
{label(L["more"])}
<div style="display: flex; flex-wrap: wrap; gap: 8px">{"".join(pill(p, 14) for p in others)}</div>
</div>
</div>
<div style="flex: 0 0 372px; height: 496px; border-radius: 24px; overflow: hidden">{picture(k, alt, "width: 372px; height: 496px")}</div>
</div>
{contact(L)}'''
    return page(L, inner, L["names"][k])


def half(L, lang, k):
    """One A5 notice: same strips as on A4 (21 x 45 mm), 7 instead of 10."""
    tag, slogan, detail, alt = L["chars"][k]
    others = [L["chars"][o][0] for o in ORDER if o != k]
    h1size = 51 if lang == "de" else 45
    strips = "".join(strip(L, cut=i < 6) for i in range(7))
    return f'''<div style="flex: 1 1 0; min-width: 0; height: 794px; display: flex; flex-direction: column">
<div style="height: 624px; box-sizing: border-box; padding: 26px 28px 20px; display: flex; flex-direction: column; justify-content: space-between">
<div style="display: flex; flex-direction: column; gap: 9px">
<div style="display: flex; justify-content: space-between; align-items: center">
{label(L["kicker"])}
<div style="{DISPLAY}; font-weight: 700; font-size: 18px">Valais<span style="color: {RED}">IT</span>.ch</div>
</div>
<h1 style="margin: 2px 0 0; {DISPLAY}; font-weight: 700; font-size: {h1size}px; line-height: 0.98; letter-spacing: -0.035em; white-space: nowrap">{L["h1"]}</h1>
<p style="margin: 0; font-size: 17px; line-height: 1.35">{L["lede_a5"]}</p>
</div>
<div style="display: flex; gap: 20px; align-items: center">
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 10px">
{label(tag, 12)}
<div style="{DISPLAY}; font-weight: 700; font-size: 25px; line-height: 1.12; letter-spacing: -0.02em">{slogan}</div>
<div style="font-size: 16px; line-height: 1.4">{detail}</div>
</div>
<div style="flex: 0 0 204px; height: 272px; border-radius: 20px; overflow: hidden">{picture(k, alt, "width: 204px; height: 272px")}</div>
</div>
<div style="display: flex; align-items: center; gap: 8px">
<div style="margin-right: 4px">{label(L["more"], 12)}</div>
{"".join(pill(p, 14) for p in others)}
</div>
<div style="background: {INK}; color: {WHITE}; border-radius: 24px; padding: 14px 18px 14px 22px; display: flex; justify-content: space-between; align-items: center; gap: 12px">
<div style="display: flex; flex-direction: column; gap: 3px; {DISPLAY}; font-weight: 700; white-space: nowrap">
<div style="font-size: 18px; line-height: 1.2">Philippe Noth</div>
<div style="font-size: 34px; line-height: 1.05; letter-spacing: -0.02em">{PHONE}</div>
</div>
<div style="background: {RED}; border-radius: 14px; padding: 9px 12px; {DISPLAY}; font-weight: 700; font-size: 15px; line-height: 1.2; text-align: center; white-space: nowrap; transform: rotate(-4deg)">{L["sticker"]}</div>
</div>
</div>
<div style="height: 170px; box-sizing: border-box; background: {WHITE}; border-top: 2px dashed {INK}; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr))">
{strips}
</div>
</div>'''


def a5_sheet(L, lang, k):
    """Two A5 copies on a landscape A4 sheet, with a cutting line between them."""
    copy = half(L, lang, k)
    return f'''<div style="position: relative; width: 1123px; height: 794px; display: flex; background: {PAPER}; color: {INK}; font-family: Inter, system-ui, sans-serif; overflow: hidden">
{copy}
{copy}
<div style="position: absolute; top: 0; bottom: 0; left: 561px; border-left: 1px dashed {INK}"></div>
</div>'''


def fonts_css(font_dir):
    if not font_dir:
        return ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@700'
                '&amp;family=Inter:wght@400;500;600;700&amp;display=swap">', "")
    d = pathlib.Path(font_dir).resolve().as_uri()
    faces = [f"@font-face{{font-family:'Space Grotesk';font-weight:700;src:url({d}/space-grotesk-latin-700-normal.woff2)}}"]
    faces += [f"@font-face{{font-family:Inter;font-weight:{w};src:url({d}/inter-latin-{w}-normal.woff2)}}"
              for w in (400, 500, 600, 700)]
    return "", "\n".join(faces)


def document(lang, title, body, font_dir, size):
    link, faces = fonts_css(font_dir)
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{title}</title>
{link}
<style>
{faces}
@page {{ size: {size[0]}px {size[1]}px; margin: 0 }}
body {{ margin: 0 }}
* {{ -webkit-print-color-adjust: exact; print-color-adjust: exact }}
</style>
</head>
<body>
{body}
</body>
</html>
'''


def build_html(font_dir):
    """Write all HTML pages; return (path, sheet size) pairs."""
    BUILD.mkdir(parents=True, exist_ok=True)
    made = []
    for lang, L in T.items():
        pages = [("trio", "", A4, trio(L, lang))]
        pages += [(k, "", A4, single(L, lang, k)) for k in ORDER]
        pages += [(k, "_A5", A4_LANDSCAPE, a5_sheet(L, lang, k)) for k in ORDER]
        for key, suffix, size, body in pages:
            name = L["file"].format(L["names"][key]) + suffix
            path = BUILD / f"{name}.html"
            path.write_text(document(lang, name.replace("_", " "), body, font_dir, size), encoding="utf-8")
            made.append((path, size))
    return made


def render_pdfs(pages):
    from playwright.sync_api import sync_playwright
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        tab = browser.new_page()
        for html, (width, height) in pages:
            tab.set_viewport_size({"width": width, "height": height})
            tab.goto(html.as_uri(), wait_until="networkidle")
            tab.evaluate("document.fonts.ready")
            pdf = OUT / f"{html.stem}.pdf"
            tab.pdf(path=str(pdf), width=f"{width}px", height=f"{height}px", print_background=True)
            print(pdf.relative_to(ROOT))
        browser.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--html-only", action="store_true", help="write the HTML pages, skip the PDFs")
    ap.add_argument("--fonts", metavar="DIR", help="use local WOFF2 fonts instead of Google Fonts")
    args = ap.parse_args()
    pages = build_html(args.fonts)
    if args.html_only:
        for path, _ in pages:
            print(path.relative_to(ROOT))
    else:
        render_pdfs(pages)
