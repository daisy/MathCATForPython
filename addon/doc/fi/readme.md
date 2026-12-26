# MathCAT

*Tämä sivu on konekäännetty (tekoälyllä), eikä kääntäjä ole vielä tarkistanut sitä. Alkuperäinen on [englanninkielinen versio](https://github.com/daisy/MathCATForPython/blob/main/readme.md).*

* Tekijä: Neil Soiffer
* NVDA-yhteensopivuus: 2025.1 tai uudempi. Sama lisäosa toimii sekä 32- että 64-bittisessä NVDA:ssa.
* Lataa [vakaa versio (0.7.7)][1]
* Lataa [julkaisuehdokas (0.7.9-rc.1)][2]

MathCAT korvaa MathPlayerin, koska MathPlayeria ei enää tueta. MathCAT tuottaa puhetta ja pistekirjoitusta MathML:stä. MathCATin tuottamaan matematiikan puheeseen lisätään prosodiaa, jotta se kuulostaa luonnollisemmalta. Puhetta voi navigoida kolmessa tilassa samoilla komennoilla kuin MathPlayerissa. Lisäksi navigoinnin kohta näytetään pistenäytöllä.

Tuetut kielet ovat: kiina (yksinkertaistettu), kiina (perinteinen), englanti, suomi,
ranska, saksa, kreikka, unkari, indonesia, japani, norja, persia, puola,
portugali (Brasilia), venäjä, espanja, ruotsi ja vietnam.

Tuetut pistekirjoituskoodit ovat: Nemeth, UEB Technical, CMU (espanja/portugali)
sekä ranskalaiset, venäläiset, ruotsalaiset ja vietnamilaiset pistekirjoitusstandardit.
Lisäksi tuetaan saksalaisia/itävaltalaisia pistekirjoitusstandardeja ASCIIMath- ja LaTeX-matematiikkamerkinnöille.

Käännöksiä muille kielille ja pistekirjoituskoodeille on työn alla.

MathCATissa on useita asetuksia, jotka ohjaavat puhetta, navigointia ja pistekirjoitusta.
Monet niistä voi säätää MathCATin asetusvalintaikkunassa (NVDA:n Asetukset-valikossa).
Lisätietoja näistä asetuksista on [MathCATin dokumentaatiossa](https://nsoiffer.github.io/MathCAT/users.html) (englanniksi).
Dokumentaatiossa on linkki [taulukkoon kaikista MathCATin navigointikomennoista](https://nsoiffer.github.io/MathCAT/nav-commands.html).

Huomautus: MathCAT on yleinen kirjasto, joka tuottaa puhetta ja pistekirjoitusta MathML:stä. Sitä käyttävät NVDA:n lisäksi myös muut apuvälineprojektit. Yleistä tietoa MathCAT-projektista on [MathCATin dokumentaatiosivulla](https://nsoiffer.github.io/MathCAT).

Kenen kannattaa käyttää MathCATia:

* Niiden, jotka käyttävät jotakin tuetuista kielistä tai pistekirjoituskoodeista.
* Niiden, jotka tarvitsevat laadukasta Nemeth-pistekirjoitusta (MathPlayerin Nemeth perustuu liblouisin Nemeth-tuotantoon, jossa on useita merkittäviä ja teknisesti vaikeasti korjattavia virheitä).
* Niiden, jotka käyttävät Eloquence-ääntä.
* Niiden, jotka lukevat PDF- tai HTML-asiakirjoja, jotka on tuotettu LaTeXista merkinnät (tagging) käytössä. Nämä asiakirjat käyttävät MathML:n uutta ominaisuutta, jolla kirjoittaja voi ilmaista tarkoituksensa, mikä voi parantaa puhetta.

Kenen EI kannata käyttää MathCATia:

* Niiden, jotka pitävät enemmän Access8Mathista (puheen tai muiden ominaisuuksien vuoksi).

## MathCATin muutosloki

### Versio 0.7.9 (julkaisuehdokas 1)

Nämä ovat muutokset version 0.7.7 jälkeen.

#### Tärkeimmät muutokset käyttäjille

* **Puhe**
  * Uudet kielet: **japani**, **yksinkertaistettu kiina** ja **persia**
  * Suuria päivityksiä **espanjaan**, **norjaan**, **venäjään**, **puolaan**, **unkariin** ja **ruotsiin**
  * Yksiköt ja valuutat tunnistetaan ja luetaan paljon paremmin
  * Jakokulma sekä allekkain kirjoitetut yhteen- ja vähennyslaskut luetaan kaikilla kielillä
* **Pistekirjoitus**
  * Paljon **Nemeth**-korjauksia, tarkistettu vuoden 2022 Nemeth-koodin esimerkeillä
  * **UEB** päivitetty uusimpaan Guidance for Technical Material (GTM) -ohjeeseen
  * Paljon kattavampi **CMU**-tuki
  * Kaunokirjaimet korjattu kaikissa pistekirjoituskoodeissa
* **Navigointi**
  * Yhtälöryhmiä navigoidaan yhtälö kerrallaan
  * Kohdat, joista ei sanota mitään, ohitetaan
  * Jakokulmaa ja allekkain kirjoitettuja laskuja voi navigoida numeroittain, riveittäin ja sarakkeittain
* **NVDA-lisäosa**
  * **Kieli: Automaattinen** tunnistaa nyt kielen jokaiselle lausekkeelle erikseen
  * Matematiikan pistekirjoitus päivitetään paikallaan
  * Julkaistu NVDA:n **beta**-kanavalla
* **Luotettavuus**
  * Hyvin suuri tai syvälle sisäkkäinen matematiikka ei enää voi jumittaa eikä kaataa MathCATia

Kaikki tämän ja aiempien versioiden yksityiskohdat ovat [englanninkielisessä muutoslokissa](https://github.com/daisy/MathCATForPython/blob/main/readme.md#mathcat-update-log).

[1]: https://github.com/daisy/MathCATForPython/releases/download/V0.7.7/MathCAT-0.7.7.nvda-addon
[2]: https://github.com/daisy/MathCATForPython/releases/download/rc-0.7.9/MathCAT-0.7.9.nvda-addon
