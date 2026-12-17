# VladsDigital — predlog redizajna

Lična mapa, ne prodavnica. Početna je spisak: ime, pet programa, podkast, konferencija, AI Video Editor, put i mreže. Kupovina ostaje na postojećim stranicama.

## Smer

UI UX Pro Max je za lični brend / edukaciju predložio editorialni poster i jedan akcent. Ugrađena varijanta je Exaggerated Minimalism na tamnoj podlozi: krupno ime, spisak sa linijama, jedna narandžasta akcija. Staklo, svetla luksuzna podloga, Inter i Playfair iz istog izlaza nisu ušli, jer se kose sa brendom i sa pravilima izrade.

## Boja

- Podloga `#141210`, podignuta `#1C1916`, tekst `#F6F1E8`, sporedni `#D2C4B2`.
- Akcija `#FF7A1A`, tekst na njoj `#1A0C06`. To je živa boja brenda, u istoj porodici kao zlatna iz kataloga, dovoljno svetla da tekst na dugmetu prođe kontrast.
- Akcent je samo na dugmetu, trenutnoj stavci i selekciji.

## Pismo

- Naslov: Barlow Condensed 600/700. Kondenzovani poster iz iste pretrage, blizu postojećeg natpisa STANKOVIĆ, sa latin-ext za čćžšđ.
- Tekst: Public Sans, uključujući kurziv za citat. Magazine Style telo iz iste pretrage.
- Oba su lokalni woff2. Telo 16px, mera do oko 62 karaktera. Najveći naslov staje na 6rem.

## Pokret

Jedan trenutak na prvom ekranu: fotografija se otvori kao zavesa, `clip-path` od uske trake do celog kadra, 680ms, ease-out. Tekst i dugme su odmah tu, bez čekanja. Dugme se na pritisak skupi na 0.97. Na finom pokazivaču dugme se digne 2px, fotografija u okviru 1.03. Meni pada 8px iz dugmeta, izlaz je kraći. `prefers-reduced-motion` gasi pomeranje i zavese.

## Stranice

Početna vodi na izbor od tri programa, pa na spisak. Podstrane programa, projekata i „O meni” dele isti raspored: natrag, naslov, činjenice, jedno dugme koje kaže šta radi.
