#!/usr/bin/env python3
"""Write the static pages. Run from anywhere; output is the repo root.

Internal links are stored as site-root paths (`/programi/...`, `/css/site.css`)
and written out relative to each page, so the same files work locally and
under a GitHub Pages project subpath. External URLs are left unchanged.
"""

import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

_ROOT_ATTR = re.compile(r'\b(?P<attr>href|src)="(?P<url>/[^"]*)"')


def site_href(root_href: str, page_rel: str) -> str:
    """Map a site-root path to a relative URL from the page that emits it."""
    if not root_href.startswith("/") or root_href.startswith("//"):
        return root_href
    path, hashpart = root_href, ""
    if "#" in root_href:
        path, frag = root_href.split("#", 1)
        hashpart = "#" + frag
    path = path[1:]
    page_dir = Path(page_rel).parent
    target = Path(path) if path else Path(".")
    rel = os.path.relpath(target, page_dir).replace("\\", "/")
    directory = path == "" or path.endswith("/")
    if rel == ".":
        rel = "./"
    elif directory and not rel.endswith("/"):
        rel += "/"
    return rel + hashpart


def relativize(html: str, page_rel: str) -> str:
    def repl(match):
        return f'{match.group("attr")}="{site_href(match.group("url"), page_rel)}"'

    return _ROOT_ATTR.sub(repl, html)


CHEV = (
    '<svg class="chev" viewBox="0 0 16 16" width="16" height="16" aria-hidden="true">'
    '<path d="M2.5 8h11M9 3.5 13.5 8 9 12.5" fill="none" stroke="currentColor" '
    'stroke-width="1.5" stroke-linecap="square" stroke-linejoin="miter"/></svg>'
)

MENU = [
    ("Na početnoj", [
        ("home-programi", "Programi", "/#programi"),
        ("home-podkast", "Podkast", "/#podkast"),
        ("home-konferencija", "Konferencija", "/#konferencija"),
        ("home-video", "AI Video Editor", "/#video"),
        ("home-o-meni", "O meni", "/#o-meni"),
    ]),
    ("Programi", [
        ("cts", "Claude Turbo Starter", "/programi/claude-turbo-starter/"),
        ("eks", "70 Claude Eksperata", "/programi/70-claude-eksperata/"),
        ("aipl", "AI Profit Lab", "/programi/ai-profit-lab/"),
        ("igd", "Instagram Dominacija 2.0", "/programi/instagram-dominacija/"),
        ("ica", "InfoCash Akcelerator", "/programi/infocash-akcelerator/"),
    ]),
    ("Projekti", [
        ("pod", "Biznis priče, podkast", "/projekti/biznis-price-podkast/"),
        ("kon", "Biznis priče, konferencija", "/projekti/biznis-price-konferencija/"),
        ("vid", "AI Video Editor", "/projekti/ai-video-editor/"),
        ("ome", "O meni", "/o-meni/"),
    ]),
]

CIRCLE = "https://ai-profit-lab.circle.so/"
# FAQ na /sp/claude-turbo-starter/ i opis proizvoda, ista rečenica na svakom mestu.
ONE_EURO = (
    "Kupci kursa mogu da je isprobaju prvi mesec za 1€, zatim 57€ mesečno, "
    "a otkazuju kad god žele."
)
MAIL = "mailto:podrska@vladsdigital.com"


def btn(href, label):
    return f'<a class="btn" href="{href}"><span>{label}</span>{CHEV}</a>'


def details(href):
    return f'<a class="text-link" href="{href}">Detalji programa</a>'


def row_actions(local, external):
    return f'<div class="row-action">{details(local)}{external}</div>'


def notify(ids):
    summary, text, err, email, help_id, status = ids
    return f"""
<form class="notify" data-notify action="mailto:podrska@vladsdigital.com" method="post" enctype="text/plain" novalidate>
  <div id="{summary}" class="error-summary" data-summary role="alert" tabindex="-1" hidden>
    <p data-summary-text>Proveri email.</p>
    <a href="#{email}">Upiši ispravnu adresu.</a>
  </div>
  <label for="{email}">Email za obaveštenje</label>
  <div class="notify-row">
    <input id="{email}" name="email" type="email" inputmode="email" autocomplete="email" required placeholder="ime@domen.rs" aria-describedby="{help_id}">
    <button class="btn" type="submit"><span>Otvori mejl podršci</span>{CHEV}</button>
  </div>
  <p id="{help_id}" class="help" data-help>Otvoriće se tvoj mejl ka podrska@vladsdigital.com. Ovaj sajt ne čuva adresu.</p>
  <p id="{err}" class="field-error" data-error hidden>Upiši ispravnu adresu, na primer ime@domen.rs.</p>
  <p id="{status}" class="status" data-status role="status"></p>
  <noscript><p class="help"><a href="mailto:podrska@vladsdigital.com?subject=InfoCash%20Akcelerator%20%E2%80%94%20obave%C5%A1tenje">Javi mi na mejl, bez forme</a></p></noscript>
</form>
"""


def header(current):
    def mark(key):
        return ' aria-current="page"' if key == current else ""

    primary = f"""
<nav class="primary" aria-label="Glavno">
  <a href="/#programi"{mark("home-programi")}>Programi</a>
  <a href="/#podkast"{mark("home-podkast")}>Projekti</a>
  <a href="/#o-meni"{mark("home-o-meni")}>O meni</a>
  <a class="nav-out" href="{CIRCLE}">Već si član? Uđi u zajednicu</a>
</nav>
"""
    groups = []
    for label, links in MENU:
        items = "\n".join(
            f'<a href="{href}"{mark(key)}>{name}</a>' for key, name, href in links
        )
        groups.append(f'<p class="menu-label">{label}</p>\n{items}')
    menu = f'<a href="{CIRCLE}">Već si član? Uđi u zajednicu</a>\n' + "\n".join(groups)
    return f"""
<a class="skip" href="#sadrzaj">Preskoči na sadržaj</a>
<header>
  <div class="bar wrap">
    <a class="logo" href="/" aria-label="VladsDigital, početna"><span>VLADS</span><span class="logo-box">DIGITAL</span></a>
    <div class="bar-end">
      {primary}
      <button class="menu-btn" type="button" data-menu aria-expanded="false" aria-controls="mapa">Sadržaj</button>
    </div>
  </div>
</header>
<div id="mapa" class="menu" data-panel role="dialog" aria-modal="true" aria-label="Sadržaj" hidden>
  <nav aria-label="Mapa sajta">
    {menu}
  </nav>
</div>
"""


def footer():
    return """
<footer>
  <div class="wrap">
    <section id="mreze" class="band-short">
      <h2>Mreže</h2>
      <ul class="social">
        <li><a href="https://www.instagram.com/vladsdigital/">Instagram</a></li>
        <li><a href="https://www.tiktok.com/@vladsdigital">TikTok</a></li>
        <li><a href="https://www.youtube.com/@vladsdigital">YouTube</a></li>
        <li><a href="https://www.linkedin.com/in/vladsdigital/">LinkedIn</a></li>
        <li><a href="https://www.facebook.com/@vladsdigital/">Facebook</a></li>
        <li><a href="mailto:podrska@vladsdigital.com">podrska@vladsdigital.com</a></li>
      </ul>
    </section>
    <p class="fine">Ovo je predlog redizajna. Kupovina i prijave idu na postojeće stranice vladsdigital.com. Fotografije su javni materijal sa vladsdigital.com i biznisprice.com.</p>
    <p class="fine fine-links">
      <a href="https://vladsdigital.com/politika-privatnosti/">Politika privatnosti</a>
      <a href="https://vladsdigital.com/uslovi-koriscenja/">Uslovi korišćenja</a>
    </p>
  </div>
</footer>
"""


def document(title, description, current, main, preload_hero=False):
    hero = ""
    if preload_hero:
        hero = '<link rel="preload" href="/assets/img/podkast.webp" as="image" type="image/webp" fetchpriority="high">'
    return f"""<!DOCTYPE html>
<html lang="sr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#141210">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="/assets/fonts/bc-normal-700-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/bc-normal-700-latin-ext.woff2" as="font" type="font/woff2" crossorigin>
  {hero}
  <link rel="stylesheet" href="/css/site.css">
</head>
<body>
  <!-- service · editorial rundown · dark amber · Barlow Condensed + Public Sans -->
  {header(current)}
  <main id="sadrzaj">
    {main}
  </main>
  {footer()}
  <script src="/js/site.js"></script>
</body>
</html>
"""


def write(rel, html):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(relativize(html, rel).strip() + "\n", encoding="utf-8")
    print(rel)


HOME = document(
    "Vladimir Stanković — programi, podkast i konferencija",
    "Praktične AI edukacije na srpskom za preduzetnike. Kupovina ide na vladsdigital.com.",
    "home",
    f"""
<section class="hero">
  <div class="wrap">
    <div class="hero-grid">
      <div class="hero-copy">
        <h1><span class="given">Vladimir</span>Stanković</h1>
        <p class="lede">Praktične AI edukacije na srpskom za preduzetnike. Nauči da koristiš Claude u svakodnevnom poslu ili napravi automatizaciju uz podršku zajednice.</p>
        <div class="actions">
          {btn("/#izbor", "Pronađi program za sebe")}
        </div>
      </div>
      <div class="frame">
        <img src="/assets/img/podkast.webp" width="1400" height="980" alt="Vladimir Stanković sa slušalicama, za mikrofonom, u studiju podkasta." fetchpriority="high" class="pos-mic">
      </div>
    </div>
  </div>
</section>

<section class="band band-short" id="izbor">
  <div class="wrap">
    <h2>Gde da kreneš</h2>
    <div class="paths">
      <a class="path" href="/#claude-turbo-starter">
        <p class="path-q">Tek počinjem</p>
        <p>Claude Turbo Starter. Kurs na srpskom, od osnova. 97 €, jednom.</p>
      </a>
      <a class="path" href="/#claude-eksperti">
        <p class="path-q">Hoću gotove asistente</p>
        <p>70 Claude Eksperata. 30 eksperata 135 €. Kompletan tim od 70 je 285 €.</p>
      </a>
      <a class="path" href="/#ai-profit-lab">
        <p class="path-q">Hoću zajednicu i podršku</p>
        <p>AI Profit Lab. {ONE_EURO}</p>
      </a>
    </div>
  </div>
</section>

<section class="band" id="programi">
  <div class="wrap">
    <h2>Programi</h2>
    <div class="rows">
      <article class="row" id="claude-turbo-starter">
        <h3>Claude Turbo Starter</h3>
        <div>
          <p>Video kurs na srpskom: pisanje, istraživanje, učenje, analiza, organizacija i jednostavne aplikacije. Doživotno.</p>
          <p class="price">97 €, jednom.</p>
        </div>
        {row_actions("/programi/claude-turbo-starter/", btn("https://vladsdigital.com/sp/claude-turbo-starter/", "Kupi kurs"))}
      </article>
      <article class="row" id="claude-eksperti">
        <h3>70 Claude Eksperata</h3>
        <div>
          <p>Gotovi asistenti za marketing, prodaju, sadržaj, analizu i svakodnevne zadatke. Jedno plaćanje.</p>
          <p class="price">30 eksperata 135 €. Kompletan tim od 70 je 285 €.</p>
        </div>
        {row_actions("/programi/70-claude-eksperata/", btn("https://vladsdigital.com/sp/70-claude-eksperata/", "Otvori ponudu"))}
      </article>
      <article class="row" id="ai-profit-lab">
        <h3>AI Profit Lab</h3>
        <div>
          <p>Zajednica u kojoj AI prestaje da bude odgovor iz chata i postaje proces, agent i automatizacija.</p>
          <p class="price">{ONE_EURO}</p>
        </div>
        {row_actions("/programi/ai-profit-lab/", btn("https://vladsdigital.com/product/ai-profit-lab-claude-turbo-starter-1e-prvi-mesec/", "Učlani se"))}
      </article>
      <article class="row" id="instagram-dominacija">
        <h3>Instagram Dominacija 2.0</h3>
        <div>
          <p>Priručnik ažuriran za 2026: 113 strana, 20 poglavlja, 9 dodataka i 25 promptova. PDF stiže na mejl.</p>
          <p class="price">97 €</p>
        </div>
        {row_actions("/programi/instagram-dominacija/", btn("https://vladsdigital.com/checkouts/igd-2-0-checkout/", "Naruči priručnik"))}
      </article>
      <article class="row" id="infocash">
        <h3>InfoCash Akcelerator</h3>
        <div>
          <p>Nova grupa kreće za nekoliko meseci. Javni program i cena nisu objavljeni.</p>
          <p class="price">Upis zatvoren</p>
        </div>
        <div class="row-action">{details("/programi/infocash-akcelerator/")}<a class="text-link" href="{MAIL}">Piši nam za sledeći upis</a></div>
      </article>
    </div>
  </div>
</section>

<section class="band" id="podkast">
  <div class="wrap">
    <h2>Biznis priče</h2>
    <div class="split podkast-split">
      <blockquote class="pull">
        <p>Podkast Biznis priče nastao je iz razgovora uz kafu i pivo koje praktikujem sa svojim mentorima i ljudima od kojih učim. To su oni razgovori o kojima razmišljate narednih nedelju dana.</p>
      </blockquote>
      <div>
        <p class="source">Vladimir Stanković, stranica O nama na biznisprice.com</p>
        <p>Nova epizoda izlazi svake nedelje.</p>
        <div class="actions">
          {btn("https://biznisprice.com/", "Otvori podkast")}
          <a class="text-link" href="https://www.youtube.com/channel/UCEASCzL4XbzCFu8JhryzkNg">YouTube</a>
          <a class="text-link" href="https://open.spotify.com/show/7axhwOyQ2EtRyIFbvIASvb">Spotify</a>
          <a class="text-link" href="https://podcasts.apple.com/us/podcast/biznis-pri%C4%8De/id1536311655">Apple</a>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="band" id="konferencija">
  <div class="wrap split">
    <div>
      <h2>Konferencija</h2>
      <p class="date">2.–3. april</p>
      <p class="fact">2026. Hotel Zepter, Vrnjačka Banja. Izdanje je održano.</p>
      <blockquote>
        <p>Pitao sam se zašto u Srbiji ne postoji biznis konferencija sa zanimljivim gostima, organizovanim umrežavanjem i dobrim provodom.</p>
      </blockquote>
      <p class="source">Vladimir Stanković, stranica O Vladimiru</p>
      <div class="actions">
        {btn("https://konferencija.biznisprice.com/", "Otvori sajt konferencije")}
        <a class="text-link" href="https://vladsdigital.com/checkouts/checkout-snimci/">Snimci predavanja</a>
      </div>
    </div>
    <div class="frame shot">
      <img src="/assets/img/konferencija.webp" width="1600" height="1065" alt="Vladimir Stanković na bini, za govornicom, na konferenciji Biznis priče." loading="lazy" class="pos-stage">
    </div>
  </div>
</section>

<section class="band" id="video">
  <div class="wrap">
    <h2>AI Video Editor</h2>
    <p class="statement">Ceo YouTube video montira AI agent: rezovi, animacije, naslovi, prelazi i efekti.</p>
    <p class="measure">Radi u Claude Code-u. Palmier Pro služi da se vidi tajmlajn i da se snimak pregleda. Na kraju je Export. Ovo je projekat, nije proizvod na prodaji.</p>
    <div class="actions">
      {btn("https://youtu.be/HckKbjiQT4k", "Pogledaj montažu")}
      <a class="text-link" href="https://www.linkedin.com/posts/vladsdigital_do%C5%A1li-smo-do-toga-da-ceo-youtube-video-montira-activity-7515382663013244929-0YaG">Objava na LinkedInu</a>
    </div>
  </div>
</section>

<section class="band" id="o-meni">
  <div class="wrap">
    <h2>O meni</h2>
    <p class="measure">Preduzetnik i edukator iz Beograda. Kroz podkast, edukacije i mreže radi na novoj generaciji preduzetnika.</p>
    <ol class="years">
      <li>
        <p class="year">2015</p>
        <div>
          <h3>PetGuards</h3>
          <p>Prvi startap, sa 24 godine, sa kolegom sa fakulteta. Platforma za čuvanje kućnih ljubimaca. Izašao posle pet godina.</p>
        </div>
      </li>
      <li>
        <p class="year">2018</p>
        <div>
          <h3>Instarocket</h3>
          <p>Instagram automatizacija za male biznise. Iz toga nastaje agencija VLADSDIGITAL, za digitalne proizvode.</p>
        </div>
      </li>
      <li>
        <p class="year">2021</p>
        <div>
          <h3>Biznis priče</h3>
          <p>Podkast da znanje mentora stigne do nove generacije. Na svojoj strani kaže da je najgledaniji biznis podkast u regionu.</p>
        </div>
      </li>
      <li>
        <p class="year">2023</p>
        <div>
          <h3>Konferencija</h3>
          <p>Prve godine 600 preduzetnika u Novom Sadu, godinu dana kasnije 1500.</p>
        </div>
      </li>
    </ol>
    <div class="actions">
      {btn("/o-meni/", "Otvori stranu o meni")}
    </div>
  </div>
</section>
""",
    preload_hero=True,
)


def stub(title, description, current, h1, lede, facts, actions, extra=""):
    items = "\n".join(f"<li>{item}</li>" for item in facts)
    return document(
        f"{title} — Vladimir Stanković",
        description,
        current,
        f"""
<div class="page">
  <div class="wrap copy-page">
    <p><a class="text-link" href="/">Vrati se na početnu</a></p>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
    <ul class="facts">{items}</ul>
    {extra}
    <div class="actions">{actions}</div>
  </div>
</div>
""",
    )


PAGES = {
    "index.html": HOME,
    "programi/ai-profit-lab/index.html": stub(
        "AI Profit Lab",
        "Zajednica AI Profit Lab. " + ONE_EURO,
        "aipl",
        "AI Profit Lab",
        "Zajednica u kojoj prestaješ da koristiš AI za odgovore i počinješ da gradiš procese, agente i automatizacije.",
        [
            "Tako piše na stranici edukacija: procesi, agenti i automatizacije koji rade umesto tebe.",
            ONE_EURO,
            "Potpuno je opciona i nije potrebna za kurs. Tako piše u pitanjima na stranici Claude Turbo Startera.",
            "Zajednica je na Circle-u. Pristup postojećih članova ide tamo, kupovina ide na stranicu proizvoda.",
        ],
        btn("https://vladsdigital.com/product/ai-profit-lab-claude-turbo-starter-1e-prvi-mesec/", "Učlani se")
        + f'\n<a class="text-link" href="{CIRCLE}">Uđi u zajednicu</a>',
    ),
    "programi/claude-turbo-starter/index.html": stub(
        "Claude Turbo Starter",
        "Video kurs Claude Turbo Starter na srpskom. Kataloška cena 97 €, jednom.",
        "cts",
        "Claude Turbo Starter",
        "Praktičan video kurs na srpskom, za početnike. Jedno plaćanje, doživotni pristup.",
        [
            "Teme sa stranice kursa: pisanje, istraživanje, učenje, analiza, organizacija i jednostavne aplikacije.",
            "Lekcije su na srpskom. Pristup je odmah posle kupovine, preko AI Profit zajednice na Circle-u.",
            "Redovna cena je 97 €, jednom. Na stranici kursa piše da se posle 30.11. cena vraća na 97 €.",
            "Članarina AI Profit Laba nije uslov za kurs.",
        ],
        btn("https://vladsdigital.com/sp/claude-turbo-starter/", "Kupi kurs"),
        extra="""
<figure class="proof">
  <blockquote>
    <p>Napravi mi plan objava za Instagram za sledeće dve nedelje. Tema je uvod u pilates za početnike.</p>
  </blockquote>
  <p>Na istoj strani sledi početak odgovora: plan za 14 dana i osam objava. Prva je „3 greške koje prave početnici”, karusel.</p>
  <figcaption>Primer zadatka sa <a href="https://vladsdigital.com/sp/claude-turbo-starter/">stranice kursa</a>.</figcaption>
</figure>
""",
    ),
    "programi/70-claude-eksperata/index.html": stub(
        "70 Claude Eksperata",
        "70 gotovih AI eksperata za Claude. Paket od 30 je 135 €, kompletan tim 285 €.",
        "eks",
        "70 Claude Eksperata",
        "Gotovi asistenti koje ubacuješ u Claude. Jedna kupovina, pristup zauvek.",
        [
            "Sa stranice ponude: pomažu da brže pišeš, planiraš, prodaješ, analiziraš i automatizuješ svakodnevne zadatke.",
            "Dva objavljena paketa: 30 eksperata za 135 € i kompletan tim od 70 za 285 €.",
            "Pokrivaju marketing, prodaju, sadržaj, analizu i operacije. Mesečne pretplate nema.",
        ],
        btn("https://vladsdigital.com/sp/70-claude-eksperata/", "Otvori ponudu"),
    ),
    "programi/infocash-akcelerator/index.html": stub(
        "InfoCash Akcelerator",
        "InfoCash Akcelerator: upis je zatvoren, nova grupa kreće za nekoliko meseci.",
        "ica",
        "InfoCash Akcelerator",
        "Upis je zatvoren. Nova grupa kreće za nekoliko meseci.",
        [
            "Javna stranica sa programom, cenom i rezultatima nije objavljena, pa je ovde nema.",
            "Sledeći upis ide preko mejla podrska@vladsdigital.com.",
        ],
        f'<a class="text-link" href="{MAIL}">Piši nam za sledeći upis</a>',
    ),
    "programi/instagram-dominacija/index.html": stub(
        "Instagram Dominacija 2.0",
        "Priručnik Instagram Dominacija 2.0, 113 strana, 97 €. PDF stiže na mejl.",
        "igd",
        "Instagram Dominacija 2.0",
        "Priručnik za rast na Instagramu, ažuriran za 2026. PDF stiže na mejl posle uplate.",
        [
            "113 strana, 20 poglavlja, 9 dodataka i 25 gotovih promptova.",
            "Svako poglavlje ima postupak, primer, prompt, greške i mali zadatak.",
            "Cena na stranici proizvoda i na stranici ponude je 97 €.",
            "Plan u priručniku pokriva prva tri meseca. Nije potrebno predznanje, piše u pitanjima na stranici.",
        ],
        btn("https://vladsdigital.com/checkouts/igd-2-0-checkout/", "Naruči priručnik")
        + '\n<a class="text-link" href="https://vladsdigital.com/sp/instagram-dominacija-2-0/">Otvori stranicu ponude</a>',
    ),
    "projekti/biznis-price-podkast/index.html": stub(
        "Biznis priče, podkast",
        "Podkast Biznis priče. Nova epizoda svake nedelje, na sajtu, YouTube-u, Spotify-u i Apple-u.",
        "pod",
        "Biznis priče",
        "Podkast koji Vladimir vodi od 2021. Nova epizoda izlazi svake nedelje.",
        [
            "Nastao je iz razgovora uz kafu i pivo sa mentorima, onih o kojima razmišljaš narednih nedelju dana. Tako piše na stranici O nama.",
            "Na istoj strani kaže da su Biznis priče najgledaniji biznis podkast u regionu. Broj pregleda se na javnim stranicama razlikuje, pa ovde nema cifre.",
            "Gosti su preduzetnici, lideri i stručnjaci iz regiona.",
            "Sluša se na sajtu podkasta, YouTube kanalu, Spotify-u i Apple Podcasts-u.",
        ],
        btn("https://biznisprice.com/", "Otvori podkast")
        + '\n<a class="text-link" href="https://www.youtube.com/channel/UCEASCzL4XbzCFu8JhryzkNg">YouTube</a>'
        + '\n<a class="text-link" href="https://open.spotify.com/show/7axhwOyQ2EtRyIFbvIASvb">Spotify</a>'
        + '\n<a class="text-link" href="https://www.instagram.com/biznisprice/">Instagram podkasta</a>',
    ),
    "projekti/biznis-price-konferencija/index.html": stub(
        "Biznis priče, konferencija",
        "Konferencija Biznis priče, 2. i 3. april 2026, Hotel Zepter, Vrnjačka Banja. Izdanje je održano.",
        "kon",
        "Konferencija",
        "2. i 3. april 2026, Hotel Zepter, Vrnjačka Banja. To izdanje je održano.",
        [
            "Povod, njegovim rečima: u Srbiji nije bilo biznis konferencije sa zanimljivim gostima, organizovanim umrežavanjem i dobrim provodom.",
            "Prve godine 600 preduzetnika u Novom Sadu, godinu dana kasnije 1500. To su brojevi sa stranice O Vladimiru.",
            "Zvanični sajt sada vodi ka narednom izdanju. Snimci predavanja imaju zasebnu stranicu za kupovinu.",
        ],
        btn("https://konferencija.biznisprice.com/", "Otvori sajt konferencije")
        + '\n<a class="text-link" href="https://vladsdigital.com/checkouts/checkout-snimci/">Snimci predavanja</a>',
    ),
    "projekti/ai-video-editor/index.html": stub(
        "AI Video Editor",
        "AI Video Editor: projekat u kome AI agent montira ceo YouTube video. Nije na prodaji.",
        "vid",
        "AI Video Editor",
        "Projekat, ne proizvod. Nema cene ni prijave.",
        [
            "U javnoj objavi: ceo YouTube video montira AI agent. Radi rezove, animacije, naslove, prelaze i efekte.",
            "Napravljeno je u Claude Code-u. Palmier Pro služi da se vidi tajmlajn i da se snimak pregleda.",
            "Na kraju procesa ide Export. Proces je snimljen i objavljen.",
        ],
        btn("https://youtu.be/HckKbjiQT4k", "Pogledaj montažu")
        + '\n<a class="text-link" href="https://www.linkedin.com/posts/vladsdigital_do%C5%A1li-smo-do-toga-da-ceo-youtube-video-montira-activity-7515382663013244929-0YaG">Objava na LinkedInu</a>',
    ),
    "o-meni/index.html": stub(
        "O meni",
        "Vladimir Stanković, preduzetnik i edukator, domaćin podkasta Biznis priče i osnivač konferencije.",
        "ome",
        "Vladimir Stanković",
        "Preduzetnik i edukator. Domaćin podkasta Biznis priče i osnivač konferencije.",
        [
            "Kroz fotografiju ulazi u Instagram marketing i pokreće Instarocket, servis za marketing automatizaciju. Iz toga nastaje agencija VLADSDIGITAL.",
            "2015. PetGuards, prvi startap sa 24 godine, platforma za čuvanje kućnih ljubimaca. Izašao posle pet godina.",
            "2018. Instarocket pomaže stotinama malih biznisa da dođu do kupaca na Instagramu.",
            "2021. Pokreće podkast da znanje mentora podeli sa novom generacijom.",
            "2023. Pravi konferenciju. Prve godine 600 ljudi u Novom Sadu, godinu dana kasnije 1500.",
            "Radi iz Beograda. Javni mejl je podrska@vladsdigital.com.",
        ],
        btn("https://vladsdigital.com/o-vladimiru/", "Otvori postojeću stranu")
        + '\n<a class="text-link" href="https://www.instagram.com/vladsdigital/">Instagram</a>',
    ),
}


if __name__ == "__main__":
    for rel, html in PAGES.items():
        write(rel, html)
