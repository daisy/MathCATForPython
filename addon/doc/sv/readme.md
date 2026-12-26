# MathCAT

*Den här sidan är maskinöversatt (med AI) och har ännu inte granskats av en översättare. Originalet är den [engelska versionen](https://github.com/daisy/MathCATForPython/blob/main/readme.md).*

* Författare: Neil Soiffer
* NVDA-kompatibilitet: 2025.1 eller senare. Ett och samma tillägg fungerar med både 32-bitars och 64-bitars NVDA.
* Ladda ner [stabil version (0.7.7)][1]
* Ladda ner [releasekandidat (0.7.9-rc.1)][2]

MathCAT ersätter MathPlayer eftersom MathPlayer inte längre stöds. MathCAT skapar tal och punktskrift från MathML. Talet som MathCAT skapar för matematik förstärks med prosodi så att det låter mer naturligt. Talet kan navigeras i tre lägen med samma kommandon som i MathPlayer. Dessutom visas navigeringsnoden på en punktskriftsskärm.

Språk som stöds: kinesiska (förenklad), kinesiska (traditionell), engelska, finska,
franska, tyska, grekiska, ungerska, indonesiska, japanska, norska, persiska, polska,
portugisiska (brasiliansk), ryska, spanska, svenska och vietnamesiska.

Punktskriftskoder som stöds: Nemeth, UEB Technical, CMU (spanska/portugisiska)
samt franska, ryska, svenska och vietnamesiska punktskriftsstandarder.
De tyska/österrikiska punktskriftsstandarderna för ASCIIMath- och LaTeX-matematik stöds också.

Översättningar till fler språk och punktskriftskoder pågår.

MathCAT har ett antal inställningar som styr tal, navigering och punktskrift.
Många av dem kan ställas in i MathCAT-inställningsdialogen (i NVDA:s meny Inställningar).
Mer information om inställningarna finns i [MathCAT-dokumentationen](https://nsoiffer.github.io/MathCAT/users.html) (på engelska).
Dokumentationen innehåller en länk till [en tabell med alla navigeringskommandon i MathCAT](https://nsoiffer.github.io/MathCAT/nav-commands.html).

Obs: MathCAT är ett allmänt bibliotek för att skapa tal och punktskrift från MathML. Det används av andra hjälpmedelsprojekt utöver NVDA. Information om MathCAT-projektet i allmänhet finns på [MathCAT:s dokumentationssida](https://nsoiffer.github.io/MathCAT).

Vem bör använda MathCAT:

* Den som använder något av de språk eller punktskriftskoder som stöds.
* Den som behöver Nemeth-punktskrift av hög kvalitet (MathPlayers Nemeth bygger på liblouis Nemeth-generering, som har ett antal allvarliga fel som är tekniskt svåra att rätta).
* Den som använder Eloquence som röst.
* Den som läser PDF- eller HTML-dokument som har skapats från LaTeX med taggning påslagen. Sådana dokument använder en ny MathML-funktion för att uttrycka författarens avsikt, vilket kan förbättra talet.

Vem bör INTE använda MathCAT:

* Den som föredrar Access8Math (för talet eller andra funktioner).

## MathCAT-ändringslogg

### Version 0.7.9 (releasekandidat 1)

Det här är ändringarna sedan version 0.7.7.

#### Viktigaste nyheterna för användare

* **Tal**
  * Nya språk: **japanska**, **förenklad kinesiska** och **persiska**
  * Stora uppdateringar av **spanska**, **norska**, **ryska**, **polska**, **ungerska** och **svenska**
  * Enheter och valutor känns igen och läses upp mycket bättre
  * Liggande stolen (lång division) och uppställd addition/subtraktion läses upp på alla språk
* **Punktskrift**
  * Många rättelser i **Nemeth**, kontrollerade mot exemplen i Nemeth-koden från 2022
  * **UEB** uppdaterad till senaste Guidance for Technical Material (GTM)
  * Mycket bättre täckning av **CMU**
  * Skrivstilsbokstäver rättade i alla punktskriftskoder
* **Navigering**
  * Ekvationssystem navigeras en ekvation i taget
  * Sådant som inte säger något hoppas över
  * Division och uppställda uträkningar kan navigeras per siffra, rad och kolumn
* **NVDA-tillägget**
  * **Språk: Automatiskt** hittar nu språket för varje uttryck
  * Matematiken i punktskrift uppdateras på plats
  * Publicerat i NVDA:s **beta**-kanal
* **Tillförlitlighet**
  * Mycket stor eller djupt nästlad matematik kan inte längre få MathCAT att hänga sig eller krascha

Alla detaljer om den här och tidigare versioner finns i den [engelska ändringsloggen](https://github.com/daisy/MathCATForPython/blob/main/readme.md#mathcat-update-log).

[1]: https://github.com/daisy/MathCATForPython/releases/download/V0.7.7/MathCAT-0.7.7.nvda-addon
[2]: https://github.com/daisy/MathCATForPython/releases/download/rc-0.7.9/MathCAT-0.7.9.nvda-addon
