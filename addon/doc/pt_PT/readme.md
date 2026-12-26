# MathCAT

*Esta página foi traduzida automaticamente (com IA) e ainda não foi revista por um tradutor. O original é a [versão em inglês](https://github.com/daisy/MathCATForPython/blob/main/readme.md).*

* Autor: Neil Soiffer
* Compatibilidade com o NVDA: 2025.1 ou posterior. Um único extra funciona com o NVDA de 32 e de 64 bits.
* Transferir a [versão estável (0.7.7)][1]
* Transferir a [versão candidata (0.7.9-rc.1)][2]

O MathCAT substitui o MathPlayer, porque o MathPlayer já não tem suporte. O MathCAT gera fala e braille a partir de MathML. A fala que o MathCAT produz para a matemática é enriquecida com prosódia para soar mais natural. A fala pode ser navegada em três modos, com os mesmos comandos do MathPlayer. Além disso, o nó de navegação é indicado na linha braille.

As línguas suportadas são: chinês (simplificado), chinês (tradicional), inglês, finlandês,
francês, alemão, grego, húngaro, indonésio, japonês, norueguês, persa, polaco,
português (do Brasil), russo, espanhol, sueco e vietnamita.

Os códigos braille suportados são: Nemeth, UEB Technical, CMU (espanhol/português),
e as normas de código braille francesa, russa, sueca e vietnamita.
São também suportadas as normas de código braille alemã/austríaca para a notação matemática ASCIIMath e LaTeX.

Estão em curso traduções para outras línguas e códigos braille.

O MathCAT tem várias opções de configuração que controlam a fala, a navegação e o braille.
Muitas delas podem ser definidas na caixa de diálogo de definições do MathCAT (no menu Preferências do NVDA).
Para mais informações sobre estas definições, consulte a [documentação do MathCAT](https://nsoiffer.github.io/MathCAT/users.html) (em inglês).
A documentação inclui uma ligação para [uma tabela com todos os comandos de navegação do MathCAT](https://nsoiffer.github.io/MathCAT/nav-commands.html).

Nota: o MathCAT é uma biblioteca geral para gerar fala e braille a partir de MathML. É usado por outros projetos de tecnologias de apoio além do NVDA. Para informações sobre o projeto MathCAT em geral, consulte a [página de documentação do MathCAT](https://nsoiffer.github.io/MathCAT).

Quem deve usar o MathCAT:

* Quem usa uma das línguas ou um dos códigos braille suportados.
* Quem precisa de braille Nemeth de alta qualidade (o Nemeth do MathPlayer baseia-se na geração de Nemeth do liblouis, que tem vários erros importantes e tecnicamente difíceis de corrigir).
* Quem usa a voz Eloquence.
* Quem lê documentos PDF ou HTML gerados a partir de LaTeX com a etiquetagem (tagging) ativada. Esses documentos usam uma nova funcionalidade do MathML para exprimir a intenção do autor, o que pode melhorar a fala.

Quem NÃO deve usar o MathCAT:

* Quem prefere o Access8Math (pela fala ou por outras funcionalidades).

## Histórico de atualizações do MathCAT

### Versão 0.7.9 (versão candidata 1)

Estas são as alterações desde a versão 0.7.7.

#### Principais novidades para os utilizadores

* **Fala**
  * Novas línguas: **japonês**, **chinês simplificado** e **persa**
  * Grandes atualizações em **espanhol**, **norueguês**, **russo**, **polaco**, **húngaro** e **sueco**
  * As unidades e as moedas são reconhecidas e lidas muito melhor
  * A divisão longa e a adição/subtração em coluna são lidas em todas as línguas
* **Braille**
  * Muitas correções no **Nemeth**, verificadas com os exemplos do código Nemeth de 2022
  * **UEB** atualizado para a Guidance for Technical Material (GTM) mais recente
  * Cobertura do **CMU** muito melhor
  * Letras manuscritas (script) corrigidas em todos os códigos braille
* **Navegação**
  * Os sistemas de equações são navegados uma equação de cada vez
  * Os elementos que não dizem nada são ignorados
  * A divisão longa e as contas em coluna podem ser navegadas por algarismo, linha e coluna
* **Extra do NVDA**
  * **Língua: Automático** identifica agora a língua de cada expressão
  * O braille matemático é atualizado no próprio lugar
  * Publicado no canal **beta** do NVDA
* **Fiabilidade**
  * Expressões matemáticas muito grandes ou muito aninhadas já não podem bloquear o MathCAT nem fazê-lo falhar

Para todos os pormenores desta versão e das anteriores, consulte o [histórico de atualizações em inglês](https://github.com/daisy/MathCATForPython/blob/main/readme.md#mathcat-update-log).

[1]: https://github.com/daisy/MathCATForPython/releases/download/V0.7.7/MathCAT-0.7.7.nvda-addon
[2]: https://github.com/daisy/MathCATForPython/releases/download/rc-0.7.9/MathCAT-0.7.9.nvda-addon
