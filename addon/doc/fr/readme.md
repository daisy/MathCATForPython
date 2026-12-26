# MathCAT

*Cette page a été traduite automatiquement (avec une IA) et n'a pas encore été relue par un traducteur. L'original est la [version anglaise](https://github.com/daisy/MathCATForPython/blob/main/readme.md).*

* Auteur : Neil Soiffer
* Compatibilité NVDA : 2025.1 ou ultérieure. Une seule extension fonctionne avec NVDA 32 bits et 64 bits.
* Télécharger la [version stable (0.7.7)][1]
* Télécharger la [version candidate (0.7.9-rc.1)][2]

MathCAT remplace MathPlayer, qui n'est plus maintenu. MathCAT génère de la parole et du braille à partir de MathML. La parole produite par MathCAT pour les mathématiques est enrichie par la prosodie afin de paraître plus naturelle. La parole peut être parcourue selon trois modes avec les mêmes commandes que MathPlayer. De plus, le nœud de navigation est indiqué sur l'afficheur braille.

Les langues prises en charge sont : chinois (simplifié), chinois (traditionnel), anglais, finnois,
français, allemand, grec, hongrois, indonésien, japonais, norvégien, persan, polonais,
portugais (brésilien), russe, espagnol, suédois et vietnamien.

Les codes braille pris en charge sont : Nemeth, UEB technique, CMU (espagnol/portugais),
ainsi que les normes braille française, russe, suédoise et vietnamienne.
Les normes braille allemande/autrichienne pour les notations mathématiques ASCIIMath et LaTeX sont également prises en charge.

D'autres traductions dans d'autres langues et codes braille sont en cours.

MathCAT dispose de nombreuses options qui contrôlent la parole, la navigation et le braille.
Beaucoup d'entre elles se règlent dans la boîte de dialogue des paramètres de MathCAT (dans le menu Préférences de NVDA).
Pour plus d'informations sur ces paramètres, consultez la [documentation de MathCAT](https://nsoiffer.github.io/MathCAT/users.html) (en anglais).
La documentation contient un lien vers [un tableau de toutes les commandes de navigation de MathCAT](https://nsoiffer.github.io/MathCAT/nav-commands.html).

Remarque : MathCAT est une bibliothèque générale qui produit de la parole et du braille à partir de MathML. Elle est utilisée par d'autres projets de technologies d'assistance en plus de NVDA. Pour des informations sur le projet MathCAT en général, consultez la [page de documentation de MathCAT](https://nsoiffer.github.io/MathCAT).

Qui devrait utiliser MathCAT :

* Les personnes qui utilisent l'une des langues ou l'un des codes braille pris en charge.
* Les personnes qui ont besoin d'un braille Nemeth de haute qualité (le Nemeth de MathPlayer repose sur la génération Nemeth de liblouis, qui comporte plusieurs bogues importants difficiles à corriger techniquement).
* Les personnes qui utilisent la voix Eloquence.
* Les personnes qui lisent des documents PDF ou HTML produits à partir de LaTeX avec le balisage activé. Ces documents utilisent une nouvelle fonctionnalité de MathML qui permet d'exprimer l'intention de l'auteur, ce qui peut améliorer la parole.

Qui ne devrait PAS utiliser MathCAT :

* Les personnes qui préfèrent Access8Math (pour la parole ou pour d'autres fonctionnalités).

## Historique des versions de MathCAT

### Version 0.7.9 (version candidate 1)

Voici les changements depuis la version 0.7.7.

#### Principales nouveautés pour les utilisateurs

* **Parole**
  * Nouvelles langues : **japonais**, **chinois simplifié** et **persan**
  * Mises à jour importantes pour l'**espagnol**, le **norvégien**, le **russe**, le **polonais**, le **hongrois** et le **suédois**
  * Les unités et les devises sont bien mieux reconnues et énoncées
  * La division posée et les additions/soustractions posées sont énoncées dans toutes les langues
* **Braille**
  * Nombreuses corrections du **Nemeth**, vérifiées avec les exemples du code Nemeth de 2022
  * **UEB** mis à jour selon la dernière version des Guidance for Technical Material (GTM)
  * Bien meilleure prise en charge du **CMU**
  * Lettres de ronde (script) corrigées dans tous les codes braille
* **Navigation**
  * Les systèmes d'équations se parcourent une équation à la fois
  * Les éléments qui ne disent rien sont ignorés
  * La division posée et les opérations posées se parcourent par chiffre, par ligne et par colonne
* **Extension NVDA**
  * **Langue : Auto** détecte maintenant la langue de chaque expression
  * Le braille mathématique est mis à jour sur place
  * Publiée sur le canal **bêta** de NVDA
* **Fiabilité**
  * Des mathématiques très grandes ou très imbriquées ne peuvent plus bloquer MathCAT ni le faire planter

Pour tous les détails de cette version et des précédentes, consultez l'[historique des versions en anglais](https://github.com/daisy/MathCATForPython/blob/main/readme.md#mathcat-update-log).

[1]: https://github.com/daisy/MathCATForPython/releases/download/V0.7.7/MathCAT-0.7.7.nvda-addon
[2]: https://github.com/daisy/MathCATForPython/releases/download/rc-0.7.9/MathCAT-0.7.9.nvda-addon
