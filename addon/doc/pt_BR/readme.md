# MathCAT

*Esta página foi traduzida automaticamente (com IA) e ainda não foi revisada por um tradutor. O original é a [versão em inglês](https://github.com/daisy/MathCATForPython/blob/main/readme.md).*

* Autor: Neil Soiffer
* Compatibilidade com o NVDA: 2025.1 ou posterior. Um único complemento funciona com o NVDA de 32 e de 64 bits.
* Baixar a [versão estável (0.7.7)][1]
* Baixar a [versão candidata (0.7.9-rc.1)][2]

O MathCAT substitui o MathPlayer, porque o MathPlayer não tem mais suporte. O MathCAT gera fala e braile a partir de MathML. A fala que o MathCAT produz para a matemática é enriquecida com prosódia para soar mais natural. A fala pode ser navegada em três modos, com os mesmos comandos do MathPlayer. Além disso, o nó de navegação é indicado na linha braile.

Os idiomas suportados são: chinês (simplificado), chinês (tradicional), inglês, finlandês,
francês, alemão, grego, húngaro, indonésio, japonês, norueguês, persa, polonês,
português (brasileiro), russo, espanhol, sueco e vietnamita.

Os códigos braile suportados são: Nemeth, UEB Technical, CMU (espanhol/português),
e os padrões de código braile francês, russo, sueco e vietnamita.
Também são suportados os padrões de código braile alemão/austríaco para a notação matemática ASCIIMath e LaTeX.

Outras traduções de idiomas e códigos braile estão em andamento.

O MathCAT tem várias opções de configuração que controlam a fala, a navegação e o braile.
Muitas delas podem ser ajustadas na caixa de diálogo de configurações do MathCAT (no menu Preferências do NVDA).
Para mais informações sobre essas configurações, consulte a [documentação do MathCAT](https://nsoiffer.github.io/MathCAT/users.html) (em inglês).
A documentação inclui um link para [uma tabela com todos os comandos de navegação do MathCAT](https://nsoiffer.github.io/MathCAT/nav-commands.html).

Observação: o MathCAT é uma biblioteca geral para gerar fala e braile a partir de MathML. Ele é usado por outros projetos de tecnologia assistiva além do NVDA. Para informações sobre o projeto MathCAT em geral, consulte a [página de documentação do MathCAT](https://nsoiffer.github.io/MathCAT).

Quem deve usar o MathCAT:

* Quem usa um dos idiomas ou códigos braile suportados.
* Quem precisa de braile Nemeth de alta qualidade (o Nemeth do MathPlayer se baseia na geração de Nemeth do liblouis, que tem vários erros importantes e tecnicamente difíceis de corrigir).
* Quem usa a voz Eloquence.
* Quem lê documentos PDF ou HTML gerados a partir de LaTeX com a marcação (tagging) ativada. Esses documentos usam um novo recurso do MathML para expressar a intenção do autor, o que pode melhorar a fala.

Quem NÃO deve usar o MathCAT:

* Quem prefere o Access8Math (pela fala ou por outros recursos).

## Histórico de atualizações do MathCAT

### Versão 0.7.9 (versão candidata 1)

Estas são as mudanças desde a versão 0.7.7.

#### Principais novidades para os usuários

* **Fala**
  * Novos idiomas: **japonês**, **chinês simplificado** e **persa**
  * Grandes atualizações em **espanhol**, **norueguês**, **russo**, **polonês**, **húngaro** e **sueco**
  * Unidades e moedas são reconhecidas e faladas muito melhor
  * A divisão longa e a adição/subtração armadas são faladas em todos os idiomas
* **Braile**
  * Muitas correções no **Nemeth**, conferidas com os exemplos do código Nemeth de 2022
  * **UEB** atualizado para a Guidance for Technical Material (GTM) mais recente
  * Cobertura do **CMU** muito melhor
  * Letras cursivas (script) corrigidas em todos os códigos braile
* **Navegação**
  * Sistemas de equações são navegados uma equação por vez
  * Elementos que não dizem nada são pulados
  * A divisão longa e as contas armadas podem ser navegadas por dígito, linha e coluna
* **Complemento do NVDA**
  * **Idioma: Automático** agora identifica o idioma de cada expressão
  * O braile matemático é atualizado no próprio lugar
  * Publicado no canal **beta** do NVDA
* **Confiabilidade**
  * Expressões matemáticas muito grandes ou muito aninhadas não podem mais travar o MathCAT nem fazê-lo fechar inesperadamente

Para todos os detalhes desta versão e das anteriores, consulte o [histórico de atualizações em inglês](https://github.com/daisy/MathCATForPython/blob/main/readme.md#mathcat-update-log).

[1]: https://github.com/daisy/MathCATForPython/releases/download/V0.7.7/MathCAT-0.7.7.nvda-addon
[2]: https://github.com/daisy/MathCATForPython/releases/download/rc-0.7.9/MathCAT-0.7.9.nvda-addon
