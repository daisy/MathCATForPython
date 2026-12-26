# MathCAT

*Ta strona została przetłumaczona maszynowo (przez AI) i nie została jeszcze sprawdzona przez tłumacza. Oryginałem jest [wersja angielska](https://github.com/daisy/MathCATForPython/blob/main/readme.md).*

* Autor: Neil Soiffer
* Zgodność z NVDA: 2025.1 lub nowszy. Jeden dodatek działa zarówno z 32-bitowym, jak i z 64-bitowym NVDA.
* Pobierz [wersję stabilną (0.7.7)][1]
* Pobierz [wersję kandydującą (0.7.9-rc.1)][2]

MathCAT zastępuje MathPlayer, ponieważ MathPlayer nie jest już wspierany. MathCAT generuje mowę i brajl z MathML. Mowa, którą MathCAT tworzy dla treści matematycznych, jest wzbogacona o prozodię, dzięki czemu brzmi bardziej naturalnie. Po mowie można nawigować w trzech trybach, używając tych samych poleceń co w MathPlayer. Ponadto węzeł nawigacji jest wskazywany na monitorze brajlowskim.

Obsługiwane języki: chiński (uproszczony), chiński (tradycyjny), angielski, fiński,
francuski, niemiecki, grecki, węgierski, indonezyjski, japoński, norweski, perski, polski,
portugalski (brazylijski), rosyjski, hiszpański, szwedzki i wietnamski.

Obsługiwane kody brajlowskie: Nemeth, UEB Technical, CMU (hiszpański/portugalski)
oraz francuskie, rosyjskie, szwedzkie i wietnamskie standardy brajlowskie.
Obsługiwane są również niemieckie/austriackie standardy brajlowskie dla zapisu matematycznego ASCIIMath i LaTeX.

Trwają prace nad tłumaczeniami na inne języki i kody brajlowskie.

MathCAT ma wiele ustawień, które sterują mową, nawigacją i brajlem.
Wiele z nich można zmienić w oknie ustawień MathCAT (w menu Ustawienia NVDA).
Więcej informacji o tych ustawieniach znajdziesz w [dokumentacji MathCAT](https://nsoiffer.github.io/MathCAT/users.html) (po angielsku).
Dokumentacja zawiera link do [tabeli wszystkich poleceń nawigacji w MathCAT](https://nsoiffer.github.io/MathCAT/nav-commands.html).

Uwaga: MathCAT jest ogólną biblioteką do generowania mowy i brajla z MathML. Oprócz NVDA korzystają z niej inne projekty technologii wspomagających. Informacje o projekcie MathCAT w ogóle znajdziesz na [stronie dokumentacji MathCAT](https://nsoiffer.github.io/MathCAT).

Kto powinien używać MathCAT:

* Osoby, które używają jednego z obsługiwanych języków lub kodów brajlowskich.
* Osoby, które potrzebują wysokiej jakości brajla Nemeth (Nemeth w MathPlayer opiera się na generowaniu Nemeth przez liblouis, które ma wiele poważnych błędów trudnych do naprawienia od strony technicznej).
* Osoby, które używają głosu Eloquence.
* Osoby, które czytają dokumenty PDF lub HTML utworzone z LaTeX z włączonym tagowaniem. Takie dokumenty korzystają z nowej funkcji MathML do wyrażania zamiaru autora, co może poprawić mowę.

Kto NIE powinien używać MathCAT:

* Osoby, które wolą Access8Math (ze względu na mowę lub inne funkcje).

## Dziennik zmian MathCAT

### Wersja 0.7.9 (wersja kandydująca 1)

Oto zmiany od wersji 0.7.7.

#### Najważniejsze zmiany dla użytkowników

* **Mowa**
  * Nowe języki: **japoński**, **chiński uproszczony** i **perski**
  * Duże aktualizacje języków: **hiszpańskiego**, **norweskiego**, **rosyjskiego**, **polskiego**, **węgierskiego** i **szwedzkiego**
  * Jednostki i waluty są znacznie lepiej rozpoznawane i odczytywane
  * Dzielenie pisemne oraz pisemne dodawanie/odejmowanie są odczytywane we wszystkich językach
* **Brajl**
  * Wiele poprawek w **Nemeth**, sprawdzonych na przykładach z kodu Nemeth z 2022 roku
  * **UEB** zaktualizowany do najnowszych Guidance for Technical Material (GTM)
  * Znacznie lepsza obsługa **CMU**
  * Poprawione litery pisane (script) we wszystkich kodach brajlowskich
* **Nawigacja**
  * Po układach równań nawiguje się po jednym równaniu
  * Elementy, które nic nie mówią, są pomijane
  * Po dzieleniu pisemnym i działaniach pisemnych można nawigować cyframi, wierszami i kolumnami
* **Dodatek NVDA**
  * **Język: Automatyczny** rozpoznaje teraz język każdego wyrażenia
  * Brajl matematyczny jest aktualizowany w miejscu
  * Wydany w kanale **beta** NVDA
* **Niezawodność**
  * Bardzo duże lub głęboko zagnieżdżone wyrażenia nie mogą już zawiesić MathCAT ani spowodować jego awarii

Wszystkie szczegóły tej i wcześniejszych wersji znajdziesz w [angielskim dzienniku zmian](https://github.com/daisy/MathCATForPython/blob/main/readme.md#mathcat-update-log).

[1]: https://github.com/daisy/MathCATForPython/releases/download/V0.7.7/MathCAT-0.7.7.nvda-addon
[2]: https://github.com/daisy/MathCATForPython/releases/download/rc-0.7.9/MathCAT-0.7.9.nvda-addon
