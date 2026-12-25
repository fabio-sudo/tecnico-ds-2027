# Aula 5 — Material teórico: o diagrama de classes

**Programação Back-End (BE) · SA1 — Da planilha ao objeto: o cadastro da oficina**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. As telas do draw.io são reais, capturadas em 25/12/2026. Os diagramas foram gerados a partir do código C\#, que foi compilado e executado com o .NET SDK 10.0.100.

## 1. Onde paramos: cinco arquivos para uma pergunta

Uma pessoa nova entrou na equipe da oficina. No primeiro dia, ela pergunta: "o que o sistema guarda de cada máquina? E a ordem de serviço sabe fazer o quê?".

A resposta está no seu projeto. Só que ele tem **cinco arquivos e 210 linhas**. Ela precisa abrir um por um, passar pelos `if`, pelas mensagens de erro e pelas chaves, e ir juntando tudo na cabeça.

<img src="img/cinco_arquivos_uma_pagina.png" alt="À esquerda, os cinco arquivos do projeto da oficina, que somam 210 linhas. À direita, uma página só, com quatro caixas e uma seta: o diagrama de classes" width="620">

**E se desse para ver tudo numa página?** Dá. É o que você faz hoje.

## 2. A página se chama diagrama de classes

O **diagrama de classes** é o mapa do programa. Ele mostra **quais classes existem**, **o que cada uma guarda**, **o que cada uma sabe fazer** e **quem guarda quem**.

É como o mapa de um jogo: você não vê cada pedra do caminho, mas sabe onde ficam as cidades e que estrada liga uma à outra.

O desenho segue uma linguagem combinada no mundo todo, a **UML**. Por isso, quem programa em outro país, ou em outra linguagem, entende o seu diagrama.

Você já desenhou quase isso: a ficha da Aula 1, com os dados em cima e o que ela sabe fazer embaixo. Hoje a ficha ganha as regras da UML.

## 3. A caixa tem três partes

Um gol, num campeonato. O gol guarda o minuto e quem marcou:

<img src="img/partes_da_caixa.png" alt="A caixa da classe Gol. Parte 1, o nome da classe. Parte 2, os dados: menos MinutoMaximo, int, igual a 120; mais Minuto, int; mais Autor, Jogador. Parte 3, o que ela sabe fazer: mais Gol, que recebe minuto e autor; mais Narrar, que responde string" width="620">

1. **O nome da classe**, igual ao do código.
2. **Os dados**, um por linha, no formato `nome: tipo`.
3. **O que ela sabe fazer**: o construtor e os métodos, sempre com parênteses.

## 4. Os sinais + e -

Na frente de cada linha vai um sinal. Ele responde à pergunta "**quem enxerga isto?**".

| Sinal | No código | Quem enxerga |
|---|---|---|
| `+` | tem `public` na frente | Todas as partes do programa |
| `-` | não tem `public` | Só a própria classe |

Na classe `Gol`, o `MinutoMaximo` é um `const` sem `public`. Se alguém tentar ler de fora, o programa nem começa: `"Gol.MinutoMaximo" é inacessível devido ao seu nível de proteção`. O sinal `-` avisa isso no desenho, antes de alguém tentar.

## 5. Do código para a caixa

<img src="img/codigo_e_caixa.png" alt="Cinco linhas de código e a tradução. public int Minuto, get, private set, vira mais Minuto, int. const int MinutoMaximo igual a 120 vira menos MinutoMaximo, int, igual a 120. public void MarcarGol vira mais MarcarGol, com parênteses. public string Narrar vira mais Narrar, com parênteses, string. O construtor Gol, com int minuto e Jogador autor, vira mais Gol, com minuto, int, e autor, Jogador" width="620">

Duas trocas merecem atenção:

- **A ordem muda.** No C\#, o tipo vem antes: `int Minuto`. No diagrama, o nome vem antes: `Minuto: int`. Leia os dois-pontos como "é do tipo": "Minuto é do tipo int".
- **O `void` some.** Se o método não responde nada, não se escreve nada depois dos parênteses. Se responde, o tipo da resposta vai no fim: `Narrar(): string`.

## 6. O que fica de fora

O diagrama é um mapa, e mapa não mostra tudo. Ficam de fora:

- **o miolo dos métodos**: os `if`, as contas, as mensagens das recusas;
- **o `private set`**: o sinal `+` diz que qualquer parte **lê** o dado. A trava de quem **grava** continua no código;
- **o `Program.cs`**: ele usa as classes, mas não é uma delas.

| A pergunta | Quem responde |
|---|---|
| O que a máquina guarda? | O diagrama |
| Quais são os status de uma ordem? | O diagrama |
| **O que acontece** se alguém concluir uma ordem Aberta? | O código |

> O diagrama conta **o que existe**. O código conta **como funciona**.

## 7. A lista fechada no diagrama

A lista (`enum`) também ganha uma caixa. Ela tem a palavra **«enumeration»** em cima do nome, e embaixo só os valores, na mesma ordem do código:

<img src="img/lista_no_diagrama.png" alt="À esquerda, o código do enum StatusDaFase, com Bloqueada, Aberta e Vencida. À direita, a caixa laranja com a palavra enumeration, o nome StatusDaFase e os três valores" width="520">

A lista não tem sinal, não tem tipo e não tem parênteses. No nosso desenho, ela é laranja, para não confundir com as classes. A cor não é regra da UML: é uma escolha nossa.

## 8. A seta: quem guarda quem

O gol guarda uma ficha de `Jogador`. Essa ligação é uma **seta**:

<img src="img/seta_guarda.png" alt="A caixa Gol, com a linha mais Autor, Jogador, destacada. Uma seta sai do Gol e aponta para a caixa Jogador. Perto do Gol está escrito 0..*; perto do Jogador, 1. Embaixo: cada gol guarda 1 jogador; cada jogador pode estar em nenhum, em um ou em vários gols" width="600">

**A seta sai de quem guarda e aponta para quem é guardado.** Para saber o lado, procure no código: qual das duas classes tem um dado do tipo da outra? É o `Gol`, que tem `Autor: Jogador`. Então a seta sai do `Gol`.

Essa ligação tem nome: **associação**. Leia como uma frase: "o gol **guarda** o jogador". Existem outros tipos de ligação, e eles chegam nas próximas aulas.

**E a lista, precisa de seta?** Não. O tipo já diz qual é a lista: `Status: StatusDaFase`. Guardamos a seta para quando uma **ficha** guarda **outra ficha**.

## 9. Os números da seta

Nas pontas da seta vão dois números. Cada um se lê **do lado em que está**:

- **1**, perto do `Jogador`: cada gol guarda **1** jogador.
- **0..\***, perto do `Gol`: cada jogador pode estar em **nenhum, em um ou em vários** gols. O asterisco quer dizer "quantos forem".

Hoje todas as setas têm estes mesmos números, e a peça já vem com eles. O seu trabalho é **prender a seta do lado certo** e **saber ler**.

## 10. Exemplo resolvido: o festival

O projeto do festival, da Aula 4, tem duas classes e uma lista. Este é o diagrama dele (arquivo `Atividades/drawio/AT01_Festival.drawio`):

<img src="img/diagrama_festival.png" alt="Diagrama do festival. Classe Show: mais Horario, string; mais Banda, Banda; mais Status, StatusDoShow; e os métodos Show, Comecar, Encerrar, DescreverStatus e Apresentar. Seta de Show para Banda, com 0..* e 1. Classe Banda: mais Nome, string; mais Estilo, string; e o construtor. Lista StatusDoShow: Marcado, NoPalco, Encerrado" width="560">

Como ele nasceu, em quatro perguntas:

1. **Quais são as classes e as listas?** Abra as pastas: `Banda`, `Show` e `StatusDoShow`. São três caixas.
2. **O que cada uma guarda?** São as linhas com `{ get; private set; }` e os `const`.
3. **O que cada uma sabe fazer?** São as linhas com parênteses que começam com `public`.
4. **Quem guarda quem?** O `Show` tem um dado do tipo `Banda`. A seta sai do `Show`.

## 11. No draw.io: preencher uma caixa

O arquivo de início já traz as peças na página: duas caixas de classe (1 e 2), uma de lista (3) e a seta (4).

<img src="Atividades/img/tela_01_pecas.png" alt="Tela do draw.io com o arquivo de início da AT03 aberto: duas caixas NomeDaClasse, marcadas 1 e 2, a caixa NomeDaLista, marcada 3, e a seta solta, marcada 4" width="620">

**O nome.** Dê **dois cliques** em `NomeDaClasse`. O texto fica azul. Digite o nome novo e aperte **Enter**.

<img src="Atividades/img/tela_02_nome.png" alt="A caixa com o texto NomeDaClasse selecionado em azul, pronto para ser trocado" width="330">

**O primeiro dado.** Dois cliques em `+ Dado: tipo`. Digite a linha inteira, com o sinal, e aperte **Enter**.

<img src="Atividades/img/tela_03_dado.png" alt="A caixa Personagem com a linha mais Dado, tipo, selecionada em azul" width="330">

**Mais uma linha.** A linha continua escolhida. Aperte **Ctrl + Enter**: nasce uma igual embaixo, e a caixa cresce sozinha. Aperte **F2**, digite a linha nova e **Enter**.

<img src="Atividades/img/tela_04_linha_nova.png" alt="Depois do Ctrl mais Enter, a caixa tem duas linhas iguais, mais Nome, string; a segunda está marcada" width="330">

> O ritmo é este: **digita, Enter, Ctrl + Enter, F2**. Depois de três linhas, a mão faz sozinha.

Os métodos seguem o mesmo ritmo, na parte de baixo. **A linha sobrou?** Clique nela e aperte **Delete**. A caixa encolhe.

<img src="Atividades/img/tela_05_personagem.png" alt="A caixa Personagem pronta, com Nome, Nivel e o construtor Personagem" width="330">

**A lista** tem um cuidado a mais: a palavra «enumeration» precisa ficar. Dê dois cliques no nome e, em seguida, **mais dois cliques em cima de `NomeDaLista`**. Agora só ele está azul.

<img src="Atividades/img/tela_06_lista.png" alt="A caixa da lista em edição: só a palavra NomeDaLista está selecionada em azul, e a palavra enumeration, em cima dela, não" width="330">

## 12. No draw.io: prender a seta

A seta começa solta na página. Clique nela: aparecem as bolinhas azuis. Vamos prender **primeiro a ponta (1)** e **depois o começo (2)**.

<img src="Atividades/img/tela_08_seta_escolhida.png" alt="A seta escolhida, com as bolinhas azuis. A ponta está marcada com 1 e o começo, com 2" width="380">

1. Arraste a bolinha da **ponta** até o **nome** da classe guardada. A caixa inteira fica com a borda azul: pode soltar.
2. Arraste a bolinha do **começo** até o nome da classe que guarda. Solte.

<img src="Atividades/img/tela_10_prender_comeco.png" alt="O começo da seta sendo arrastado até a caixa Missao, que está com a borda azul. A ponta já está presa na caixa Personagem" width="520">

As linhas da `Missao` e da lista aparecem cobertas de propósito: elas são a Parte B da sua atividade.

**Teste:** arraste uma das caixas pelo nome. Se a seta for junto, está presa. Se ficar para trás, faltou prender.

Um número ficou no lugar errado? Clique nele e arraste para perto da ponta certa.

## 13. Guardar o diagrama junto com o código

Você salva **dois** arquivos, na pasta `Diagramas`, dentro do projeto:

| Arquivo | Para que serve | Como fazer |
|---|---|---|
| `Diagrama_de_Classes.drawio` | Abrir e **mudar** depois | Arquivo > Salvar como... > Dispositivo (Guia do draw.io, seção 7) |
| `Diagrama_de_Classes.png` | **Ver** sem precisar do draw.io | Arquivo > Exportar... > PNG (Guia do draw.io, seção 9) |

Dentro do projeto, os dois entram no commit e vão para o GitHub com o código. No site, quem abrir o `.png` já vê o desenho.

## 14. O diagrama e o código andam juntos

<img src="img/andam_juntos.png" alt="Ontem, o código tinha Gols e o diagrama também: os dois dizem o mesmo. Hoje, o código mudou para TotalDeGols e o diagrama continua com Gols: ele ficou para trás" width="600">

Um diagrama errado é **pior** do que nenhum: quem lê confia nele. Por isso, a conferência é sempre a mesma: **código de um lado, diagrama do outro, linha por linha**.

E, quando o código mudar, mude o diagrama no mesmo dia, exporte o PNG de novo e grave os dois no commit. Na Aula 7, a oficina cresce, e o seu diagrama ganha a versão 2.

## 15. Erros comuns

| O que aconteceu | Por quê | O que fazer |
|---|---|---|
| Escrevi `+ string Nome` | Copiei a ordem do C\# | No diagrama é `nome: tipo`: `+ Nome: string` |
| O método ficou sem parênteses | Parece um dado | Todo método tem `()`, mesmo vazio: `+ Concluir()` |
| Pus `: void` no fim | Copiei do código | Quem não responde não tem tipo: apague |
| O nome no diagrama está com acento, e no código, sem | Escrevi como se fala | Copie do código: `EmAndamento`, `Numero` |
| A seta aponta para o lado errado | Desenhei "o jogador fez o gol" | Pergunte quem **guarda**. O dado está em `Gol`; a seta sai do `Gol` |
| Movi a caixa, e a seta ficou para trás | A seta não estava presa | Arraste a bolinha até o **nome** da caixa |
| Uma linha saiu da caixa | Arrastei a linha, e não a caixa | **Ctrl + Z**. Para mover a caixa, arraste pelo nome |
| A palavra «enumeration» sumiu | Digitei com tudo selecionado | **Ctrl + Z**. Dois cliques no nome e mais dois só na palavra |
| O texto aparece cortado | A linha é maior que a caixa | Clique no nome da caixa e arraste a bolinha azul da direita |
| O PNG está diferente do meu desenho | Mudei o desenho depois de exportar | Salve e exporte de novo, com o mesmo nome |

## 16. Onde isso aparece na indústria

Quem chega a um projeto começa pela documentação. O diagrama de classes é uma parte dela: ajuda a conversar sobre o sistema, a combinar uma mudança **antes** de programar e a explicar o que já existe. A UML, que define os sinais e as setas, é uma especificação pública, mantida por uma organização internacional, a OMG.

Muita equipe faz como você faz hoje: guarda o desenho **na mesma pasta do código**, para os dois mudarem juntos.

## 17. Resumo e palavras novas

- A caixa tem três partes: **nome**, **dados** e **o que sabe fazer**.
- `+` é `public`; `-` é o que só a classe usa.
- No diagrama é `nome: tipo`. O método tem parênteses e, se responde, o tipo da resposta no fim.
- A lista fechada tem a palavra «enumeration» e os valores.
- A seta sai de quem **guarda** e aponta para quem **é guardado**.
- O diagrama só vale se for **igual ao código**.

| Palavra | O que quer dizer |
|---|---|
| Diagrama de classes | O mapa das classes: o que guardam, o que sabem fazer e quem guarda quem |
| UML | A linguagem combinada para desenhar programas |
| Atributo | O nome que os livros dão a cada dado da classe |
| Visibilidade | Quem enxerga: `+` para todos, `-` só para a classe |
| Associação | A ligação entre duas classes: uma guarda a outra |
| «enumeration» | A marca da caixa de uma lista fechada |
| Documentação | O que explica o programa para quem chega |

## 18. Verifique o que aprendeu

O diagrama da biblioteca da escola:

<img src="img/diagrama_biblioteca.png" alt="Diagrama da biblioteca. Classe Emprestimo: menos DiasDePrazo, int, igual a 7; mais Livro, Livro; mais Leitor, string; mais Status, StatusDoEmprestimo; métodos Emprestimo, com livro e leitor, Devolver, e Apresentar, que responde string. Seta de Emprestimo para Livro, com 0..* e 1. Classe Livro: mais Titulo, string; mais Paginas, int; e o construtor. Lista StatusDoEmprestimo: ComOLeitor e Devolvido" width="560">

1. Quantas classes e quantas listas este programa tem?
2. O que o empréstimo guarda? Qual desses dados é outra ficha?
3. O que só a própria classe usa? Como você sabe?
4. Qual método responde alguma coisa? Qual é o tipo da resposta?
5. Escreva em C\# a linha do dado `Leitor`.
6. Escreva em C\# a primeira linha do método `Devolver`.
7. Leia a seta nos dois sentidos, em duas frases.
8. O que acontece se alguém devolver o mesmo livro duas vezes? O diagrama responde?
9. A biblioteca quer guardar o nome de quem escreveu o livro. O que muda no diagrama?
10. Alguém desenhou a seta ao contrário, do `Livro` para o `Emprestimo`. O que o desenho passou a dizer? Que linha do diagrama mostra que está errado?
