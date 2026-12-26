# MathCAT

*Ezt az oldalt gépi fordítás (mesterséges intelligencia) készítette, fordító még nem ellenőrizte. Az eredeti az [angol nyelvű változat](https://github.com/daisy/MathCATForPython/blob/main/readme.md).*

* Szerző: Neil Soiffer
* NVDA-kompatibilitás: 2025.1 vagy újabb. Ugyanaz a bővítmény működik a 32 és a 64 bites NVDA-val is.
* [Stabil verzió (0.7.7)][1] letöltése
* [Kiadásjelölt (0.7.9-rc.1)][2] letöltése

A MathCAT a MathPlayert váltja fel, mivel a MathPlayer már nem támogatott. A MathCAT beszédet és Braille-t készít MathML-ből. A MathCAT által készített matematikai beszédet prozódia teszi természetesebb hangzásúvá. A beszédben három módban lehet navigálni, ugyanazokkal a parancsokkal, mint a MathPlayerben. Emellett a navigáció aktuális eleme a Braille-kijelzőn is látható.

A támogatott nyelvek: kínai (egyszerűsített), kínai (hagyományos), angol, finn,
francia, német, görög, magyar, indonéz, japán, norvég, perzsa, lengyel,
portugál (brazil), orosz, spanyol, svéd és vietnámi.

A támogatott Braille-kódok: Nemeth, UEB Technical, CMU (spanyol/portugál),
valamint a francia, orosz, svéd és vietnámi Braille-kódszabványok.
Támogatottak továbbá a német/osztrák Braille-kódszabványok az ASCIIMath és LaTeX matematikai jelölésekhez.

További nyelvek és Braille-kódok fordítása folyamatban van.

A MathCAT számos beállítással rendelkezik a beszéd, a navigáció és a Braille szabályozására.
Ezek közül sok a MathCAT beállítások párbeszédablakban adható meg (az NVDA Beállítások menüjében).
A beállításokról további információ a [MathCAT dokumentációjában](https://nsoiffer.github.io/MathCAT/users.html) található (angolul).
A dokumentáció tartalmaz egy hivatkozást [a MathCAT összes navigációs parancsát felsoroló táblázatra](https://nsoiffer.github.io/MathCAT/nav-commands.html).

Megjegyzés: a MathCAT egy általános könyvtár, amely MathML-ből készít beszédet és Braille-t. Az NVDA mellett más segítő technológiai projektek is használják. A MathCAT projektről általános információ a [MathCAT dokumentációs oldalán](https://nsoiffer.github.io/MathCAT) található.

Kinek érdemes a MathCAT-et használnia:

* Azoknak, akik a támogatott nyelvek vagy Braille-kódok valamelyikét használják.
* Azoknak, akiknek jó minőségű Nemeth Braille-ra van szükségük (a MathPlayer Nemeth-kódja a liblouis Nemeth-előállításán alapul, amelyben több jelentős, technikailag nehezen javítható hiba van).
* Azoknak, akik az Eloquence hangot használják.
* Azoknak, akik olyan PDF- vagy HTML-dokumentumokat olvasnak, amelyek bekapcsolt címkézéssel (tagging) készültek LaTeX-ből. Ezek a dokumentumok a MathML egy új lehetőségét használják a szerző szándékának kifejezésére, ami javíthatja a beszédet.

Kinek NEM érdemes a MathCAT-et használnia:

* Azoknak, akik az Access8Math-ot részesítik előnyben (a beszéd vagy más funkciók miatt).

## A MathCAT változásnaplója

### 0.7.9-es verzió (1. kiadásjelölt)

Ezek a 0.7.7-es verzió óta történt változások.

#### A legfontosabb újdonságok a felhasználóknak

* **Beszéd**
  * Új nyelvek: **japán**, **egyszerűsített kínai** és **perzsa**
  * Nagy frissítések: **spanyol**, **norvég**, **orosz**, **lengyel**, **magyar** és **svéd**
  * A mértékegységeket és pénznemeket sokkal jobban felismeri és olvassa fel
  * Az írásbeli osztást és az írásbeli összeadást/kivonást minden nyelven felolvassa
* **Braille**
  * Sok javítás a **Nemeth** kódban, a 2022-es Nemeth-kód példái alapján ellenőrizve
  * Az **UEB** a Guidance for Technical Material (GTM) legújabb változatához igazítva
  * Sokkal teljesebb **CMU**-támogatás
  * Javítva a kézírásos (script) betűk minden Braille-kódban
* **Navigáció**
  * Az egyenletrendszerekben egyenletenként lehet navigálni
  * A semmit sem mondó elemeket átugorja
  * Az írásbeli osztásban és az írásbeli műveletekben számjegyenként, soronként és oszloponként lehet navigálni
* **NVDA-bővítmény**
  * A **Nyelv: automatikus** beállítás most minden kifejezés nyelvét külön felismeri
  * A matematikai Braille helyben frissül
  * Az NVDA **béta** csatornáján jelent meg
* **Megbízhatóság**
  * A nagyon nagy vagy mélyen egymásba ágyazott matematikai tartalom már nem tudja lefagyasztani vagy összeomlasztani a MathCAT-et

Ennek és a korábbi verzióknak minden részlete az [angol nyelvű változásnaplóban](https://github.com/daisy/MathCATForPython/blob/main/readme.md#mathcat-update-log) található.

[1]: https://github.com/daisy/MathCATForPython/releases/download/V0.7.7/MathCAT-0.7.7.nvda-addon
[2]: https://github.com/daisy/MathCATForPython/releases/download/rc-0.7.9/MathCAT-0.7.9.nvda-addon
