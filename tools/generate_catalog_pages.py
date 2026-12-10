from pathlib import Path
from urllib.parse import quote
from xml.etree import ElementTree as ET
import html
import json
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://alexborix.github.io/smc-iphone/"
WA = "971568403468"
MAP = "https://maps.app.goo.gl/znZj12irpB8TXmD2A?g_st=ic"
EMAIL = "smoumouni547@gmail.com"
PHONE = "+971 56 840 3468"
HOURS = "Lun–Sam · 8h–18h"
LAST_MOD = "2026-12-10"

SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
IMAGE_NS = "http://www.google.com/schemas/sitemap-image/1.1"


def esc(value):
    return html.escape(str(value), quote=True)


def wa(message):
    return f"https://wa.me/{WA}?text={quote(message)}"


def asset(rel, prefix="../"):
    return prefix + rel


def dims(rel):
    with Image.open(ROOT / rel) as image:
        return image.size


def img_tag(rel, alt, prefix="../", cls="", lazy=True, priority=False):
    width, height = dims(rel)
    attrs = [
        f'src="{esc(asset(rel, prefix))}"',
        f'alt="{esc(alt)}"',
        f'width="{width}"',
        f'height="{height}"',
        'decoding="async"',
    ]
    if cls:
        attrs.insert(0, f'class="{esc(cls)}"')
    if lazy:
        attrs.append('loading="lazy"')
    if priority:
        attrs.append('fetchpriority="high"')
    return "<img " + " ".join(attrs) + ">"


def head(title, description, canonical, og_image, schema, prefix="../", og_type="website", preload=None):
    image_url = BASE + og_image
    image_width, image_height = dims(og_image)
    preload_tag = ""
    if preload:
        preload_tag = f'\n  <link rel="preload" as="image" href="{esc(asset(preload, prefix))}" fetchpriority="high">'
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{esc(canonical)}">
  <link rel="alternate" hreflang="fr" href="{esc(canonical)}">
  <link rel="alternate" hreflang="x-default" href="{esc(canonical)}">
  <meta name="geo.region" content="BF">
  <meta name="geo.placename" content="Ouagadougou">
  <meta name="geo.position" content="12.3714;-1.5197">
  <meta name="ICBM" content="12.3714, -1.5197">
  <meta name="theme-color" content="#0E1C1F">
  <meta property="og:type" content="{esc(og_type)}">
  <meta property="og:site_name" content="SMC INTERNATIONAL BUSINESS">
  <meta property="og:locale" content="fr_FR">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{esc(canonical)}">
  <meta property="og:image" content="{esc(image_url)}">
  <meta property="og:image:secure_url" content="{esc(image_url)}">
  <meta property="og:image:width" content="{image_width}">
  <meta property="og:image:height" content="{image_height}">
  <meta property="og:image:alt" content="{esc(title)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(description)}">
  <meta name="twitter:image" content="{esc(image_url)}">
  <meta name="twitter:image:alt" content="{esc(title)}">
  <link rel="icon" type="image/png" sizes="32x32" href="{esc(asset("assets/favicon-32.png", prefix))}">
  <link rel="apple-touch-icon" sizes="180x180" href="{esc(asset("assets/apple-touch-icon.png", prefix))}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@1&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{esc(asset("css/style.css", prefix))}">
  <link rel="stylesheet" href="{esc(asset("css/pages.css", prefix))}">
  <script src="{esc(asset("js/pages.js", prefix))}" defer></script>{preload_tag}
  <script type="application/ld+json">
{json.dumps(schema, ensure_ascii=False, indent=2)}
  </script>
</head>
<body class="page">"""


def header(prefix="../", active=None):
    nav = [
        ("iphone/index.html", "iPhone", active == "iphone"),
        ("ordinateurs/index.html", "Ordinateurs", active == "ordinateurs"),
        ("accessoires/index.html", "Audio", active == "accessoires"),
        ("automobile/index.html", "Automobile", active == "automobile"),
    ]
    services = [
        ("index.html#services", "Dubaï & Chine"),
        ("index.html#confiance", "L'approche"),
    ]
    secondary = [
        ("index.html#boutiques", "Boutiques"),
        ("index.html#faq", "FAQ"),
    ]
    service_links = "\n".join(
        f'            <a href="{esc(prefix + href)}">{esc(label)}</a>'
        for href, label in services
    )
    links = "\n".join([
        *[
            f'        <a href="{esc(prefix + href)}"{' class="is-active" aria-current="page"' if is_active else ""}>{esc(label)}</a>'
            for href, label, is_active in nav
        ],
        f"""        <details class="nav-dropdown">
          <summary>Services</summary>
          <div class="nav-dropdown-menu">
{service_links}
          </div>
        </details>""",
        *[f'        <a href="{esc(prefix + href)}">{esc(label)}</a>' for href, label in secondary],
    ])
    mobile_nav = nav + [(href, label, False) for href, label in services] + [
        (href, label, False) for href, label in secondary
    ]
    mobile_links = []
    for index, (href, label, is_active) in enumerate(mobile_nav, start=1):
        current = ' class="is-active" aria-current="page"' if is_active else ""
        mobile_links.append(
            f'    <a href="{esc(prefix + href)}" data-menu-link{current}>{esc(label)} <span>{index:02d}</span></a>'
        )
    mobile_links = "\n".join(mobile_links)
    return f"""
<a class="skip" href="#main">Aller au contenu</a>
<header class="site-header is-scrolled" id="siteHeader">
  <div class="shell header-inner">
    <a class="brand" href="{esc(prefix + "index.html")}" aria-label="SMC INTERNATIONAL BUSINESS, retour à l'accueil">
      <img src="{esc(asset("assets/smc.png", prefix))}" alt="" width="541" height="461">
      <span class="brand-wordmark"><b>SMC</b><small>INTERNATIONAL BUSINESS</small></span>
    </a>
    <p class="header-status" title="Fermé le dimanche"><span class="pulse" aria-hidden="true"></span> Ouagadougou · {HOURS}</p>
    <nav class="main-nav" aria-label="Navigation principale">
{links}
    </nav>
    <div class="header-actions">
      <a class="header-wa" href="{esc(wa("Bonjour SMC INTERNATIONAL BUSINESS, je souhaite un renseignement."))}">WhatsApp <span aria-hidden="true">↗</span></a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobileMenu" aria-label="Ouvrir le menu">
        <span></span><span></span>
      </button>
    </div>
  </div>
</header>

<div class="mobile-menu" id="mobileMenu" aria-hidden="true">
  <div class="mobile-menu-top">
    <span class="mobile-menu-label">Menu</span>
    <button class="menu-close" type="button" data-menu-close aria-label="Fermer le menu">×</button>
  </div>
  <nav class="mobile-nav" aria-label="Navigation mobile">
{mobile_links}
  </nav>
  <div class="mobile-menu-bottom">
    <p class="mobile-menu-brand">SMC INTERNATIONAL BUSINESS</p>
    <a href="{esc(wa("Bonjour SMC INTERNATIONAL BUSINESS, je souhaite être rappelé."))}">Écrire sur WhatsApp ↗</a>
    <p>Ouagadougou · Abidjan · Accra</p>
  </div>
</div>
"""


def footer(prefix="../"):
    return f"""
<footer class="site-footer">
  <div class="shell footer-grid">
    <div>
      <a class="brand" href="{esc(prefix + "index.html")}" aria-label="SMC INTERNATIONAL BUSINESS, retour à l'accueil">
        <img src="{esc(asset("assets/smc.png", prefix))}" alt="" width="541" height="461">
        <span class="brand-wordmark"><b>SMC</b><small>INTERNATIONAL BUSINESS</small></span>
      </a>
      <p>Technologie, commerce et automobile.<br>Ouagadougou · Abidjan · Accra</p>
      <div class="footer-links">
        <a href="{esc(prefix + "iphone/index.html")}">iPhone</a>
        <a href="{esc(prefix + "ordinateurs/index.html")}">Ordinateurs</a>
        <a href="{esc(prefix + "accessoires/index.html")}">Audio</a>
        <a href="{esc(prefix + "automobile/index.html")}">Automobile</a>
      </div>
    </div>
    <div class="footer-contact">
      <b>Moumouni SAWADOGO</b>
      <a href="tel:+971568403468">{PHONE}</a>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
      <span>{HOURS} · Fermé dimanche</span>
      <a href="{esc(MAP)}" target="_blank" rel="noopener">Google Maps</a>
    </div>
    <div class="footer-social">
      <a href="https://www.tiktok.com/@leroidesiphones" rel="me noopener">TikTok</a>
      <a href="https://www.facebook.com/share/18mLoaH8LD/" rel="me noopener">Facebook</a>
    </div>
  </div>
  <div class="shell footer-bottom">
    <span>© {LAST_MOD[:4]} SMC INTERNATIONAL BUSINESS</span>
    <span>Prix et disponibilité confirmés sur WhatsApp.</span>
  </div>
</footer>
"""


def breadcrumb(items, prefix="../"):
    parts = []
    for index, (label, href) in enumerate(items):
        if href:
            parts.append(f'<a href="{esc(prefix + href)}">{esc(label)}</a>')
        else:
            parts.append(f'<span aria-current="page">{esc(label)}</span>')
        if index < len(items) - 1:
            parts.append("<i>/</i>")
    return '    <nav class="breadcrumb" aria-label="Fil d\'Ariane">' + "".join(parts) + "</nav>"


def breadcrumb_schema(items, page_url):
    elements = []
    for position, (label, href) in enumerate(items, start=1):
        url = page_url if not href else (BASE if href == "index.html" else BASE + href)
        elements.append({
            "@type": "ListItem",
            "position": position,
            "name": label,
            "item": url,
        })
    return {
        "@type": "BreadcrumbList",
        "@id": page_url + "#breadcrumb",
        "itemListElement": elements,
    }


PRODUCTS = [
    {
        "slug": "iphone-18-pro", "name": "iPhone 18 Pro", "h1": "iPhone 18 Pro",
        "category": "iphone", "category_label": "iPhone", "brand": "Apple",
        "image": "assets/boutique/iphone18pro.webp", "image_alt": "iPhone 18 Pro",
        "options": ["256GB", "512GB", "1TB"], "colors": ["Bordeaux", "Noir", "Argent"],
        "tag": "Nouveauté",
        "description": "iPhone 18 Pro en 256GB, 512GB ou 1TB, coloris Bordeaux, Noir et Argent. Prix, stock et délai confirmés sur WhatsApp par SMC.",
        "credit": "<p>Visuel fourni par le client.</p>",
    },
    {
        "slug": "iphone-18", "name": "iPhone 18", "h1": "iPhone 18",
        "category": "iphone", "category_label": "iPhone", "brand": "Apple",
        "image": "assets/boutique/iphone18.png", "image_alt": "iPhone 18",
        "options": ["128GB", "256GB", "512GB"], "colors": ["Bleu", "Lavande", "Noir"],
        "tag": "Nouveau",
        "description": "iPhone 18 en 128GB, 256GB ou 512GB, coloris Bleu, Lavande et Noir. Prix, stock et délai confirmés sur WhatsApp par SMC. Livraison à Ouagadougou, Abidjan et Accra.",
        "credit": "<p>Visuel fourni par le client.</p>",
    },
    {
        "slug": "iphone-17-pro", "name": "iPhone 17 Pro", "h1": "iPhone 17 Pro",
        "category": "iphone", "category_label": "iPhone", "brand": "Apple",
        "image": "assets/boutique/iphone17pro.png", "image_alt": "iPhone 17 Pro",
        "options": ["256GB", "512GB", "1TB"], "colors": ["Orange cosmique", "Bleu profond", "Argent"],
        "tag": "Populaire",
        "description": "iPhone 17 Pro en 256GB, 512GB ou 1TB, coloris Orange cosmique, Bleu profond et Argent. Prix et disponibilité sur WhatsApp.",
        "credit": "<p>Visuel fourni par le client.</p>",
    },
    {
        "slug": "iphone-17", "name": "iPhone 17", "h1": "iPhone 17",
        "category": "iphone", "category_label": "iPhone", "brand": "Apple",
        "image": "assets/boutique/iphone17.webp", "image_alt": "iPhone 17",
        "options": ["128GB", "256GB", "512GB"], "colors": ["Lavande", "Bleu brume", "Sauge", "Noir"],
        "tag": "",
        "description": "iPhone 17 en 128GB, 256GB ou 512GB, coloris Lavande, Bleu brume, Sauge et Noir. Prix, stock et délai confirmés sur WhatsApp.",
        "credit": "<p>Visuel fourni par le client.</p>",
    },
    {
        "slug": "iphone-16-pro-max", "name": "iPhone 16 Pro Max", "h1": "iPhone 16<br><em>Pro Max</em>",
        "category": "iphone", "category_label": "iPhone", "brand": "Apple",
        "image": "assets/boutique/iphone16promax.png", "image_alt": "iPhone 16 Pro Max",
        "options": ["256GB", "512GB", "1TB"], "colors": ["Titane désert", "Titane naturel", "Titane noir"],
        "tag": "",
        "description": "iPhone 16 Pro Max en 256GB, 512GB ou 1TB, coloris Titane désert, Titane naturel et Titane noir. Prix et stock sur WhatsApp.",
        "credit": "<p>Visuel fourni par le client.</p>",
    },
    {
        "slug": "iphone-16", "name": "iPhone 16", "h1": "iPhone 16",
        "category": "iphone", "category_label": "iPhone", "brand": "Apple",
        "image": "assets/boutique/iphone16.png", "image_alt": "iPhone 16",
        "options": ["128GB", "256GB", "512GB"], "colors": ["Bleu", "Vert d'eau", "Rose", "Noir"],
        "tag": "",
        "description": "iPhone 16 en 128GB, 256GB ou 512GB, coloris Bleu, Vert d'eau, Rose et Noir. Prix, stock et délai confirmés sur WhatsApp.",
        "credit": "<p>Visuel fourni par le client.</p>",
    },
    {
        "slug": "iphone-15-pro", "name": "iPhone 15 Pro", "h1": "iPhone 15<br><em>Pro</em>",
        "category": "iphone", "category_label": "iPhone", "brand": "Apple",
        "image": "assets/boutique/iphone15pro.png", "image_alt": "iPhone 15 Pro",
        "options": ["128GB", "256GB", "512GB"], "colors": ["Titane naturel", "Titane bleu", "Titane noir"],
        "tag": "",
        "description": "iPhone 15 Pro en 128GB, 256GB ou 512GB, coloris Titane naturel, Titane bleu et Titane noir. Prix et disponibilité sur WhatsApp.",
        "credit": "<p>Visuel fourni par le client.</p>",
    },
    {
        "slug": "iphone-15", "name": "iPhone 15", "h1": "iPhone 15",
        "category": "iphone", "category_label": "iPhone", "brand": "Apple",
        "image": "assets/boutique/iphone15.png", "image_alt": "iPhone 15",
        "options": ["128GB", "256GB", "512GB"], "colors": ["Bleu", "Rose", "Noir"],
        "tag": "",
        "description": "iPhone 15 en 128GB, 256GB ou 512GB, coloris Bleu, Rose et Noir. Prix, stock et délai confirmés sur WhatsApp par SMC. Livraison à Ouagadougou, Abidjan et Accra.",
        "credit": "<p>Visuel fourni par le client.</p>",
    },
    {
        "slug": "ordinateur-hp", "name": "Ordinateur HP", "h1": "Ordinateur HP",
        "category": "ordinateurs", "category_label": "Ordinateurs", "brand": "HP",
        "image": "assets/boutique/hp-elitebook.webp", "image_alt": "Ordinateur HP EliteBook",
        "options": ["8GB RAM - 256GB SSD", "16GB RAM - 512GB SSD", "32GB RAM - 1TB SSD"],
        "colors": ["Argent", "Noir", "Bleu"], "tag": "Promo",
        "description": "Ordinateur HP avec 8 à 32GB de RAM et 256GB à 1TB de SSD. Configuration, prix et disponibilité confirmés sur WhatsApp. Livraison à Ouagadougou, Abidjan et Accra.",
        "credit": '<p>HP EliteBook 840 G8 — <a href="https://commons.wikimedia.org/wiki/File:HP_EliteBook_840_G8.png" target="_blank" rel="noopener">Infinatious</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>, Wikimedia Commons.</p>',
    },
    {
        "slug": "thinkpad", "name": "ThinkPad", "h1": "ThinkPad",
        "category": "ordinateurs", "category_label": "Ordinateurs", "brand": "Lenovo",
        "image": "assets/boutique/thinkpad-z13.webp", "image_alt": "Lenovo ThinkPad Z13",
        "options": ["16GB RAM - 512GB SSD", "32GB RAM - 1TB SSD", "64GB RAM - 2TB SSD"],
        "colors": ["Noir", "Gris", "Rouge"], "tag": "",
        "description": "ThinkPad avec 16 à 64GB de RAM et 512GB à 2TB de SSD. Configuration, prix et disponibilité confirmés sur WhatsApp. Livraison à Ouagadougou, Abidjan et Accra.",
        "credit": '<p>ThinkPad Z13 Gen 1 — <a href="https://commons.wikimedia.org/wiki/File:Thinkpad_Z13_Gen_1.png" target="_blank" rel="noopener">Lemonix1004</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/" target="_blank" rel="noopener">CC0</a>, Wikimedia Commons.</p>',
    },
    {
        "slug": "ordinateur-windows", "name": "Ordinateur Windows", "h1": "Ordinateur Windows",
        "category": "ordinateurs", "category_label": "Ordinateurs", "brand": "Microsoft",
        "image": "assets/boutique/surface-laptop.webp", "image_alt": "Ordinateur Windows Surface Laptop",
        "options": ["8GB RAM - 256GB SSD", "16GB RAM - 512GB SSD"],
        "colors": ["Platine", "Noir", "Bleu"], "tag": "",
        "description": "Ordinateur Windows avec 8 ou 16GB de RAM et 256 ou 512GB de SSD. Configuration, prix et disponibilité confirmés sur WhatsApp.",
        "credit": '<p>Surface Laptop — <a href="https://commons.wikimedia.org/wiki/File:SurfaceLaptop.png" target="_blank" rel="noopener">WikIan</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>, Wikimedia Commons.</p>',
    },
    {
        "slug": "enceinte-jbl", "name": "Enceinte JBL", "h1": "Enceinte JBL",
        "category": "accessoires", "category_label": "Accessoires audio", "brand": "JBL",
        "image": "assets/boutique/gbl1.webp", "image_alt": "Enceinte JBL",
        "options": ["Standard", "Pro", "Max"], "colors": ["Noir", "Rouge", "Bleu"],
        "tag": "Populaire",
        "description": "Enceinte JBL disponible en plusieurs formats et coloris. Prix, stock et délai confirmés sur WhatsApp avant commande. Livraison à Ouagadougou, Abidjan et Accra.",
        "credit": "<p>Visuel d'illustration non contractuel.</p>",
    },
]

CARS = [
    {
        "slug": "mercedes-amg-gle-53-2021", "name": "Mercedes-AMG GLE 53 2021",
        "h1": "Mercedes-AMG<br><em>GLE 53 2021</em>",
        "category": "automobile", "category_label": "Automobile", "brand": "Mercedes-Benz",
        "image": "assets/automobile/mercedes-amg-gle-53-2021.jpg",
        "image_alt": "Mercedes-AMG GLE 53 Coupé 2021",
        "spec": "V6 · 2021 · SUV premium",
        "specs": [("Configuration", "V6 · 2021 · SUV premium"), ("Prix", "Sur devis"), ("Dossier", "Année, kilométrage et état confirmés sur WhatsApp"), ("Remise", "Ouagadougou, Abidjan et Accra")],
        "description": "Mercedes-AMG GLE 53 Coupé 2021 en sourcing chez SMC. Prix, état, kilométrage et disponibilité confirmés sur WhatsApp. Livraison à Ouagadougou, Abidjan et Accra.",
        "credit": '<p>Mercedes-AMG GLE 53 2021 — <a href="https://commons.wikimedia.org/wiki/File:Mercedes-Benz_GLE-Klasse_Coup%C3%A9_(C167)_GLE_53_AMG_(2021)_(54170819939).jpg" target="_blank" rel="noopener">Alexander Migl</a>, <a href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener">CC BY 2.0</a>, Wikimedia Commons.</p>',
    },
    {
        "slug": "mercedes-c300", "name": "Mercedes C300", "h1": "Mercedes<br><em>C300</em>",
        "category": "automobile", "category_label": "Automobile", "brand": "Mercedes-Benz",
        "image": "assets/automobile/mercedes-c300.jpg", "image_alt": "Mercedes-Benz C300 AMG Line",
        "spec": "Berline · Confort & performance",
        "specs": [("Configuration", "Berline · Confort & performance"), ("Prix", "Sur devis"), ("Dossier", "Année, kilométrage et état confirmés sur WhatsApp"), ("Remise", "Ouagadougou, Abidjan et Accra")],
        "description": "Mercedes C300 en sourcing chez SMC. Prix, année, kilométrage, état et disponibilité confirmés sur WhatsApp. Livraison à Ouagadougou, Abidjan et Accra.",
        "credit": '<p>Mercedes C300 — <a href="https://commons.wikimedia.org/wiki/File:2022_Mercedes-Benz_C300_AMG_Line_Premium_-_1999cc_2.0_(258PS)_Petrol_-_Obsidian_Black_-_02-2024,_Front.jpg" target="_blank" rel="noopener">Thomas Rund</a>, <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>, Wikimedia Commons.</p>',
    },
    {
        "slug": "toyota-land-cruiser-prado", "name": "Toyota Land Cruiser Prado",
        "h1": "Toyota<br><em>Land Cruiser Prado</em>",
        "category": "automobile", "category_label": "Automobile", "brand": "Toyota",
        "image": "assets/automobile/toyota-land-cruiser-prado.jpg", "image_alt": "Toyota Land Cruiser Prado",
        "spec": "4x4 · Fiabilité & terrain",
        "specs": [("Configuration", "4x4 · Fiabilité & terrain"), ("Prix", "Sur devis"), ("Dossier", "Année, kilométrage et état confirmés sur WhatsApp"), ("Remise", "Ouagadougou, Abidjan et Accra")],
        "description": "Toyota Land Cruiser Prado en sourcing chez SMC. Prix, année, kilométrage, état et disponibilité confirmés sur WhatsApp. Livraison à Ouagadougou, Abidjan et Accra.",
        "credit": '<p>Land Cruiser Prado — <a href="https://commons.wikimedia.org/wiki/File:TOYOTA_LAND_CRUISER_PRADO_(J150)_China.jpg" target="_blank" rel="noopener">Wikimedia Commons contributor</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>.</p>',
    },
    {
        "slug": "toyota-fortuner-v6-2026", "name": "Toyota Fortuner V6 2026",
        "h1": "Toyota<br><em>Fortuner V6 2026</em>",
        "category": "automobile", "category_label": "Automobile", "brand": "Toyota",
        "image": "assets/automobile/toyota-fortuner-v6-2026.jpg", "image_alt": "Toyota Fortuner V6 2026, illustration",
        "spec": "2026 · SUV familial 4x4",
        "specs": [("Configuration", "2026 · SUV familial 4x4"), ("Prix", "Sur devis"), ("Dossier", "Année, kilométrage et état confirmés sur WhatsApp"), ("Remise", "Ouagadougou, Abidjan et Accra")],
        "description": "Toyota Fortuner V6 2026 en sourcing chez SMC. Prix, état, kilométrage et disponibilité confirmés sur WhatsApp. Livraison à Ouagadougou, Abidjan et Accra.",
        "credit": '<p>Fortuner (illustration) — <a href="https://commons.wikimedia.org/wiki/File:2021_Toyota_Fortuner_GR_Sport_2.8_4WD.jpg" target="_blank" rel="noopener">Wikimedia Commons contributor</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>.</p>',
    },
]

BRANDS = [
    ("Haval", "Chine", "SUV & 4x4", "assets/automobile/brands/haval.jpg", "Haval H6", None),
    ("Changan", "Chine", "SUV, berlines & pick-up", "assets/automobile/brands/changan.jpg", "Changan CS75 Plus", None),
    ("Jetour", "Chine", "SUV familiaux", "assets/automobile/brands/jetour.jpg", "Jetour X70 Plus", None),
    ("Mercedes-Benz", "Allemagne", "Berlines & SUV premium", "assets/automobile/brands/mercedes.jpg", "Mercedes-Benz GLE", None),
    ("Toyota", "Japon", "SUV & 4x4 robustes", None, None, "T"),
    ("Jeep", "USA", "4x4 & SUV", "assets/automobile/brands/jeep.jpg", "Jeep Wrangler", None),
]

CATEGORIES = {
    "iphone": {
        "name": "iPhone",
        "title": "iPhone à Ouagadougou, Abidjan et Accra | SMC",
        "description": "iPhone disponibles chez SMC à Ouagadougou, Abidjan et Accra. Modèles, capacités et couleurs à confirmer sur WhatsApp avant commande.",
        "h1": "iPhone à Ouaga,<br><em>Abidjan et Accra.</em>",
        "lead": "Choisissez le modèle, la capacité et la couleur. SMC vérifie le stock, confirme le prix et vous accompagne jusqu'à la remise.",
        "intro": "Des iPhone récents pour particuliers et professionnels, avec une confirmation claire du prix, du stock et du délai avant tout engagement.",
        "credit": "<p>Visuels iPhone fournis par le client.</p>",
        "products": [p for p in PRODUCTS if p["category"] == "iphone"],
    },
    "ordinateurs": {
        "name": "Ordinateurs",
        "title": "Ordinateurs HP, ThinkPad et Windows | SMC",
        "description": "Ordinateurs HP, ThinkPad et Windows disponibles via SMC à Ouagadougou, Abidjan et Accra. Configurations et prix confirmés sur WhatsApp.",
        "h1": "Ordinateurs à Ouaga,<br><em>Abidjan et Accra.</em>",
        "lead": "HP, ThinkPad ou Windows : choisissez la configuration adaptée à votre usage. Nous confirmons la RAM, le stockage, le prix et le délai.",
        "intro": "Des ordinateurs portables pour le travail, les études et les professionnels, avec des configurations confirmées avant commande.",
        "credit": "<p>Visuels HP, ThinkPad et Surface : voir les crédits sur chaque fiche produit.</p>",
        "products": [p for p in PRODUCTS if p["category"] == "ordinateurs"],
    },
    "accessoires": {
        "name": "Accessoires audio",
        "title": "Enceintes JBL à Ouagadougou, Abidjan et Accra | SMC",
        "description": "Enceintes JBL disponibles via SMC à Ouagadougou, Abidjan et Accra. Formats, prix et disponibilité confirmés sur WhatsApp avant commande.",
        "h1": "Audio à Ouaga,<br><em>Abidjan et Accra.</em>",
        "lead": "Enceintes JBL pour la maison, les déplacements ou les événements. Le format, le prix et la disponibilité sont confirmés sur WhatsApp.",
        "intro": "Une sélection audio simple et fiable, avec validation du modèle et du stock avant tout engagement.",
        "credit": "<p>Visuel d'illustration non contractuel.</p>",
        "products": [p for p in PRODUCTS if p["category"] == "accessoires"],
    },
    "automobile": {
        "name": "Automobile",
        "title": "Véhicules Mercedes, Toyota, Haval et Jeep | SMC",
        "description": "Véhicules chinois et premium en sourcing à Ouagadougou, Abidjan et Accra. Mercedes, Toyota, Haval, Changan, Jetour et Jeep sur confirmation WhatsApp.",
        "h1": "Automobile à Ouaga,<br><em>Abidjan et Accra.</em>",
        "lead": "SUV, berlines, pick-up et 4x4 : nous recherchons le véhicule, vérifions le dossier et confirmons le prix, l'état et le délai.",
        "intro": "Des modèles chinois et premium sourcés selon votre budget, avec un dossier clair et un suivi jusqu'à la remise.",
        "credit": "<p>Photos d'illustration non contractuelles. Crédits complets dans la section automobile de l'accueil.</p>",
        "products": CARS,
    },
}


def category_card(product):
    suffix = " is-auto" if product["category"] == "automobile" else ""
    if product["category"] == "automobile":
        summary = product["spec"]
    else:
        summary = f'{product["options"][0]} · {product["colors"][0]}'
    tag = f'<span class="product-tag">{esc(product["tag"])}</span>' if product.get("tag") else ""
    return f"""
        <article class="page-product-card{suffix}">
          <a class="page-product-media" href="{esc(product["slug"])}.html" aria-label="Voir {esc(product["name"])}">
            {tag}
            {img_tag(product["image"], product["image_alt"])}
          </a>
          <div class="page-product-body">
            <p class="product-meta">{esc(product["category_label"])} · Sur devis</p>
            <h2><a href="{esc(product["slug"])}.html">{esc(product["name"])}</a></h2>
            <p>{esc(summary)}</p>
            <a class="text-link" href="{esc(product["slug"])}.html">Voir la fiche <span aria-hidden="true">↗</span></a>
          </div>
        </article>"""


def brand_card(brand):
    name, origin, brand_type, image, alt, monogram = brand
    if monogram:
        media = f'<span class="auto-brand-media auto-brand-media-wordmark" aria-hidden="true"><span class="auto-brand-monogram">{esc(monogram)}</span></span>'
    else:
        media = f'<span class="auto-brand-media">{img_tag(image, alt)}</span>'
    return f"""
          <a class="auto-brand-card" href="{esc(wa(f"Bonjour SMC INTERNATIONAL BUSINESS, je recherche un véhicule {name}. Pouvez-vous me proposer des options ?"))}">
            {media}
            <span class="auto-brand-body">
              <span class="auto-brand-origin">{esc(origin)}</span>
              <strong>{esc(name)}</strong>
              <span class="auto-brand-type">{esc(brand_type)}</span>
            </span>
            <span class="auto-brand-arrow" aria-hidden="true">↗</span>
          </a>"""


def category_page(slug, data):
    page_url = BASE + slug + "/"
    canonical = page_url
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "@id": BASE + "#website",
                "url": BASE,
                "name": "SMC INTERNATIONAL BUSINESS",
                "inLanguage": "fr",
            },
            {
                "@type": "CollectionPage",
                "@id": page_url + "#page",
                "url": page_url,
                "name": data["title"],
                "description": data["description"],
                "inLanguage": "fr",
                "isPartOf": {"@id": BASE + "#website"},
                "breadcrumb": {"@id": page_url + "#breadcrumb"},
                "mainEntity": {
                    "@type": "ItemList",
                    "numberOfItems": len(data["products"]),
                    "itemListElement": [
                        {
                            "@type": "ListItem",
                            "position": index,
                            "url": page_url + product["slug"] + ".html",
                            "name": product["name"],
                        }
                        for index, product in enumerate(data["products"], start=1)
                    ],
                },
            },
            breadcrumb_schema(
                [("Accueil", "index.html"), (data["name"], None)],
                page_url,
            ),
        ],
    }
    cards = "".join(category_card(product) for product in data["products"])
    brands = ""
    if slug == "automobile":
        brands = f"""
      <div class="brand-catalog" data-reveal>
        <p class="section-label"><span>SMC</span> Marques sourcées</p>
        <div class="auto-brand-grid">{"".join(brand_card(brand) for brand in BRANDS)}</div>
      </div>"""
    other_categories = [
        (key, value) for key, value in CATEGORIES.items() if key != slug
    ]
    category_strip = "".join(
        f'<a href="../{key}/index.html">{esc(value["name"])} <span aria-hidden="true">↗</span></a>'
        for key, value in other_categories
    )
    message = f"Bonjour SMC INTERNATIONAL BUSINESS, je souhaite un prix pour la catégorie {data['name']}."
    html_page = head(
        data["title"],
        data["description"],
        canonical,
        data["products"][0]["image"],
        schema,
        prefix="../",
        og_type="website",
    )
    html_page += header("../", slug)
    html_page += f"""
<main id="main" class="page-main">
  <section class="page-hero shell">
{breadcrumb([("Accueil", "index.html"), (data["name"], None)])}
    <p class="section-label"><span>SMC</span> Catalogue</p>
    <h1>{data["h1"]}</h1>
    <p class="page-lead">{esc(data["lead"])}</p>
    <div class="page-actions">
      <a class="button button-dark" href="{esc(wa(message))}">Demander un prix <span class="button-arrow" aria-hidden="true">↗</span></a>
      <a class="button button-quiet" href="#produits">Voir la sélection</a>
    </div>
    <p class="page-note">Prix, stock et délai confirmés sur WhatsApp avant tout engagement.</p>
  </section>

  <section class="page-section shell" id="produits">
    <div class="section-head-simple">
      <div>
        <p class="section-label"><span>SMC</span> {esc(data["name"])}</p>
        <h2>Choisissez.<br><em>Nous confirmons le reste.</em></h2>
      </div>
      <p>{esc(data["intro"])}</p>
    </div>
    <div class="page-product-grid">{cards}</div>{brands}
    <div class="category-strip" aria-label="Autres catégories">{category_strip}</div>
    <details class="credits">
      <summary>Crédits visuels</summary>
      {data["credit"]}
    </details>
  </section>

  <section class="page-section shell">
    <div class="detail-grid">
      <div class="detail-panel">
        <h2>Ce que nous confirmons</h2>
        <p>Le modèle exact, la configuration, le prix, le stock et le délai sont vérifiés avant tout engagement. Vous gardez un interlocuteur unique jusqu'à la remise.</p>
      </div>
      <div class="detail-panel">
        <h2>Comment commander</h2>
        <ol>
          <li>Envoyez le modèle et la configuration souhaités sur WhatsApp.</li>
          <li>Nous vérifions le stock, le prix et le délai.</li>
          <li>Vous validez, puis nous organisons la remise à Ouagadougou, Abidjan ou Accra.</li>
        </ol>
      </div>
    </div>
  </section>
</main>
"""
    html_page += footer("../")
    html_page += "\n</body>\n</html>\n"
    return html_page


def product_page(product):
    category = product["category"]
    category_data = CATEGORIES[category]
    page_url = BASE + category + "/" + product["slug"] + ".html"
    canonical = page_url
    message = f"Bonjour SMC INTERNATIONAL BUSINESS, je souhaite le prix et la disponibilité de {product['name']}."
    is_auto = category == "automobile"
    specs = product.get("specs") or [
        ("Capacités", ", ".join(product["options"])),
        ("Couleurs", ", ".join(product["colors"])),
        ("Prix", "Sur devis"),
        ("Disponibilité", "Confirmée sur WhatsApp"),
        ("Remise", "Ouagadougou, Abidjan et Accra"),
    ]
    spec_rows = "".join(
        f'<div><dt>{esc(label)}</dt><dd>{esc(value)}</dd></div>'
        for label, value in specs
    )
    additional_properties = [
        {"@type": "PropertyValue", "name": label, "value": value}
        for label, value in specs
    ]
    product_schema = {
        "@type": "Vehicle" if is_auto else "Product",
        "@id": page_url + "#product",
        "name": product["name"],
        "image": [BASE + product["image"]],
        "description": product["description"],
        "brand": {"@type": "Brand", "name": product["brand"]},
        "category": product["category_label"],
        "url": page_url,
        "additionalProperty": additional_properties,
        "offers": {
            "@type": "Offer",
            "url": page_url,
            "availability": "https://schema.org/InStock",
            "seller": {"@type": "Organization", "name": "SMC INTERNATIONAL BUSINESS"},
        },
    }
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "@id": BASE + "#website",
                "url": BASE,
                "name": "SMC INTERNATIONAL BUSINESS",
                "inLanguage": "fr",
            },
            {
                "@type": "WebPage",
                "@id": page_url + "#page",
                "url": page_url,
                "name": product["name"] + " | SMC INTERNATIONAL BUSINESS",
                "description": product["description"],
                "inLanguage": "fr",
                "isPartOf": {"@id": BASE + "#website"},
                "mainEntity": {"@id": page_url + "#product"},
                "breadcrumb": {"@id": page_url + "#breadcrumb"},
            },
            product_schema,
            breadcrumb_schema(
                [
                    ("Accueil", "index.html"),
                    (category_data["name"], f"{category}/index.html"),
                    (product["name"], None),
                ],
                page_url,
            ),
        ],
    }
    credit = f"""
    <details class="credits">
      <summary>Crédits visuels</summary>
      {product["credit"]}
    </details>"""
    html_page = head(
        product["name"] + " | SMC INTERNATIONAL BUSINESS",
        product["description"],
        canonical,
        product["image"],
        schema,
        prefix="../",
        og_type="product",
        preload=product["image"],
    )
    html_page += header("../", category)
    html_page += f"""
<main id="main" class="page-main">
  <section class="shell">
{breadcrumb([("Accueil", "index.html"), (category_data["name"], f"{category}/index.html"), (product["name"], None)])}
    <div class="product-detail">
      <div class="product-detail-media{" is-auto" if is_auto else ""}">
        {img_tag(product["image"], product["image_alt"], lazy=False, priority=True)}
      </div>
      <div class="product-detail-copy">
        <p class="section-label"><span>{esc(product["category_label"])}</span> Sur devis</p>
        <h1>{product["h1"]}</h1>
        <p class="page-lead">{esc(product["description"])}</p>
        <dl class="spec-list">{spec_rows}</dl>
        <div class="page-actions">
          <a class="button button-dark" href="{esc(wa(message))}">Demander le prix <span class="button-arrow" aria-hidden="true">↗</span></a>
          <a class="button button-quiet" href="../{esc(category)}/index.html">Voir la catégorie {esc(category_data["name"])}</a>
        </div>
        <p class="page-note">Prix, stock et délai confirmés avant tout paiement. {"Photos d'illustration non contractuelles." if is_auto else "Photos non contractuelles."}</p>
      </div>
    </div>
  </section>

  <section class="page-section shell">
    <div class="detail-grid">
      <div class="detail-panel">
        <h2>Ce que nous confirmons</h2>
        <p>{"Le prix, l'année, le kilométrage, l'état et le délai sont confirmés avant tout engagement. Les photos sont des illustrations ; l'état réel du véhicule est documenté." if is_auto else "Le prix, la configuration, la couleur, le stock et le délai sont confirmés avant tout engagement. Le produit est remis à Ouagadougou, Abidjan ou Accra, ou expédié selon l'organisation convenue."}</p>
      </div>
      <div class="detail-panel">
        <h2>Comment commander</h2>
        <ol>
          <li>Envoyez le modèle et la configuration souhaités sur WhatsApp.</li>
          <li>Nous vérifions le stock, le prix et le délai.</li>
          <li>Vous validez, puis nous organisons la remise.</li>
        </ol>
      </div>
    </div>
    {credit}
  </section>
</main>
"""
    html_page += footer("../")
    html_page += "\n</body>\n</html>\n"
    return html_page


def update_sitemap():
    path = ROOT / "sitemap.xml"
    ET.register_namespace("", SITEMAP_NS)
    ET.register_namespace("image", IMAGE_NS)
    tree = ET.parse(path)
    root = tree.getroot()
    existing = {
        loc.text for loc in root.findall(f"{{{SITEMAP_NS}}}url/{{{SITEMAP_NS}}}loc") if loc.text
    }
    entries = []
    for slug, data in CATEGORIES.items():
        entries.append((BASE + slug + "/", "0.8", data["products"][0]["image"], data["name"]))
        for product in data["products"]:
            entries.append((BASE + slug + "/" + product["slug"] + ".html", "0.7", product["image"], product["name"]))
    for url, priority, image, title in entries:
        if url in existing:
            continue
        url_el = ET.SubElement(root, f"{{{SITEMAP_NS}}}url")
        ET.SubElement(url_el, f"{{{SITEMAP_NS}}}loc").text = url
        ET.SubElement(url_el, f"{{{SITEMAP_NS}}}lastmod").text = LAST_MOD
        ET.SubElement(url_el, f"{{{SITEMAP_NS}}}changefreq").text = "weekly"
        ET.SubElement(url_el, f"{{{SITEMAP_NS}}}priority").text = priority
        image_el = ET.SubElement(url_el, f"{{{IMAGE_NS}}}image")
        ET.SubElement(image_el, f"{{{IMAGE_NS}}}loc").text = BASE + image
        ET.SubElement(image_el, f"{{{IMAGE_NS}}}title").text = title
    ET.indent(tree, space="  ")
    tree.write(path, encoding="UTF-8", xml_declaration=True)


def main():
    for slug, data in CATEGORIES.items():
        directory = ROOT / slug
        directory.mkdir(exist_ok=True)
        (directory / "index.html").write_text(category_page(slug, data), encoding="utf-8")
        for product in data["products"]:
            (directory / (product["slug"] + ".html")).write_text(product_page(product), encoding="utf-8")
    update_sitemap()
    print("Generated category and product pages.")


if __name__ == "__main__":
    main()
