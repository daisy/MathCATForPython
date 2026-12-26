# MathCAT

*Denne siden er maskinoversatt (med KI) og er ennå ikke kontrollert av en oversetter. Originalen er den [engelske versjonen](https://github.com/daisy/MathCATForPython/blob/main/readme.md).*

* Forfatter: Neil Soiffer
* NVDA-kompatibilitet: 2025.1 eller nyere. Ett og samme tillegg fungerer med både 32-biters og 64-biters NVDA.
* Last ned [stabil versjon (0.7.7)][1]
* Last ned [utgivelseskandidat (0.7.9-rc.1)][2]

MathCAT erstatter MathPlayer fordi MathPlayer ikke lenger støttes. MathCAT lager tale og punktskrift fra MathML. Talen som MathCAT lager for matematikk, får prosodi slik at den høres mer naturlig ut. Talen kan navigeres i tre moduser med de samme kommandoene som i MathPlayer. I tillegg vises navigasjonsnoden på leselisten.

Språkene som støttes er: kinesisk (forenklet), kinesisk (tradisjonell), engelsk, finsk,
fransk, tysk, gresk, ungarsk, indonesisk, japansk, norsk, persisk, polsk,
portugisisk (brasiliansk), russisk, spansk, svensk og vietnamesisk.

Punktskriftkodene som støttes er: Nemeth, UEB Technical, CMU (spansk/portugisisk)
samt franske, russiske, svenske og vietnamesiske punktskriftstandarder.
De tyske/østerrikske punktskriftstandardene for ASCIIMath- og LaTeX-matematikk støttes også.

Oversettelser til andre språk og punktskriftkoder er under arbeid.

MathCAT har en rekke innstillinger som styrer tale, navigasjon og punktskrift.
Mange av dem kan stilles inn i dialogboksen for MathCAT-innstillinger (i NVDA-menyen Innstillinger).
Mer informasjon om disse innstillingene finner du i [MathCAT-dokumentasjonen](https://nsoiffer.github.io/MathCAT/users.html) (på engelsk).
Dokumentasjonen har en lenke til [en tabell med alle navigasjonskommandoene i MathCAT](https://nsoiffer.github.io/MathCAT/nav-commands.html).

Merk: MathCAT er et generelt bibliotek for å lage tale og punktskrift fra MathML. Det brukes av andre hjelpemiddelprosjekter i tillegg til NVDA. Informasjon om MathCAT-prosjektet generelt finner du på [MathCATs dokumentasjonsside](https://nsoiffer.github.io/MathCAT).

Hvem bør bruke MathCAT:

* De som bruker et av språkene eller punktskriftkodene som støttes.
* De som trenger Nemeth-punktskrift av høy kvalitet (MathPlayers Nemeth bygger på liblouis' Nemeth-generering, som har en rekke alvorlige feil som er teknisk vanskelige å rette).
* De som bruker Eloquence som stemme.
* De som leser PDF- eller HTML-dokumenter laget fra LaTeX med tagging slått på. Slike dokumenter bruker en ny MathML-funksjon for å uttrykke forfatterens hensikt, noe som kan gi bedre tale.

Hvem bør IKKE bruke MathCAT:

* De som foretrekker Access8Math (for talen eller andre funksjoner).

## Endringslogg for MathCAT

### Versjon 0.7.9 (utgivelseskandidat 1)

Dette er endringene siden versjon 0.7.7.

#### Viktigste nyheter for brukere

* **Tale**
  * Nye språk: **japansk**, **forenklet kinesisk** og **persisk**
  * Store oppdateringer av **spansk**, **norsk**, **russisk**, **polsk**, **ungarsk** og **svensk**
  * Enheter og valutaer gjenkjennes og leses opp mye bedre
  * Oppstilt divisjon og oppstilt addisjon/subtraksjon leses opp på alle språk
* **Punktskrift**
  * Mange rettelser i **Nemeth**, kontrollert mot eksemplene i Nemeth-koden fra 2022
  * **UEB** oppdatert til siste Guidance for Technical Material (GTM)
  * Mye bedre dekning av **CMU**
  * Skriveskriftbokstaver rettet i alle punktskriftkoder
* **Navigasjon**
  * Likningssett navigeres én likning om gangen
  * Ting som ikke sier noe, hoppes over
  * Oppstilt divisjon og oppstilte regnestykker kan navigeres etter siffer, rad og kolonne
* **NVDA-tillegget**
  * **Språk: Automatisk** finner nå språket for hvert uttrykk
  * Matematikken i punktskrift oppdateres på stedet
  * Utgitt i NVDAs **beta**-kanal
* **Pålitelighet**
  * Svært stor eller dypt nøstet matematikk kan ikke lenger få MathCAT til å henge eller krasje

Alle detaljer om denne og tidligere versjoner finner du i den [engelske endringsloggen](https://github.com/daisy/MathCATForPython/blob/main/readme.md#mathcat-update-log).

[1]: https://github.com/daisy/MathCATForPython/releases/download/V0.7.7/MathCAT-0.7.7.nvda-addon
[2]: https://github.com/daisy/MathCATForPython/releases/download/rc-0.7.9/MathCAT-0.7.9.nvda-addon
