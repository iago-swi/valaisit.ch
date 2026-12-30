# valaisit.ch

One-page site for [ValaisIT.ch](https://valaisit.ch) — local help with computers, phones and AI in Guttet (Valais, Switzerland) and the surrounding villages, by Philippe Noth.

Static, in three languages (DE / FR / EN), no framework, no build step. Pure HTML and CSS, a few lines of vanilla JavaScript, and one small PHP script for the contact form.

## Screenshots

<p align="center">
  <img src="docs/screenshots/desktop-home.png" alt="Desktop view of the German homepage" width="90%">
</p>

<p align="center">
  <img src="docs/screenshots/mobile-home.png" alt="Mobile view of the French homepage" width="32%">
</p>

## Design

Light and friendly, taken from the printed notice that hangs in the village shop: paper-coloured background `#F5F3EE`, near-black ink `#16171D`, and Valais red `#C8102E` for the accent and the tilted "first diagnosis free" sticker. Space Grotesk for headlines, Inter for body text.

Two alpine characters carry the two main services, each with its own pun in every language:

- the **marmot** with a smartphone — artificial intelligence
- the **Valais Blacknose sheep** at a small laptop — computers

Android phones, websites, security and new devices are listed as extra services. The page is centred on the two characters; a round portrait of Philippe sits beside the heading of the section about him, and the picture of both characters closes the page. Below 760 px each character card is a row (picture left, text right); from 760 px up the two cards sit side by side.

## Structure

```
/
├── site/                  # The website: this folder, and only this one, goes on the server
│   ├── index.html         # Fallback redirect (browser language → de/ or fr/)
│   ├── .htaccess          # https without www, one address per page, language redirect, 404, security headers, browser cache
│   ├── robots.txt, sitemap.xml
│   ├── 404.html
│   ├── contact.php        # Contact form handler (sends an e-mail)
│   ├── css/style.css      # Single stylesheet, design tokens at the top
│   ├── js/script.js       # Sends the form in the background, pause button of the loops
│   ├── js/consent.js      # Asks before loading Google Analytics, counts contact clicks
│   ├── fonts/             # Inter and Space Grotesk, served from the site itself
│   ├── images/            # Marmot, sheep, duo banner, portrait, Open Graph image, icons
│   ├── media/             # Short silent loops of the two characters (MP4)
│   └── de/  fr/  en/      # One folder per language, mirrored content: main page and legal page
├── print/                 # Printed notices with tear-off strips (build script, not served)
├── docs/screenshots/      # Screenshots for this README
├── assets/                # Original pictures and videos (private, not in this repository)
└── archive/               # Old notices kept for reference (not in this repository)
```

The full layout and its rules are in [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) (in French). Text changes must be made in all three: `site/de/index.html`, `site/fr/index.html` and `site/en/index.html`.

## Printed notices

The A4 and A5 notices with tear-off strips that hang in the village are generated from `print/build.py`, in German and French, with the same texts and pictures as the site. The two notices that are sent to the print shop are kept in `print/pdf/`. See [print/README.md](print/README.md).

## Running locally

```powershell
php -S localhost:8123 -t site
```

Then open <http://localhost:8123>. PHP's built-in server ignores `.htaccess`, so the language redirect at the root is done by the small script in `index.html` instead. The contact form needs a mail server, so locally it shows its error message.

## Deploying

Copy the contents of `site/` to the web root of an Apache host with PHP. Nothing else from the repository goes on the server.
