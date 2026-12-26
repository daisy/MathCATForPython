# MathCAT

*Diese Seite wurde maschinell (mit KI) übersetzt und noch nicht von einem Übersetzer geprüft. Das Original ist die [englische Version](https://github.com/daisy/MathCATForPython/blob/main/readme.md).*

* Autor: Neil Soiffer
* NVDA-Kompatibilität: 2025.1 oder neuer. Ein einziges Add-on funktioniert sowohl mit 32-Bit- als auch mit 64-Bit-NVDA.
* [Stabile Version (0.7.7)][1] herunterladen
* [Release Candidate (0.7.9-rc.1)][2] herunterladen

MathCAT ersetzt MathPlayer, da MathPlayer nicht mehr unterstützt wird. MathCAT erzeugt Sprachausgabe und Braille aus MathML. Die von MathCAT erzeugte Sprachausgabe für Mathematik wird mit Prosodie angereichert, damit sie natürlicher klingt. Die Ausgabe kann in drei Modi mit denselben Befehlen wie in MathPlayer navigiert werden. Außerdem wird der aktuelle Navigationsknoten auf einer Braillezeile angezeigt.

Die unterstützten Sprachen sind: Chinesisch (vereinfacht), Chinesisch (traditionell), Englisch, Finnisch,
Französisch, Deutsch, Griechisch, Ungarisch, Indonesisch, Japanisch, Norwegisch, Persisch, Polnisch,
Portugiesisch (Brasilien), Russisch, Spanisch, Schwedisch und Vietnamesisch.

Die unterstützten Braille-Codes sind: Nemeth, UEB Technical, CMU (Spanisch/Portugiesisch)
sowie die französischen, russischen, schwedischen und vietnamesischen Braille-Code-Standards.
Außerdem werden die deutschen/österreichischen Braille-Code-Standards für die Mathematik-Auszeichnungssprachen ASCIIMath und LaTeX unterstützt.

Übersetzungen in weitere Sprachen und Braille-Codes sind in Arbeit.

MathCAT hat eine Reihe von Einstellungen für Sprachausgabe, Navigation und Braille.
Viele davon können im MathCAT-Einstellungsdialog (im NVDA-Menü „Optionen“) festgelegt werden.
Weitere Informationen zu diesen Einstellungen finden Sie in der [MathCAT-Dokumentation](https://nsoiffer.github.io/MathCAT/users.html) (auf Englisch).
Die Dokumentation enthält einen Link zu [einer Tabelle mit allen Navigationsbefehlen von MathCAT](https://nsoiffer.github.io/MathCAT/nav-commands.html).

Hinweis: MathCAT ist eine allgemeine Bibliothek, die Sprachausgabe und Braille aus MathML erzeugt. Sie wird außer in NVDA auch in anderen Hilfsmittel-Projekten verwendet. Informationen zum MathCAT-Projekt im Allgemeinen finden Sie auf der [MathCAT-Dokumentationsseite](https://nsoiffer.github.io/MathCAT).

Wer sollte MathCAT verwenden:

* Alle, die eine der unterstützten Sprachen oder einen der unterstützten Braille-Codes verwenden.
* Alle, die Nemeth-Braille in hoher Qualität benötigen (das Nemeth von MathPlayer basiert auf der Nemeth-Erzeugung von liblouis, die eine Reihe erheblicher Fehler hat, die technisch schwer zu beheben sind).
* Alle, die Eloquence als Stimme verwenden.
* Alle, die PDF- oder HTML-Dokumente lesen, die aus LaTeX mit eingeschaltetem Tagging erzeugt wurden. Diese Dokumente nutzen eine neue MathML-Funktion, mit der Autoren ausdrücken können, was gemeint ist. Das kann die Sprachausgabe verbessern.

Wer sollte MathCAT NICHT verwenden:

* Alle, die Access8Math bevorzugen (für die Sprachausgabe oder andere Funktionen).

## MathCAT-Änderungsprotokoll

### Version 0.7.9 (Release Candidate 1)

Dies sind die Änderungen seit Version 0.7.7.

#### Die wichtigsten Neuerungen für Benutzer

* **Sprachausgabe**
  * Neue Sprachen: **Japanisch**, **vereinfachtes Chinesisch** und **Persisch**
  * Große Aktualisierungen für **Spanisch**, **Norwegisch**, **Russisch**, **Polnisch**, **Ungarisch** und **Schwedisch**
  * Einheiten und Währungen werden viel besser erkannt und gesprochen
  * Schriftliche Division und untereinander geschriebene Addition/Subtraktion werden in allen Sprachen gesprochen
* **Braille**
  * Viele Korrekturen für **Nemeth**, geprüft anhand der Beispiele des Nemeth-Codes von 2022
  * **UEB** auf den neuesten Stand der Guidance for Technical Material (GTM) gebracht
  * Viel bessere Abdeckung von **CMU**
  * Schreibschriftbuchstaben in allen Braille-Codes korrigiert
* **Navigation**
  * Gleichungssysteme werden Gleichung für Gleichung navigiert
  * Elemente, die nichts sagen, werden übersprungen
  * Schriftliche Division und untereinander geschriebene Rechnungen können nach Ziffer, Zeile und Spalte navigiert werden
* **NVDA-Add-on**
  * **Sprache: Automatisch** ermittelt jetzt die Sprache für jeden einzelnen Ausdruck
  * Die Mathematik in Braille wird an Ort und Stelle aktualisiert
  * Veröffentlicht im **Beta**-Kanal von NVDA
* **Zuverlässigkeit**
  * Sehr große oder tief verschachtelte Mathematik kann MathCAT nicht mehr zum Hängen oder Abstürzen bringen

Alle Einzelheiten zu dieser und früheren Versionen finden Sie im [englischen Änderungsprotokoll](https://github.com/daisy/MathCATForPython/blob/main/readme.md#mathcat-update-log).

[1]: https://github.com/daisy/MathCATForPython/releases/download/V0.7.7/MathCAT-0.7.7.nvda-addon
[2]: https://github.com/daisy/MathCATForPython/releases/download/rc-0.7.9/MathCAT-0.7.9.nvda-addon
