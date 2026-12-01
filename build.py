# Builds every page, plus sitemap.xml, robots.txt and llms.txt.
# Run:  python3 build.py
# When the domain is bought, change SITE below and run it again.

import json, html, datetime, pathlib
from urllib.parse import quote_plus

# ---------------- Settings (change these, then rebuild) ----------------
SITE = "https://marotholielectricalservices.co.za"
NAME = "Marotholi Electrical Services"
LEGAL = "Marotholi Electrical Services (Pty) Ltd"
OWNER = "Junior Marotholi"
PHONE_DISPLAY = "069 164 4283"
PHONE_TEL = "0691644283"
PHONE_INTL = "+27691644283"
WHATSAPP = "27691644283"
EMAIL = "marotholielectricalservices@gmail.com"
TODAY = datetime.date.today().isoformat()
# -----------------------------------------------------------------------

ROOT = pathlib.Path(__file__).parent
esc = html.escape

BOLT = '<svg viewBox="0 0 24 24" class="nav-bolt" aria-hidden="true"><path d="M13 2L4 14h6l-1 8 9-12h-6l1-8z"/></svg>'
SUN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7a5 5 0 100 10 5 5 0 000-10zm0-5l1.5 3h-3L12 2zm0 20l-1.5-3h3L12 22zM2 12l3-1.5v3L2 12zm20 0l-3 1.5v-3L22 12zM4.9 4.9l3.2 1.1-2.1 2.1-1.1-3.2zm14.2 14.2l-3.2-1.1 2.1-2.1 1.1 3.2zM4.9 19.1L6 15.9l2.1 2.1-3.2 1.1zM19.1 4.9L18 8.1 15.9 6l3.2-1.1z"/></svg>'

NAV = [("/electrical-services", "Electrical"), ("/solar-installation", "Solar"), ("/backup-power", "Backup power"), ("/areas", "Areas"), ("/quote", "Get a quote")]

WA_LINK = f"https://wa.me/{WHATSAPP}?text=" + "Hi%20Marotholi%20Electrical%2C%20I%27d%20like%20a%20quote%20for%20"
QUOTE_MAIL = f"mailto:{EMAIL}?subject=Quote%20request"

CREDENTIAL = f"""<div class="credential">{SUN}<div><strong>Led by a SAPVIA-assessed PV GreenCard installer</strong>
<p>Our solar work is led by an installer who has passed the SAPVIA PV GreenCard Assessment, the South African PV Industry Association's test of solar installation skills, covering both theory and practical work.</p></div></div>"""


CALC_ITEMS = [  # (name, note, running watts, surge watts, default count)
    ("LED lights", "per bulb", 10, 0, 6),
    ("Wi-Fi router", "", 15, 0, 1),
    ("TV", "", 100, 0, 1),
    ("Decoder", "DStv, Openview", 25, 0, 1),
    ("Phone charging", "per phone", 10, 0, 2),
    ("Laptop", "", 65, 0, 0),
    ("Fridge or fridge-freezer", "average use", 150, 800, 1),
    ("Chest freezer", "average use", 120, 600, 0),
    ("Desktop computer and screen", "", 200, 0, 0),
    ("Alarm and cameras", "", 30, 0, 0),
    ("Fan", "", 60, 0, 0),
]
def calc_html():
    rows = "".join(
        f'<li data-item="{esc(n)}" data-w="{w}" data-surge="{sg}"><span class="calc-name">{esc(n)}{f"<small>{esc(note)}</small>" if note else ""}</span>'
        f'<span class="stepper"><button type="button" data-step="-1" aria-label="Fewer {esc(n)}">&minus;</button>'
        f'<input type="number" inputmode="numeric" min="0" max="30" value="{d}" aria-label="Number of {esc(n)}">'
        f'<button type="button" data-step="1" aria-label="More {esc(n)}">+</button></span></li>' for n, note, w, sg, d in CALC_ITEMS)
    return f"""<section class="prose" id="calculator"><div class="wrap">
<h2>How big a system do you need?</h2>
<p>Choose what you want to keep running during an outage and for how long. You'll get a rough size, and you can send it straight to us for a proper quote.</p>
<div class="calc" data-calc>
<ul class="calc-list">{rows}</ul>
<div class="field" style="max-width:280px"><label for="hours">Hours of backup you want</label>
<select id="hours" name="hours"><option value="2">2 hours</option><option value="4" selected>4 hours</option><option value="6">6 hours</option><option value="8">8 hours</option><option value="12">12 hours (overnight)</option></select></div>
<div class="calc-result" data-result aria-live="polite"></div>
<button type="button" class="btn btn-primary" data-calc-wa>Send this to us on WhatsApp</button>
<p class="calc-note">Kettles, geysers, stoves, irons and heaters use far more power. If you need those on backup, mention it and we'll size a bigger system.</p>
</div></div></section>"""

# ---------------- Services ----------------
ELECTRICAL = [
    ("Electrical installations", "Residential and commercial"),
    ("Maintenance and repairs", "Keeping existing systems safe and working"),
    ("Fault-finding and troubleshooting", "Tracking down the problem, not just the symptom"),
    ("Distribution board installs and wiring", "DB boards fitted and wired correctly"),
    ("Lighting installation", "LED, downlights, outdoor lighting"),
    ("Power outlets and sockets", "New points fitted where you need them"),
    ("Appliance installation", "Connected safely and correctly"),
    ("Wiring and rewiring", "Full building wiring, old or new"),
]

SOLAR = [
    {
        "slug": "solar-installation",
        "name": "Solar panel installation",
        "short": "Rooftop solar systems for homes and businesses",
        "title": "Solar Panel Installation in South Africa | Marotholi Electrical",
        "desc": "Rooftop solar panel installation for homes and businesses by a SAPVIA-assessed PV GreenCard installer. Gauteng based, working nationwide. Call 069 164 4283.",
        "h1": "Solar panel installation",
        "lede": "Rooftop solar for homes and businesses, installed by a qualified electrician who is a SAPVIA-assessed PV GreenCard installer.",
        "body": f"""
<section class="prose"><div class="wrap">
<h2>What the job involves</h2>
<p>A solar system is electrical work first. Panels on the roof produce DC power, an inverter turns it into the AC power your home uses, and everything has to connect safely to your distribution board. That is why it should be installed by someone who knows both the solar side and the wiring side.</p>
<ul>
<li>A site visit to look at your roof, your distribution board and how you use power.</li>
<li>A system sized to what you actually need, not the biggest one possible.</li>
<li>Panel mounting, cabling, protection devices and the connection to your board.</li>
<li>Testing everything before handover, and showing you how your system works.</li>
</ul>
<h2>Grid-tied or hybrid?</h2>
<p><strong>Grid-tied</strong> systems use solar power during the day and the grid the rest of the time. They cost less, but switch off during a power cut for safety.</p>
<p><strong>Hybrid</strong> systems add batteries, so you keep power during outages and at night. If backup is the main reason you want solar, see <a href="/backup-power">inverter and battery backup</a>.</p>
{CREDENTIAL}
</div></section>""",
        "faq": [
            ("Do I need batteries with solar panels?", "No. A grid-tied system works without batteries and lowers your daytime electricity use. You need batteries if you want power during outages or at night."),
            ("What is a PV GreenCard installer?", "Someone who has passed the SAPVIA PV GreenCard Assessment, the South African PV Industry Association's test of solar installation skills. Our solar work is led by a SAPVIA-assessed PV GreenCard installer."),
            ("Do you install outside Gauteng?", "Yes. We are based in Gauteng and take solar jobs across South Africa. Call or WhatsApp to check availability for your area."),
        ],
    },
    {
        "slug": "backup-power",
        "name": "Inverter and battery backup",
        "short": "Keep the lights on during outages",
        "title": "Inverter & Battery Backup Installation | Marotholi Electrical",
        "desc": "Inverter and battery backup systems installed safely by a qualified electrician and PV GreenCard installer. Keep power during outages. Gauteng and nationwide.",
        "h1": "Inverter and battery backup",
        "lede": "Backup power that switches over by itself when the grid goes down, sized for the things you actually need to keep running.",
        "body": f"""
<section class="prose"><div class="wrap">
<h2>How a backup system works</h2>
<p>An inverter with batteries stores power while the grid is on. When the power goes off, it switches over automatically and runs the circuits connected to it. Add solar panels later and the same system can charge from the sun.</p>
<h2>Planning it properly</h2>
<ul>
<li><strong>What must stay on?</strong> Lights, Wi-Fi, TV, fridge and plugs are common. Geysers, stoves and kettles use far more power.</li>
<li><strong>For how long?</strong> Battery size decides how many hours you get.</li>
<li><strong>Which circuits?</strong> Essential circuits are separated at the distribution board so the backup only feeds what it was designed for.</li>
<li><strong>Room to grow.</strong> Choosing an inverter that can take solar panels later saves money down the line.</li>
</ul>
<p>Wiring a backup system into a house is mains electrical work. Done badly, it can feed power back into the grid or overload circuits. Have it installed by a qualified electrician.</p>
{CREDENTIAL}
</div></section>""" + calc_html(),
        "faq": [
            ("Can a backup system run my geyser or stove?", "It can, but it needs a much larger system. Most homes keep lights, plugs, Wi-Fi, TV and the fridge on backup, and leave heavy appliances on the grid."),
            ("Can I add solar panels later?", "Yes, if the inverter supports solar input. We plan for that from the start if you think you'll add panels."),
        ],
    },
    {
        "slug": "solar-geysers",
        "name": "Solar geysers",
        "short": "Hot water heated by the sun",
        "title": "Solar Geyser Installation | Marotholi Electrical Services",
        "desc": "Solar geyser installation and solar water heating for homes. Cut the electricity your geyser uses. Gauteng based, working across South Africa.",
        "h1": "Solar geysers",
        "lede": "Hot water heated by the sun, with an electric element as backup for cloudy days.",
        "body": f"""
<section class="prose"><div class="wrap">
<h2>Why a solar geyser</h2>
<p>Heating water is often one of the biggest electricity costs in a home. A solar geyser uses the sun to do most of that work, and the electric element only switches on when the sun can't keep up.</p>
<h2>What we do</h2>
<ul>
<li>New solar geyser installations.</li>
<li>Converting an existing geyser to solar heating, where the setup allows it.</li>
<li>Wiring the backup element, thermostat and any timer or controller safely.</li>
</ul>
<p class="muted">Every home is different. We look at your roof, your existing geyser and your water use before recommending a system.</p>
</div></section>""",
        "faq": [
            ("Will I still have hot water on cloudy days?", "Yes. The electric backup element heats the water when there isn't enough sun."),
            ("Can my current geyser be converted?", "Sometimes. It depends on the geyser, its age and the roof. We check on site before recommending a conversion or a new unit."),
        ],
    },
    {
        "slug": "solar-maintenance",
        "name": "Solar maintenance and repairs",
        "short": "Fault-finding, checks and upgrades",
        "title": "Solar Maintenance & Repairs | Marotholi Electrical Services",
        "desc": "Solar system maintenance, fault-finding and repairs for panels, inverters and batteries. Qualified electrician and PV GreenCard installer. Gauteng and nationwide.",
        "h1": "Solar maintenance and repairs",
        "lede": "When a solar or backup system stops performing, we find out why and fix it.",
        "body": f"""
<section class="prose"><div class="wrap">
<h2>Common problems we look at</h2>
<ul>
<li>Panels producing less power than they should.</li>
<li>Inverter errors, alarms or a system that won't switch over during an outage.</li>
<li>Batteries that run flat faster than before.</li>
<li>Tripping breakers, loose connections and damaged cabling.</li>
<li>Systems installed by someone else that never worked properly.</li>
</ul>
<h2>Checks and upgrades</h2>
<p>A routine check covers connections, protection devices, cabling and how the system is performing. If you need more capacity, we can advise on adding panels or batteries.</p>
{CREDENTIAL}
</div></section>""",
        "faq": [
            ("Do you repair systems installed by other companies?", "Yes. We find the fault first and tell you what it will take to fix before starting."),
        ],
    },
]

ELECTRICAL_PAGE = {
    "slug": "electrical-services",
    "name": "Electrical services",
    "title": "Electrician for Homes & Businesses | Marotholi Electrical Services",
    "desc": "Qualified electrician for installations, fault-finding, DB boards, lighting, plugs and rewiring. Residential and commercial. Gauteng based, working nationwide.",
    "h1": "Electrical services",
    "lede": "Residential and commercial electrical work, from a single faulty plug point to a full rewire, done by a qualified electrician.",
}

# ---------------- Areas ----------------
GAUTENG = [
    ("City of Tshwane (Pretoria)", ["Soshanguve", "Mabopane", "Ga-Rankuwa", "Winterveldt", "Akasia", "Rosslyn", "Pretoria North", "Montana", "Wonderboom", "Sinoville", "Hammanskraal", "Temba", "Pretoria CBD", "Hatfield", "Arcadia", "Sunnyside", "Pretoria East", "Menlyn", "Garsfontein", "Faerie Glen", "Silverton", "Mamelodi", "Eersterust", "Atteridgeville", "Laudium", "Centurion", "Midstream", "Irene", "Olievenhoutbosch", "Bronkhorstspruit"]),
    ("City of Johannesburg", ["Johannesburg CBD", "Soweto", "Protea Glen", "Diepkloof", "Lenasia", "Orange Farm", "Randburg", "Sandton", "Rosebank", "Fourways", "Midrand", "Diepsloot", "Alexandra", "Roodepoort", "Florida", "Northcliff", "Melville", "Bryanston", "Rivonia", "Kya Sand"]),
    ("Ekurhuleni (East Rand)", ["Kempton Park", "Tembisa", "Edenvale", "Germiston", "Boksburg", "Benoni", "Alberton", "Katlehong", "Thokoza", "Vosloorus", "Springs", "Brakpan", "Nigel", "Daveyton", "Olifantsfontein"]),
    ("West Rand", ["Krugersdorp", "Randfontein", "Mogale City", "Westonaria", "Carletonville", "Kagiso"]),
    ("Sedibeng (Vaal)", ["Vereeniging", "Vanderbijlpark", "Sebokeng", "Evaton", "Meyerton", "Heidelberg"]),
]

PROVINCES = [
    ("North West", ["Rustenburg", "Brits", "Hartbeespoort", "Mahikeng", "Klerksdorp", "Potchefstroom", "Lichtenburg", "Vryburg", "Mogwase"]),
    ("Limpopo", ["Polokwane", "Mokopane", "Bela-Bela", "Modimolle", "Lephalale", "Thohoyandou", "Tzaneen", "Phalaborwa", "Musina", "Giyani", "Burgersfort"]),
    ("Mpumalanga", ["Mbombela (Nelspruit)", "White River", "eMalahleni (Witbank)", "Middelburg", "Secunda", "Ermelo", "Standerton", "Lydenburg", "KwaMhlanga", "Siyabuswa"]),
    ("Free State", ["Bloemfontein", "Welkom", "Kroonstad", "Sasolburg", "Bethlehem", "Parys", "Harrismith", "QwaQwa (Phuthaditjhaba)"]),
    ("KwaZulu-Natal", ["Durban", "Umhlanga", "Pinetown", "Ballito", "Pietermaritzburg", "Richards Bay", "Empangeni", "Newcastle", "Ladysmith", "Port Shepstone", "Umlazi", "Chatsworth"]),
    ("Eastern Cape", ["Gqeberha (Port Elizabeth)", "Kariega (Uitenhage)", "East London", "Mthatha", "Makhanda (Grahamstown)", "Queenstown (Komani)", "Jeffreys Bay"]),
    ("Western Cape", ["Cape Town", "Bellville", "Durbanville", "Khayelitsha", "Mitchells Plain", "Stellenbosch", "Paarl", "Somerset West", "Worcester", "George", "Knysna", "Mossel Bay"]),
    ("Northern Cape", ["Kimberley", "Upington", "Kuruman", "Springbok", "Kathu", "De Aar"]),
]
ALL_PROVINCES = ["Gauteng"] + [p for p, _ in PROVINCES]

# ---------------- Shared pieces ----------------
def header(current="", solid=True):
    cur = ' aria-current="page"'
    links = "".join(f'<a href="{h}"{cur if h == current else ""}>{t}</a>' for h, t in NAV)
    mobile = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    return f"""<a class="skip-link" href="#main">Skip to content</a>
<header class="nav{' nav--solid' if solid else ''}">
  <a class="nav-mark" href="/" aria-label="{NAME}, home">{BOLT}<span class="nav-name">Marotholi<em>Electrical</em></span></a>
  <nav class="nav-links" aria-label="Primary">{links}</nav>
  <a class="nav-call" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>
  <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="mobileMenu"><span></span><span></span><span></span></button>
</header>
<div class="mobile-menu" id="mobileMenu">{mobile}<a href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></div>"""

def footer():
    services = "".join(f'<a href="/{s["slug"]}">{s["name"]}</a>' for s in SOLAR)
    return f"""<footer class="footer">
  <div class="wrap footer-grid">
    <div class="footer-mark">{BOLT.replace('class="nav-bolt" ', '')}<span>{LEGAL}</span></div>
    <div class="footer-links"><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>
    <nav class="footer-nav" aria-label="Footer"><a href="/electrical-services">Electrical services</a>{services}<a href="/areas">Areas we serve</a></nav>
    <p class="footer-copy">&copy; <span id="year"></span> {LEGAL}. Gauteng based, working across South Africa.</p>
  </div>
</footer>
<nav class="action-bar" aria-label="Quick contact"><a href="tel:{PHONE_TEL}">Call</a><a href="https://wa.me/{WHATSAPP}">WhatsApp</a><a class="primary" href="/quote">Get a quote</a></nav>"""

def head(title, desc, path, ld, extra=""):
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="en-ZA" data-wa="{WHATSAPP}" data-mail="{EMAIL}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/frames/frame_121.jpg">
<meta property="og:locale" content="en_ZA">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="96x96" href="/assets/img/favicon-96.png">
<link rel="icon" type="image/png" sizes="192x192" href="/assets/img/favicon-192.png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#0a0a08">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@600;700;800&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script defer src="/_vercel/insights/script.js"></script>{extra}
</head>"""

def business_ld():
    catalog = [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "description": d}} for n, d in ELECTRICAL]
    catalog += [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": f"{SITE}/{s['slug']}"}} for s in SOLAR]
    return {
        "@type": "Electrician",
        "@id": f"{SITE}/#business",
        "name": NAME,
        "legalName": LEGAL,
        "url": SITE + "/",
        "telephone": PHONE_INTL,
        "email": EMAIL,
        "image": f"{SITE}/assets/frames/frame_121.jpg",
        "slogan": "Electric solutions at hand",
        "description": "Residential and commercial electrician and solar installer. Electrical installations, fault-finding, DB boards, rewiring, solar panels, inverter and battery backup, and solar geysers.",
        "areaServed": [{"@type": "Country", "name": "South Africa"}] + [{"@type": "AdministrativeArea", "name": p} for p in ALL_PROVINCES],
        "founder": {
            "@type": "Person", "name": OWNER, "jobTitle": "Electrician and solar PV installer",
            "hasCredential": {
                "@type": "EducationalOccupationalCredential",
                "name": "SAPVIA PV GreenCard Assessment (assessed PV GreenCard installer)",
                "credentialCategory": "certification",
                "recognizedBy": {"@type": "Organization", "name": "South African Photovoltaic Industry Association (SAPVIA)", "url": "https://sapvia.co.za/"},
            },
        },
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Electrical and solar services", "itemListElement": catalog},
        "contactPoint": {"@type": "ContactPoint", "telephone": PHONE_INTL, "contactType": "customer service", "areaServed": "ZA", "availableLanguage": ["English"]},
    }

def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(items)]}

def faq_ld(faq):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

def faq_html(faq, title="Questions"):
    items = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)
    return f'<section class="faq" id="faq"><div class="wrap"><h2 class="section-title">{title}</h2>{items}</div></section>'

def cta(text="Tell us what needs doing and where. We'll get back to you with a quote."):
    return f"""<section class="cta-band" id="contact"><div class="wrap">
<h2 class="section-title">Get a quote</h2><p class="section-lede">{text}</p>
<div class="page-actions"><a class="btn btn-primary" href="/quote">Build your quote</a><a class="btn btn-ghost" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a>
<a class="btn btn-ghost" href="https://wa.me/{WHATSAPP}">WhatsApp</a></div>
</div></section>"""

def subpage(path, title, desc, h1, lede, body, faq=None, crumbs=None, current="", job="", tools=False):
    crumbs = crumbs or [("Home", "/"), (h1, path)]
    graph = [business_ld(), crumbs_ld(crumbs), {"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": title, "description": desc, "isPartOf": {"@id": f"{SITE}/#website"}, "about": {"@id": f"{SITE}/#business"}}]
    if faq: graph.append(faq_ld(faq))
    ld = {"@context": "https://schema.org", "@graph": graph}
    crumb_html = " / ".join(f'<a href="{p}">{esc(n)}</a>' if i < len(crumbs) - 1 else esc(n) for i, (n, p) in enumerate(crumbs))
    return f"""{head(title, desc, path, ld)}
<body>
{header(current)}
<main id="main">
<section class="page-hero"><div class="wrap">
<p class="crumbs">{crumb_html}</p>
<h1 class="page-title">{esc(h1)}</h1>
<p class="page-lede">{lede}</p>
{'' if path == "/quote" else f"""<div class="page-actions"><a class="btn btn-primary" href="/quote{'?job=' + quote_plus(job) if job else ''}">Get a quote</a><a class="btn btn-ghost" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></div>"""}
</div></section>
{body}
{faq_html(faq) if faq else ''}
{'' if path == "/quote" else cta()}
</main>
{footer()}
<script src="/site.js"></script>{'<script src="/tools.js"></script>' if tools else ''}
</body>
</html>
"""

def write(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)

# ---------------- Pages ----------------
pages = []  # (path, priority)

# Solar service pages
for s in SOLAR:
    others = "".join(f'<a class="card" href="/{o["slug"]}"><span class="card-title">{o["name"]}</span><span class="card-note">{o["short"]}</span><span class="card-more">Read more</span></a>' for o in SOLAR if o is not s)
    body = s["body"] + f'<section class="prose"><div class="wrap"><h2>Other solar services</h2><div class="card-grid">{others}</div><p style="margin-top:22px">We cover Gauteng and work across South Africa. <a href="/areas">See the areas we serve.</a></p></div></section>'
    write(f'{s["slug"]}.html', subpage(f'/{s["slug"]}', s["title"], s["desc"], s["h1"], s["lede"], body, s["faq"], [("Home", "/"), ("Solar", "/solar-installation"), (s["h1"], f'/{s["slug"]}')] if s["slug"] != "solar-installation" else [("Home", "/"), (s["h1"], "/solar-installation")], current=(f'/{s["slug"]}' if s["slug"] == "backup-power" else "/solar-installation"), job=s["name"], tools=(s["slug"] == "backup-power")))
    pages.append((f'/{s["slug"]}', "0.8"))

# Electrical page
e = ELECTRICAL_PAGE
el_items = "".join(f'<li><span class="service-index">{i+1:02d}</span><span class="service-name">{n}</span><span class="service-note">{d}</span></li>' for i, (n, d) in enumerate(ELECTRICAL))
el_body = f"""<section class="prose"><div class="wrap">
<h2>What we do</h2>
<ol class="service-list">{el_items}</ol>
<h3>How a job runs</h3>
<ul>
<li>Tell us what's wrong or what you need, with photos if you can, by phone, WhatsApp or email.</li>
<li>We confirm when we can come out and what the visit involves.</li>
<li>On site, we find the actual cause before fixing anything, and explain what we found.</li>
<li>The work is done properly, tested, and the site is left safe and clean.</li>
</ul>
<p class="muted">Electrical work in South Africa must be done by a qualified person. If anything about the job is beyond what we can safely do, we'll tell you.</p>
</div></section>
<section class="prose" id="emergency"><div class="wrap emergency">
<h2>Power emergency?</h2>
<p><strong>If you smell burning, see sparks or smoke, or a plug or switch is hot to touch:</strong></p>
<ul>
<li>If you can do it safely, switch off the main switch at the distribution board.</li>
<li>Don't touch the damaged plug, switch or wiring, and keep children away.</li>
<li>If there's a fire, get everyone out and call emergency services first (112 from a cellphone).</li>
<li>Then call us on <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> to find and fix the fault.</li>
</ul>
<p class="muted">A breaker that keeps tripping is a warning, not a nuisance. Don't tape it up or swap it for a bigger one. Get the cause found.</p>
</div></section>
<section class="prose"><div class="wrap"><h2>Thinking about solar or backup power?</h2>
<p>Our solar work is led by a SAPVIA-assessed PV GreenCard installer. See <a href="/solar-installation">solar installation</a> and <a href="/backup-power">inverter and battery backup</a>.</p></div></section>"""
el_faq = [
    ("Do you do residential and commercial work?", "Yes. We work on homes, shops, offices and other commercial buildings."),
    ("My breaker keeps tripping. Can you find out why?", "Yes. Fault-finding is a big part of the work: we trace the cause, whether it's a faulty appliance, an overloaded circuit or damaged wiring, and fix that rather than just resetting the breaker."),
    ("Which areas do you cover?", "We're based in Gauteng and take jobs across South Africa. See the Areas page, then call or WhatsApp to check availability."),
]
write("electrical-services.html", subpage("/electrical-services", e["title"], e["desc"], e["h1"], e["lede"], el_body, el_faq, current="/electrical-services", job="Electrical work"))
pages.append(("/electrical-services", "0.8"))

# Areas page
def town_list(towns):
    return '<ul class="town-list">' + "".join(f"<li>{esc(t)}</li>" for t in towns) + "</ul>"
gauteng_html = "".join(f"<h3>{esc(region)}</h3>{town_list(towns)}" for region, towns in GAUTENG)
prov_html = "".join(f'<div class="province" id="{p.lower().replace(" ", "-")}"><h2>{esc(p)}</h2>{town_list(towns)}<p class="muted" style="margin-top:12px">Solar and electrical jobs in {esc(p)} by arrangement. Call or WhatsApp to check availability.</p></div>' for p, towns in PROVINCES)
chips = "".join(f'<li><a href="#{p.lower().replace(" ", "-")}" style="text-decoration:none">{p}</a></li>' for p in ALL_PROVINCES)
areas_body = f"""<section class="prose"><div class="wrap">
<ul class="province-chips">{chips}</ul>
<div class="province" id="gauteng"><h2>Gauteng</h2>
<p>Gauteng is our home base, so this is where we can usually get to you soonest.</p>
{gauteng_html}</div>
{prov_html}
<p class="muted" style="margin-top:26px">Don't see your town? We still may be able to help. Call or WhatsApp and tell us where you are.</p>
</div></section>"""
areas_faq = [
    ("Do you really work outside Gauteng?", "Yes. Gauteng is our base, and we take solar and electrical jobs in all nine provinces by arrangement. Call or WhatsApp to check availability for your area."),
    ("How quickly can you get to me?", "It depends on where you are and how busy we are. Gauteng jobs are usually quickest. Contact us and we'll give you a straight answer."),
]
write("areas.html", subpage("/areas", "Areas We Serve: Gauteng & All 9 Provinces | Marotholi Electrical", "Electrician and solar installer based in Gauteng, serving Pretoria, Johannesburg, Ekurhuleni and all nine provinces of South Africa. Check your area.", "Areas we serve", "Based in Gauteng and working across all nine provinces of South Africa.", areas_body, areas_faq, current="/areas"))
pages.append(("/areas", "0.7"))


# Quote page
def chips(group, options):
    return f'<div class="chips" role="radiogroup" data-group="{group}">' + "".join(
        f'<button type="button" class="chip" role="radio" aria-checked="false" data-value="{esc(o)}">{esc(o)}</button>' for o in options) + "</div>"
JOBS = ["Electrical work", "Fault-finding", "DB board", "Lighting", "Plugs and sockets", "Rewiring"] + [s["name"] for s in SOLAR]
prov_opts = "".join(f"<option>{p}</option>" for p in ALL_PROVINCES)
quote_body = f"""<section class="prose"><div class="wrap">
<form class="qb" data-qb novalidate onsubmit="return false">
<fieldset><legend><span>1</span> What do you need?</legend>{chips("job", JOBS)}</fieldset>
<fieldset><legend><span>2</span> What kind of property?</legend>{chips("place", ["House", "Flat or townhouse", "Business or shop", "Other"])}</fieldset>
<fieldset><legend><span>3</span> Where are you?</legend>
<div class="field-row"><div class="field"><label for="town">Town or suburb</label><input id="town" name="town" autocomplete="address-level2" placeholder="e.g. Soshanguve Block L"></div>
<div class="field"><label for="province">Province</label><select id="province" name="province">{prov_opts}</select></div></div></fieldset>
<fieldset><legend><span>4</span> How soon?</legend>{chips("when", ["Urgent: today", "This week", "This month", "Just getting prices"])}</fieldset>
<fieldset><legend><span>5</span> Anything else?</legend>
<div class="field"><label for="details">What's happening, or what do you want done?</label><textarea id="details" name="details" placeholder="e.g. Breaker trips when the kettle is on. Or: want backup for lights, TV and fridge."></textarea></div>
<div class="field" style="margin-top:12px;max-width:340px"><label for="name">Your name (optional)</label><input id="name" name="name" autocomplete="given-name"></div></fieldset>
<p class="crumbs" style="margin-bottom:8px">Your message</p>
<pre class="qb-preview" data-preview aria-live="polite"></pre>
<div class="qb-actions"><button type="button" class="btn btn-primary" data-send-wa>Send on WhatsApp</button><a class="btn btn-ghost" data-send-mail href="#">Send by email</a></div>
<p class="qb-hint" data-hint></p>
</form>
<p class="muted" style="margin-top:28px">Prefer to talk? Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>. Thinking about backup power? Try the <a href="/backup-power#calculator">backup size calculator</a> first.</p>
</div></section>"""
q_faq = [("What happens after I send my message?", "We reply on WhatsApp or email, usually with a few questions or a time to come and look. Photos of the problem help us quote faster."),
         ("Does this form store my details?", "No. It only writes the message for you. Nothing is sent until you press send in WhatsApp or your email app.")]
write("quote.html", subpage("/quote", "Get a Quote | Marotholi Electrical Services", "Get a quote for electrical work, solar panels, backup power or solar geysers. Answer five quick questions and send your request on WhatsApp.", "Get a quote", "Answer five quick questions and we'll write the message for you. Send it on WhatsApp or by email.", quote_body, q_faq, current="/quote", tools=True))
pages.append(("/quote", "0.9"))

# Home page
home_faq = [
    ("What does Marotholi Electrical Services do?", "Residential and commercial electrical work (installations, fault-finding, DB boards, lighting, plugs, appliances and rewiring) plus solar: panel installation, inverter and battery backup, solar geysers, and solar maintenance."),
    ("Are your solar installers certified?", "Our solar work is led by a SAPVIA-assessed PV GreenCard installer: someone who has passed the South African PV Industry Association's PV GreenCard Assessment, covering both theory and practical installation."),
    ("Where do you work?", "We're based in Gauteng and work across all nine provinces of South Africa. See the Areas page for the towns and suburbs we cover."),
    ("How do I get a quote?", f"Call or WhatsApp {PHONE_DISPLAY}, or email {EMAIL}. Tell us what needs doing and where, with photos if you can."),
]
home_ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebSite", "@id": f"{SITE}/#website", "url": SITE + "/", "name": NAME, "inLanguage": "en-ZA"},
    business_ld(), faq_ld(home_faq)]}
el_list_home = "".join(f'<li><span class="service-index">{i+1:02d}</span><span class="service-name">{n}</span><span class="service-note">{d}</span></li>' for i, (n, d) in enumerate(ELECTRICAL))
solar_cards = "".join(f'<a class="card" href="/{s["slug"]}"><span class="card-title">{s["name"]}</span><span class="card-note">{s["short"]}</span><span class="card-more">Read more</span></a>' for s in SOLAR)
province_chips = "".join(f"<li>{p}</li>" for p in ALL_PROVINCES)
home = f"""{head("Marotholi Electrical | Electrician & Solar Installer, South Africa", "Qualified electrician and PV GreenCard solar installer. Wiring, fault-finding, DB boards, solar panels and backup power. Gauteng based, working nationwide.", "/", home_ld)}
<body>
{header("", solid=False)}
<main id="main">
<div id="top"></div>
<section class="hero" id="hero" aria-label="Introduction">
  <div class="hero-sticky">
    <canvas id="heroCanvas" aria-hidden="true"></canvas>
    <div class="hero-scrim"></div>
    <div class="hero-loader" id="heroLoader"><span class="hero-loader-bolt"><svg viewBox="0 0 24 24"><path d="M13 2L4 14h6l-1 8 9-12h-6l1-8z"/></svg></span></div>
    <div class="hero-copy">
      <h1 class="hero-copy-in">
        <span class="hero-eyebrow">Electrician &amp; solar installer · South Africa</span>
        <span class="hero-title">Electric<br>solutions<br>at hand.</span>
      </h1>
      <p class="hero-copy-out">
        <span class="hero-title hero-title--small">Ready when<br>you need us.</span>
        <span class="hero-actions"><a class="btn btn-primary" href="tel:{PHONE_TEL}">Call now</a><a class="btn btn-ghost" href="/quote">Get a quote</a></span>
      </p>
    </div>
    <div class="scroll-cue" id="scrollCue"><span>Scroll</span><span class="scroll-cue-line"></span></div>
  </div>
  <div class="hero-spacer" id="heroSpacer"></div>
</section>

<section class="services" id="services"><div class="wrap">
  <h2 class="section-title">Electrical work</h2>
  <p class="section-lede">Residential and commercial electrical work, done by a qualified electrician.</p>
  <ol class="service-list">{el_list_home}</ol>
  <p style="margin-top:24px"><a class="btn btn-ghost" href="/electrical-services">More about our electrical work</a></p>
</div></section>

<section class="solar" id="solar"><div class="wrap">
  <h2 class="section-title">Solar and backup power</h2>
  <p class="section-lede">Solar systems installed by someone who understands the electrical side too.</p>
  {CREDENTIAL}
  <div class="card-grid" style="margin-top:22px">{solar_cards}</div>
</div></section>

<section class="about" id="about"><div class="wrap about-grid">
  <div class="about-copy">
    <h2 class="section-title">About</h2>
    <p>{NAME} is a South African electrical and solar company working on homes and businesses. Every job is done by a qualified electrician, and our solar work is led by a SAPVIA-assessed PV GreenCard installer. The work ranges from a single faulty plug point to a full building rewire or a rooftop solar system, and every job gets the same attention: find the actual problem, fix it properly, leave the site safe.</p>
    <p>Electric solutions at hand is not just a line on a flyer. It is how the work gets done, on time and without shortcuts.</p>
  </div>
  <div class="about-frame"><img src="/assets/frames/frame_121.jpg" alt="Marotholi Electrical Services brand mark, a glowing lightning bolt" loading="lazy" width="1024" height="576"></div>
</div></section>

<section class="areas-teaser" id="areas"><div class="wrap">
  <h2 class="section-title">Where we work</h2>
  <p class="section-lede">Based in Gauteng and working across all nine provinces.</p>
  <ul class="province-chips">{province_chips}</ul>
  <a class="btn btn-ghost" href="/areas">See all areas and suburbs</a>
</div></section>

{faq_html(home_faq)}

<section class="contact" id="contact"><div class="wrap">
  <h2 class="section-title">Get in touch</h2>
  <p class="section-lede">Call, WhatsApp, or send an email. Tell us what needs doing and where.</p>
  <div class="contact-grid">
    <a class="contact-card" href="tel:{PHONE_TEL}"><span class="contact-label">Phone / WhatsApp</span><span class="contact-value">{PHONE_DISPLAY}</span></a>
    <a class="contact-card" href="{QUOTE_MAIL}"><span class="contact-label">Email</span><span class="contact-value">{EMAIL}</span></a>
  </div>
</div></section>
</main>
{footer()}
<script src="/script.js"></script>
</body>
</html>
"""
write("index.html", home)
pages.insert(0, ("/", "1.0"))

# 404
nf = f"""{head("Page not found | Marotholi Electrical Services", "This page doesn't exist.", "/404", {"@context": "https://schema.org", "@type": "WebPage", "name": "Page not found"}, extra='\n<meta name="robots" content="noindex">')}
<body>
{header()}
<main id="main"><section class="page-hero notfound"><div class="wrap">
<h1 class="page-title">Page not found</h1>
<p class="page-lede">That page doesn't exist. Try the home page, or call us if you need an electrician or solar installer.</p>
<div class="page-actions"><a class="btn btn-primary" href="/">Home</a><a class="btn btn-ghost" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></div>
</div></section></main>
{footer()}
<script src="/site.js"></script>
</body></html>
"""
write("404.html", nf)

# sitemap, robots, llms
urls = "".join(f"<url><loc>{SITE}{p if p != '/' else '/'}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n" for p, pr in pages)
write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
llms = [f"# {NAME}", "", f"> {LEGAL}: an electrical and solar company. Work done by qualified electricians; solar work led by a SAPVIA-assessed PV GreenCard installer. Based in Gauteng, South Africa, and working across all nine provinces.", "",
        f"- Phone / WhatsApp: {PHONE_DISPLAY}", f"- Email: {EMAIL}", "", "## Services", ""]
llms += [f"- [Electrical services]({SITE}/electrical-services): " + ", ".join(n.lower() for n, _ in ELECTRICAL)]
llms += [f"- [{s['name']}]({SITE}/{s['slug']}): {s['short']}" for s in SOLAR]
llms += ["", "## Areas", "", f"- [Areas we serve]({SITE}/areas): Gauteng (Tshwane, Johannesburg, Ekurhuleni, West Rand, Sedibeng) and " + ", ".join(p for p, _ in PROVINCES), ""]
write("llms.txt", "\n".join(llms))
print("Built", len(pages), "pages for", SITE)
