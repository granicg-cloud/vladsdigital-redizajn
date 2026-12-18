# AI alati — dnevnik rada

Kratak trag za opis od 3–5 rečenica na kraju konkursa. Faza 1 je početna strana i kratke podstrane.

## Istraživanje

- Javne stranice vladsdigital.com (početna, edukacije, O Vladimiru, prodajne strane pet programa koji ostaju, proizvodi, konferencija 2026) i biznisprice.com, plus zvanični sajt konferencije.
- Sačuvane su samo provere: cene, linkovi, datumi, citati. Nisu izmišljani brojevi pratilaca, polaznika, pregleda ni utisci.
- InfoCash Akcelerator nema javnu stranu sa programom i cenom. AI Video Editor je projekat iz javne objave, nije proizvod na kasi.

## UI UX Pro Max

- Paket iz priloženog zip-a, `scripts/search.py`, bez dodatnih biblioteka.
- `--design-system` za „personal brand education dark editorial” (varijansa 6, motion 3, density 4) upisao je `design-system/vladsdigital/MASTER.md`: Liquid Glass, svetla podloga, Inter + Playfair, scroll storytelling.
- Taj master nije ugrađen. Domen pretrage (Portfolio/Personal, Exaggerated Minimalism, luxury stone, Bold Typography, Magazine Style, Barlow Condensed) dao je smer, pa je odluka zapisana u `design-system/vladsdigital/pages/home.md`.
- Odbijeno iz tog izlaza: staklo, Inter, Playfair, scroll-reveal, svetla podloga. Zadržano: editorialni poster, jedan akcent, tamni kamen iz iste palete, kondenzovani naslov.

## Impeccable

- Kopija iz priloženog zip-a (`/tmp/skills/impeccable`) i već preuzet GitHub klon. Korišćeni su craft-floor, typeset, layout, mode-persuade, audit i polish.
- Primena: bez stakla, bez gradient teksta, bez kartica sa ikonicama, bez hero-metrika, bez zabranjenih fontova, kontrast teksta, 16px telo, fokus, smanjeno kretanje.
- Provera kit skripti iz taste paketa nije bila na disku (`gate.mjs` i folder iz uputstva ne postoje). Pravila su primenjena ručno, pa proverena u browseru.

## Emil Kowalski, design-eng

- Priloženi skill. Trajanja ispod 300ms, `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)`, pritisak `scale(0.97)`, hover samo na finom pokazivaču, meni iz dugmeta (opacity + 8px, ne scale 0), samo transform i opacity.

## Taste frontend

- Priloženi skill. Jedna tema po ekranu gde sadržaj to puni, ravne ivice, fotografija u svom okviru bez skrim-a, jedno ulazno kretanje heroja, bez scroll-fade, bez emodžija, dugmad glagol + objekat, forma uvek vidljiva.
- Tamna podloga je brend iz brifa, ne tehnološki OLED sjaj. Pravi mejl i pravi linkovi ostaju jer konkurs to traži.

## Faza 2

- Ponovo otvorene javne strane 17. decembra 2026: `/sp/claude-turbo-starter/`, proizvod AI Profit Lab za kupce tog kursa, `/sp/70-claude-eksperata/`, `/sp/instagram-dominacija-2-0/` i početna vladsdigital.com.
- Circle link `https://ai-profit-lab.circle.so/` stoji na početnoj vladsdigital.com. Isti je link u meniju i na strani AI Profit Lab.
- Uslov za 1€ uzet je iz pitanja na strani kursa („Kupci kursa mogu da je isprobaju prvi mesec za 1€… otkazuju kad god žele”) i iz opisa proizvoda („zatim 57€ mesečno”). Ista rečenica je na početnoj i na strani AI Profit Lab.
- Redovna cena Claude Turbo Startera na toj strani, posle 30.11, jeste 97 €. Paketi 70 eksperata i dalje pišu 135 € i 285 €. Priručnik i dalje ima `data-igd="cena"` 97.
- Javnog spiska lekcija nema. Na strani kursa jeste konkretan zadatak (plan objava za pilates) i početak odgovora. To je primer na podstranici, sa izvorom. Za AI Profit Lab nema javnog primera lekcije ili objave, pa primer nije dodat.
- InfoCash forma za mejl je skinuta. Ostao je mailto ka podrska@vladsdigital.com.
- UI UX Pro Max nije ponovo pokretan: paket `search.py` nije u ovom checkoutu. Smer iz `design-system/vladsdigital/pages/home.md` je zadržan.
- Impeccable: `context`, craft-floor i animate. Taste i Emil Kowalski i dalje po pravilima iz faze 1, jer ti skill fajlovi nisu na disku. Primena: dugme odmah ispod opisa, bez praznine, zavesa samo na fotografiji, bez stakla i bez novih fontova.
- `prefers-reduced-motion` gasi zavesu.

## Ostalo

- Repozitorijum je novi Origin draft preko cursor-cloud `create-repo`.
- Fontovi su preuzeti sa Google Fonts (woff2, latin i latin-ext) i serviraju se lokalno.
- Objava je statički sajt preko Grok Build `publish-app`, javno, bez prijave.
