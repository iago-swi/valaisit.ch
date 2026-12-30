"""Build the printed notices (Aushang / annonce) of ValaisIT.ch.

Makes 6 A4 notices with 10 tear-off strips each: the duo (both characters, two
pictures) and one notice per character, in German and in French. Every notice also
comes in A5, with 7 strips, two copies side by side on a landscape A4 sheet. The A5 duo
is a lighter notice (pictures, slogans, one line of extra services); the A5 with the
same content as the A4 duo is still made, with "_komplett" / "_complet" at the end of
its name. The A5 character notices are built like the A4 ones, with all the extra
services as pills. The contact panel says that Philippe also comes to people's homes and
carries a captioned QR code to the website, made with segno (pip install segno). The month
of printing stands small under the panel: change it in the T table for each new printing.
Texts, colours and pictures follow the website (DESIGN_SYSTEM.md); change them there
first, then here.

    python print/build.py              # HTML + PDF
    python print/build.py --html-only  # HTML only, open it in a browser

HTML goes to print/build/, PDFs to print/pdf/ (of these, only the two German A5 notices
with one picture are in the repository).
The PDFs need Python Playwright with a Chromium browser:
    pip install playwright && python -m playwright install chromium
Without Playwright, Chrome can print each HTML page to PDF at the right size
(chrome --headless --print-to-pdf), since every page sets its own @page size.

The same two font families as on the site, but loaded from Google Fonts here (the site
serves its own copies from site/fonts/), so rendering needs a network connection.
Offline, pass --fonts DIR with Space Grotesk 700 and Inter
400/500/600/700 as WOFF2 files named like the @fontsource packages
(space-grotesk-latin-700-normal.woff2, inter-latin-400-normal.woff2, ...).
"""
import argparse
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUILD = ROOT / "print" / "build"
OUT = ROOT / "print" / "pdf"

# Colour tokens from css/style.css
PAPER, INK, RED, WHITE, MUTED = "#F5F3EE", "#16171D", "#C8102E", "#FFFFFF", "#555761"
DISPLAY = "font-family: 'Space Grotesk', Inter, sans-serif"

PHONE = "079 305 53 50"
SITE = "valaisit.ch"
SITE_URL = "https://valaisit.ch"
REACH = f"WhatsApp · contact@{SITE} · {SITE}"
STRIP_EN = "IT Support"  # English line on every tear-off strip, for visitors
NNBSP = "&#8239;"  # narrow no-break space before ? ! : in French

# Sheet sizes in CSS pixels (96 per inch)
A4 = (794, 1123)
A4_LANDSCAPE = (1123, 794)

ORDER = ["marmotte", "mouton"]  # the marmot for AI, the sheep for computers
PICTURES = {
    "marmotte": "site/images/murmeltier-handy.webp",
    "mouton": "site/images/schaf-laptop.webp",
}
PORTRAIT = "site/images/philippe-noth.webp"
# Where to crop when a picture is shown wider than 3:4: keep the mountain top behind the marmot,
# keep the laptop on the bench in front of the sheep.
FOCUS = {"marmotte": "center 30%", "mouton": "center 75%"}

T = {
    "de": {
        "file": "Aushang_Computerhilfe_{}",
        "names": {"duo": "Duo_2Bilder", "marmotte": "Murmeltier", "mouton": "Schaf"},
        "full": "_komplett",  # end of the file name of the A5 duo with the complete content
        "qr": "Webseite",
        "home": "Auch bei Ihnen zu Hause",
        "printed": "Januar 2027",  # month of printing, shown small under the contact panel
        "kicker": "Guttet, Susten, Leukerbad &amp; Umgebung",
        "h1": f'Lokale Computer<span style="color: {RED}">hilfe</span>',
        "lede": "Ehemaliger PostFinance-Informatiker hilft Ihnen geduldig, verständlich und gleich um die Ecke.",
        "more": "Ausserdem",
        "pills": ["Android-Handy", "Webseiten", "Sicherheit", "Neues Gerät"],
        "sticker": "Erste Diagnose<br>gratis und unverbindlich",
        "strip": "Computerhilfe",
        "chars": {
            "marmotte": ("Künstliche Intelligenz", "KI-Boom verschlafen?<br>Ich wecke Sie auf.",
                         "ChatGPT &amp; Co. im Alltag – zum Chatten, aber auch zum Gestalten und Automatisieren.",
                         "Ein lachendes Murmeltier mit Sonnenbrille tippt auf der Alpwiese auf einem Handy."),
            "mouton": ("Computer", "Computer spinnt?<br>Ich entwirre ihn.",
                       "Windows, Office und andere Programme, Fotos, Drucker, Internet und WLAN.",
                       "Ein Schwarznasenschaf tippt im herbstlichen Lärchenwald auf einem kleinen Laptop."),
        },
    },
    "fr": {
        "file": "Annonce_Aide_informatique_{}",
        "names": {"duo": "Duo_2images", "marmotte": "Marmotte", "mouton": "Mouton"},
        "full": "_complet",
        "qr": "Site web",
        "home": "Aussi chez vous",
        "printed": "janvier 2027",
        "kicker": "Guttet, Susten, Leukerbad &amp; environs",
        "h1": f'<span style="color: {RED}">Aide</span> informatique locale',
        "lede": "Ancien informaticien de PostFinance, je vous aide avec patience, en mots simples "
                "et à deux pas de chez vous.",
        "more": "Et aussi",
        "pills": ["Smartphone Android", "Sites web", "Sécurité", "Nouvel appareil"],
        "sticker": "Premier diagnostic<br>gratuit et sans engagement",
        "strip": "Aide informatique",
        "chars": {
            "marmotte": ("Intelligence artificielle", f"En hibernation face à l’IA{NNBSP}?<br>Je vous réveille.",
                         "ChatGPT &amp; Cie au quotidien – pour chatter, mais aussi pour créer ou automatiser.",
                         "Une marmotte hilare à lunettes de soleil pianote sur un smartphone dans un alpage."),
            "mouton": ("Ordinateur", f"Votre ordi, un sac de nœuds{NNBSP}?<br>Je le détricote.",
                       "Windows, Office et d’autres applications, photos, imprimante, Internet et Wi-Fi.",
                       "Un mouton nez noir tape sur un petit ordinateur portable, sur un banc dans une forêt de mélèzes en automne."),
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
            f'justify-content: center; gap: 2px; white-space: nowrap; text-align: center">'
            f'<div style="{DISPLAY}; font-weight: 700; font-size: 15px; line-height: 1.1; color: {RED}">{L["strip"]}</div>'
            f'<div style="{DISPLAY}; font-weight: 700; font-size: 12px; line-height: 1.1; color: {RED}">{STRIP_EN}</div>'
            f'<div style="font-weight: 700; font-size: 18px">{PHONE}</div>'
            f'<div style="font-weight: 600; font-size: 13px">Valais<span style="color: {RED}">IT</span>.ch</div>'
            f'</div></div>')


def qr(size, caption=""):
    """QR code to the website, dark on a white rounded tile (scanners need dark on light).
    The white margin around the code is 4 of its modules wide, as the QR standard asks: on the dark
    panel the tile is the only light ground a phone can find the code on.
    With a caption, one word under the code says where it leads; it stands below that margin."""
    import segno
    code = segno.make(SITE_URL, error="m")
    uri = code.svg_data_uri(border=0, dark=INK)
    pad = math.ceil(size * 4 / code.symbol_size(border=0)[0])
    text = ""
    if caption:
        text = (f'<div style="margin-top: {pad}px; color: {INK}; font-weight: 700; font-size: {max(8, round(size * 0.14))}px; '
                f'line-height: 1; text-align: center; white-space: nowrap">{caption}</div>')
    return (f'<div style="flex: 0 0 auto; background: {WHITE}; border-radius: {round(size * 0.16)}px; '
            f'padding: {pad}px {pad}px {round(pad * 0.6) if caption else pad}px; line-height: 0">'
            f'<img src="{uri}" alt="QR code: {SITE}" style="width: {size}px; height: {size}px; display: block">{text}</div>')


def sticker(L, size):
    return (f'<div style="flex: 0 0 auto; background: {RED}; color: {WHITE}; border-radius: 14px; padding: {round(size * 0.65)}px {round(size * 0.8)}px; '
            f'{DISPLAY}; font-weight: 700; font-size: {size}px; line-height: 1.2; text-align: center; white-space: nowrap; '
            f'transform: rotate(-4deg); margin-right: 6px">{L["sticker"]}</div>')


def printed(L, size, right, bottom):
    """The month of printing, small and grey in the lower right corner of the content, under the contact panel."""
    return (f'<div style="position: absolute; right: {right}px; bottom: {bottom}px; font-size: {size}px; line-height: 1; '
            f'color: {MUTED}; white-space: nowrap">{L["printed"]}</div>')


def kicker_row(L, size, logo):
    """Location on the left, the logo on the right."""
    return f'''<div style="display: flex; justify-content: space-between; align-items: center; gap: 12px">
{label(L["kicker"], size)}
<div style="{DISPLAY}; font-weight: 700; font-size: {logo}px; white-space: nowrap">Valais<span style="color: {RED}">IT</span>.ch</div>
</div>'''


def portrait(size):
    """Small round portrait of Philippe, top right, so people see who will help them."""
    return (f'<img src="../../{PORTRAIT}" alt="Philippe Noth" style="flex: 0 0 auto; width: {size}px; height: {size}px; '
            f'border-radius: 50%; object-fit: cover; border: 3px solid {WHITE}; box-shadow: 0 0 0 2px {INK}">')


def title(L, h1size, margin, size):
    """The main title with the portrait at its right."""
    return f'''<div style="display: flex; justify-content: space-between; align-items: center; gap: 12px; margin: {margin}">
<h1 style="margin: 0; {DISPLAY}; font-weight: 700; font-size: {h1size}px; line-height: 0.98; letter-spacing: -0.035em; white-space: nowrap">{L["h1"]}</h1>
{portrait(size)}
</div>'''


def intro(L, lede_size, sticker_size, gap, lede_style=""):
    """Intro text with the red sticker beside it, as on the website."""
    return f'''<div style="display: flex; align-items: center; justify-content: space-between; gap: {gap}px">
<p style="margin: 0; font-size: {lede_size}px; line-height: 1.38{lede_style}">{L["lede"]}</p>
{sticker(L, sticker_size)}
</div>'''


def header(L, h1size):
    return f'''<div style="display: flex; flex-direction: column; gap: 12px">
{kicker_row(L, 14, 19)}
{title(L, h1size, "6px 0 0", 84)}
{intro(L, 19, 16, 32)}
</div>'''


def panel(L, name, phone, reach, qr_size, radius, padding, caption=True):
    """The dark contact block: home visits, name, phone number, the other ways to reach me, and the QR code."""
    return f'''<div style="background: {INK}; color: {WHITE}; border-radius: {radius}px; padding: {padding}; display: flex; justify-content: space-between; align-items: center; gap: 16px">
<div style="display: flex; flex-direction: column; gap: {round(reach * 0.45)}px; min-width: 0">
<div style="font-size: {reach}px; font-weight: 600; white-space: nowrap">{L["home"]}</div>
<div style="{DISPLAY}; font-weight: 700; white-space: nowrap">
<div style="font-size: {name}px; line-height: 1.2">Philippe Noth</div>
<div style="font-size: {phone}px; line-height: 1.05; letter-spacing: -0.02em">{PHONE}</div>
</div>
<div style="font-size: {reach}px; font-weight: 500; white-space: nowrap; opacity: .9">{REACH}</div>
</div>
{qr(qr_size, L["qr"] if caption else "")}
</div>'''


def contact(L):
    return panel(L, 20, 34, 15, 78, 28, "20px 22px 20px 26px")


def page(L, inner, title):
    strips = "".join(strip(L, cut=i < 9) for i in range(10))
    return f'''<div style="width: 794px; height: 1123px; box-sizing: border-box; display: flex; flex-direction: column; background: {PAPER}; color: {INK}; font-family: Inter, system-ui, sans-serif; overflow: hidden">
<div style="position: relative; height: 953px; box-sizing: border-box; padding: 38px 40px 26px; display: flex; flex-direction: column; justify-content: space-between">
{inner}
{printed(L, 9.5, 42, 9)}
</div>
<div style="height: 170px; box-sizing: border-box; background: {WHITE}; border-top: 2px dashed {INK}; display: grid; grid-template-columns: repeat(10, minmax(0, 1fr))">
{strips}
</div>
</div>'''


def picture(k, alt, extra):
    return f'<img src="../../{PICTURES[k]}" alt="{alt}" style="display: block; object-fit: cover; {extra}">'


def duo(L, lang):
    """The notice with both characters: two wide columns; pictures cropped from the bottom only, so the
    mountain top behind the marmot stays in view."""
    # The French intro runs over three lines, so its pictures are a little lower.
    pic_h = 340 if lang == "de" else 322
    cards = []
    for k in ORDER:
        tag, slogan, detail, alt = L["chars"][k]
        cards.append(f'''<div style="display: flex; flex-direction: column; gap: 11px">
<div style="height: {pic_h}px; border-radius: 20px; overflow: hidden">{picture(k, alt, f"width: 100%; height: 100%; object-position: {FOCUS[k]}")}</div>
{label(tag, 12)}
<div style="{DISPLAY}; font-weight: 700; font-size: 19px; line-height: 1.15; letter-spacing: -0.01em">{slogan}</div>
<div style="font-size: 14.5px; line-height: 1.4">{detail}</div>
</div>''')
    h1size = 66 if lang == "de" else 56
    inner = header(L, h1size) + f'''
<div style="display: grid; grid-template-columns: repeat({len(ORDER)}, minmax(0, 1fr)); column-gap: 34px; align-items: start">
{"".join(cards)}
</div>
<div style="display: flex; align-items: center; gap: 9px">
<div style="margin-right: 4px">{label(L["more"])}</div>
{"".join(pill(p) for p in L["pills"])}
</div>
{contact(L)}'''
    return page(L, inner, L["names"]["duo"])


def single(L, lang, k):
    tag, slogan, detail, alt = L["chars"][k]
    others = [L["chars"][o][0] for o in ORDER if o != k] + L["pills"]
    h1size = 62 if lang == "de" else 52
    # German: sized so that the longer question ("KI-Boom verschlafen?") holds on one line of the text column.
    slogan_size = 30 if lang == "de" else 34
    # The French intro runs over three lines, so its picture is a little smaller (3:4 in both languages).
    pic_w, pic_h = (372, 496) if lang == "de" else (360, 480)
    inner = header(L, h1size) + f'''
<div style="display: flex; gap: 26px; align-items: stretch">
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; justify-content: space-between; padding: 4px 0 2px">
<div style="display: flex; flex-direction: column; gap: 16px">
{label(tag)}
<div style="{DISPLAY}; font-weight: 700; font-size: {slogan_size}px; line-height: 1.12; letter-spacing: -0.02em">{slogan}</div>
<div style="font-size: 18px; line-height: 1.45">{detail}</div>
</div>
<div style="display: flex; flex-direction: column; gap: 10px">
{label(L["more"])}
<div style="display: flex; flex-wrap: wrap; gap: 8px">{"".join(pill(p, 14) for p in others)}</div>
</div>
</div>
<div style="flex: 0 0 {pic_w}px; height: {pic_h}px; border-radius: 24px; overflow: hidden">{picture(k, alt, f"width: {pic_w}px; height: {pic_h}px")}</div>
</div>
{contact(L)}'''
    return page(L, inner, L["names"][k])


def a5_frame(L, inner, padding, month=(8, 30, 6)):
    """One A5 copy: content on top, then 7 strips of the same size as on A4 (21 x 45 mm)."""
    strips = "".join(strip(L, cut=i < 6) for i in range(7))
    return f'''<div style="flex: 1 1 0; min-width: 0; height: 794px; display: flex; flex-direction: column">
<div style="position: relative; height: 624px; box-sizing: border-box; padding: {padding}; display: flex; flex-direction: column; justify-content: space-between">
{inner}
{printed(L, *month)}
</div>
<div style="height: 170px; box-sizing: border-box; background: {WHITE}; border-top: 2px dashed {INK}; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr))">
{strips}
</div>
</div>'''


def a5_header(L, h1size, kicker, logo, lede, stk, portrait_size=60, lede_style=""):
    return f'''<div style="display: flex; flex-direction: column; gap: 8px">
{kicker_row(L, kicker, logo)}
{title(L, h1size, "2px 0 0", portrait_size)}
{intro(L, lede, stk, 16, lede_style)}
</div>'''


def half(L, lang, k):
    """One A5 character notice, built like the A4 one: the text at the top of the left column, the other
    character and all the extra services as pills at its bottom, and the picture on the right (3:4, never
    cropped). The picture is a little smaller than the room would allow, 178px wide and centred in the height:
    the text column is then wide enough for the detail text to take two lines, which leaves air around the
    pills and around the picture. The service of the notice stands above the slogan in a pill too, like the
    services below, so that all six read as one list."""
    tag, slogan, detail, alt = L["chars"][k]
    others = [L["chars"][o][0] for o in ORDER if o != k] + L["pills"]
    h1size = 46 if lang == "de" else 40
    # French slogans are longer: at 20px their question still holds on one line of the column.
    # German: at 14.5px the detail text of both notices takes two lines in the text column, not three.
    slogan_size, detail_size, pill_size = (25, 14.5, 13) if lang == "de" else (20, 15, 12.5)
    inner = a5_header(L, h1size, 11, 17, 15.5, 13, 58) + f'''
<div style="flex: 1 1 0; min-height: 0; margin: 6px 0 14px; display: flex; gap: 14px; align-items: stretch">
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; justify-content: space-between">
<div style="display: flex; flex-direction: column; align-items: flex-start; gap: 8px">
{pill(tag, pill_size)}
<div style="{DISPLAY}; font-weight: 700; font-size: {slogan_size}px; line-height: 1.12; letter-spacing: -0.02em">{slogan}</div>
<div style="font-size: {detail_size}px; line-height: 1.4">{detail}</div>
</div>
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 5px 6px">
<div style="margin-right: 4px">{label(L["more"], 12)}</div>
{"".join(pill(p, pill_size) for p in others)}
</div>
</div>
<div style="flex: 0 0 178px; align-self: center; aspect-ratio: 3 / 4; border-radius: 20px; overflow: hidden">{picture(k, alt, "width: 100%; height: 100%")}</div>
</div>
{panel(L, 16, 30, 12.5, 64, 22, "10px 16px 10px 20px")}'''
    return a5_frame(L, inner, "24px 28px 18px")


def duo_half(L, lang):
    """The duo notice in A5: lighter than the A4, so the small sheet can breathe. Each picture keeps its
    label and slogan only (no detail text), the extra services are one quiet line of text instead of
    four pills, and the margins are as wide as on the character A5 notices."""
    # The French intro runs over three lines, so its pictures are a little lower to keep the same air.
    pic_h = 216 if lang == "de" else 204
    cards = []
    for k in ORDER:
        tag, slogan, detail, alt = L["chars"][k]
        cards.append(f'''<div style="display: flex; flex-direction: column; gap: 7px">
<div style="height: {pic_h}px; border-radius: 16px; overflow: hidden; margin-bottom: 3px">{picture(k, alt, f"width: 100%; height: 100%; object-position: {FOCUS[k]}")}</div>
{label(tag, 11)}
<div style="{DISPLAY}; font-weight: 700; font-size: 16px; line-height: 1.15; letter-spacing: -0.01em">{slogan}</div>
</div>''')
    h1size = 40 if lang == "de" else 34
    inner = a5_header(L, h1size, 11, 15, 13, 11, 46, "; text-wrap: balance") + f'''
<div style="display: grid; grid-template-columns: repeat({len(ORDER)}, 232px); justify-content: space-between; align-items: start">
{"".join(cards)}
</div>
<div style="display: flex; align-items: baseline; gap: 10px">
{label(L["more"], 11)}
<div style="font-size: 12px; font-weight: 600; white-space: nowrap">{" · ".join(L["pills"])}</div>
</div>
{panel(L, 14, 24, 12, 64, 18, "10px 14px 10px 20px")}'''
    return a5_frame(L, inner, "24px 28px 18px")


def duo_half_full(L, lang):
    """The A5 duo with the complete content of the A4 (detail text under each slogan, the extra services
    as pills), in small type. Kept beside the lighter A5 duo, under a name ending in _komplett / _complet."""
    # The French intro runs over three lines, so its pictures are a little lower.
    pic_h = 218 if lang == "de" else 204
    cards = []
    for k in ORDER:
        tag, slogan, detail, alt = L["chars"][k]
        cards.append(f'''<div style="display: flex; flex-direction: column; gap: 6px">
<div style="height: {pic_h}px; border-radius: 14px; overflow: hidden">{picture(k, alt, f"width: 100%; height: 100%; object-position: {FOCUS[k]}")}</div>
<div style="margin-top: 2px">{label(tag, 9.5)}</div>
<div style="{DISPLAY}; font-weight: 700; font-size: 14px; line-height: 1.15">{slogan}</div>
<div style="font-size: 11px; line-height: 1.35">{detail}</div>
</div>''')
    h1size = 40 if lang == "de" else 34
    inner = a5_header(L, h1size, 10, 15, 13, 11, 46) + f'''
<div style="display: grid; grid-template-columns: repeat({len(ORDER)}, minmax(0, 1fr)); column-gap: 22px; align-items: start">
{"".join(cards)}
</div>
<div style="display: flex; align-items: center; gap: 5px">
<div style="margin-right: 3px">{label(L["more"], 10)}</div>
{"".join(pill(p, 10.5) for p in L["pills"])}
</div>
{panel(L, 13, 24, 11, 64, 18, "10px 14px 10px 18px", caption=False)}'''
    return a5_frame(L, inner, "16px 24px 12px", month=(7.5, 26, 3))


def a5_sheet(copy):
    """Two A5 copies on a landscape A4 sheet, with a cutting line between them."""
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
        pages = [("duo", "", A4, duo(L, lang))]
        pages += [(k, "", A4, single(L, lang, k)) for k in ORDER]
        pages += [("duo", "_A5", A4_LANDSCAPE, a5_sheet(duo_half(L, lang)))]
        pages += [("duo", "_A5" + L["full"], A4_LANDSCAPE, a5_sheet(duo_half_full(L, lang)))]
        pages += [(k, "_A5", A4_LANDSCAPE, a5_sheet(half(L, lang, k))) for k in ORDER]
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
