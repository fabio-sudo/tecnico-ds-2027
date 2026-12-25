# Guia do docente — tutorial para aplicar a Aula 5 (BE-A005) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_005.md`;
> - retomada, lista D1 a D7, devolutiva da BE-NP1a e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_005.md`;
> - guias das ferramentas, os mesmos de Lógica: draw.io, seções 6 a 10; Git, seções 20 e 23;
> - preencher a caixa e prender a seta no draw.io: Material Teórico, seções 11 e 12;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (48 slides).
>
> **Sobre as telas.** As imagens do draw.io são capturas reais de 25/12/2026, do endereço app.diagrams.net, em português.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-5 | Cinco arquivos para uma pergunta; ajuste da Aula 4 | Por que desenhar o programa | Projetor; **Visual Studio** | Ter o cadastro da Aula 4 executando |
| E2 | 15 | 6-9 | **Atividade 1** — No código ou na página? | Ler um diagrama antes de saber as regras | **Visual Studio** e papel, em duplas | Descobrir o que cada um conta |
| E3 | 28 | 10-15 | **Atividade 2** — Monte o diagrama | A caixa, os sinais e a tradução | **Peças de papel**; caneta | Achar as quatro peças intrusas |
| E4 | 42 | 16-26 | **Atividade 3**, Partes A e B — O quadro de missões | Preencher caixas; a lista fechada no desenho | **draw.io** | Pegar o ritmo: Enter, Ctrl + Enter, F2 |
| — | 15 | 27 | Intervalo | — | — | — |
| E5 | 20 | 28-32 | **Atividade 3**, Parte C — A seta | Quem guarda quem; exportar | **draw.io** | Prender a seta do lado certo |
| E6 | 18 | 33-35 | **Atividade 4** — Ache os seis erros | Conferir o desenho com o código | **draw.io** e **Visual Studio**, em duplas | Um erro em cada item da lista |
| E7 | 72 | 36-44 | **Atividade 5** — O diagrama da oficina | Desenhar o próprio projeto | **draw.io**; **Terminal**; **GitHub** | O diagrama igual ao código, no commit |
| E8 | 15 | 45-48 | Fechamento | O desenho muda junto com o código | Projetor; semáforo | Dizer o que fazer quando o código muda |

Soma: 15 + 15 + 28 + 42 + 20 + 18 + 72 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Uma frase para repetir o dia todo:** "onde está isso no código?".

**O caminho da aula.** Cada ideia aparece no papel, no treino e só depois na oficina:

| Etapa | O que entra de novo | Onde volta no desafio |
|---|---|---|
| AT01 | O diagrama como resposta rápida | O pedido da oficina |
| AT02 | Nome, dados, o que sabe fazer; `+` e `-`; `nome: tipo` | Partes A e B |
| AT03 | As caixas, a lista e a seta no draw.io | Partes A, B e C |
| AT04 | A conferência, sempre a partir do código | Parte C, a revisão do colega |

**O que não entra hoje:** composição e agregação (Aula 7), herança (Aula 8), os outros sinais da UML e código novo. Se alguém perguntar "e se a ordem tiver várias máquinas?", elogie e guarde: é a Aula 7.

---

## 2. Antes da aula

### Uma semana antes

- [ ] **Testar o draw.io no laboratório.** Abra `https://app.diagrams.net` em dois ou três computadores, com a conta que os alunos usam. É o item mais importante da lista: a aula depende dele da E4 à E7.
- [ ] Se não abrir, pedir à TI a liberação do endereço ou a instalação do draw.io para computador.
- [ ] Ler os ajustes da Aula 4 (Critérios da Aula 4, seção 9) e separar quem não terminou a Parte D.
- [ ] Combinar com cada aluno que precisa de adequação o que vai ser usado (Plano de Aula, seção B, "Adequações").

### Um dia antes

- [ ] Fazer a AT03 e a AT05 no draw.io, do começo ao fim, num computador do laboratório (PEN-05). Depois de meia hora, a mão pega o ritmo.
- [ ] Abrir `../Atividades/drawio/AT05_Oficina.drawio` num computador da turma: as quatro caixas precisam caber na tela.
- [ ] Imprimir o material da AT02: `../Atividades/Pecas_Monte_o_Diagrama_AT02.pdf`, 3 páginas A4 por grupo. **Página 1** (deitada): o diagrama vazio. **Página 2:** o código. **Página 3:** as dezesseis tiras e a seta. Recorte, misture e prenda com um clipe.
- [ ] Imprimir, por aluno: a AT02 (a página "O seu desenho"), a AT03, a AT05 com a lista D1 a D7 e o semáforo. Por dupla: a AT01, com o diagrama numa **folha separada**, e a AT04. Separe algumas cópias da AT06 e da AT07.
- [ ] Compactar `Codigo_Fonte` e `Atividades/drawio` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Separar o Material Teórico para entregar **depois** da AT02: as figuras das seções 3 e 8 mostram parte da resposta da dinâmica.
- [ ] Contar os vermelhos do semáforo da Aula 4 e escolher a frase para retomar na E1.
- [ ] Separar as anotações da BE-NP1a: quem já foi visto na Aula 4 e quem falta.
- [ ] Conferir as anotações dos slides: as **respostas das atividades** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`.

<img src="../Atividades/img/pecas_at02.png" alt="As três folhas da dinâmica: o diagrama vazio, o código das classes Gol e Jogador e as tiras para recortar" width="560">

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: abrir o projeto `AT03_QuadroDeMissoes` no Visual Studio e o arquivo `AT03_QuadroDeMissoes.drawio` no draw.io, um de cada lado da tela.
- [ ] Aumentar a letra dos dois: **Ctrl** e a roda do mouse.
- [ ] Fechar a janela de propaganda do draw.io, se aparecer.
- [ ] Deixar `PontoDePartida_Aula4/SA1_CadastroDaOficina` num pen drive ou na pasta da rede.
- [ ] Deixar `Gabaritos/drawio` numa pasta sua, **fechado**.
- [ ] Deixar as peças nas mesas, dentro do clipe.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT03 e a AT05 no draw.io | 1h40 | 25 min |
| Imprimir e recortar as peças; imprimir o caderno | 25 min | 5 min |
| Depois da aula: semáforo e registro | cerca de 2 min por aluno | o mesmo |
| Terminar a devolutiva da BE-NP1a, por escrito, para quem faltou | cerca de 3 min por aluno | o mesmo |

**Atenção ao calendário.** No cronograma simulado, a Aula 6 é **no dia seguinte**. A entrega da SA1 usa o diagrama de hoje. Se for assim também no calendário oficial, dê o ajuste de cada aluno ainda nesta aula.

---

## 3. Passo a passo da aula

### E1 — Cinco arquivos para uma pergunta (15 min · slides 1 a 5)

1. **O caminho de hoje (2 min · slides 1 e 2).** Leitura rápida. Aproveite e retome **a frase do semáforo com mais vermelhos**, em um minuto.
2. **A pergunta de quem chegou (5 min · slides 3 e 4).** Alguém novo entra na equipe da oficina e pergunta: "o que o sistema guarda de cada máquina? E a ordem sabe fazer o quê?". Pergunte à turma: "que arquivo você abriria primeiro?". Deixe responderem. No slide 4, o contraste: cinco arquivos e 210 linhas, ou uma página.
3. **O projeto e o ajuste (8 min · slide 5).** `BE\Aula05`, com os arquivos do `.zip`. Cada um abre o próprio `SA1_CadastroDaOficina`, executa e faz o ajuste anotado na Aula 4. Quem parou na Parte D termina agora ou recebe o ponto de partida.

**Combine:** aos 8 minutos, para. O projeto precisa ter as **duas classes**, porque é ele que vai ser desenhado.

### E2 — No código ou na página? (15 min · slides 6 a 9)

#### Atividade 1 — No código ou na página? (AT01 · 15 min · slides 6 a 9)

| | |
|---|---|
| **O que vai ser ensinado** | Ler um diagrama, antes de qualquer regra |
| **Ferramenta** | Pessoa A: o Visual Studio, com `AT01_Festival`. Pessoa B: o diagrama impresso |
| **O que esperar do aluno** | Que a dupla descubra sozinha o que cada um conta |

1. **Combinar (1 min · slide 7).** A pessoa A não olha o desenho; a B não olha a tela.
2. **A corrida (5 min).** Marque o tempo no projetor. Passe atrás de quem está no código e observe **como** procura: pelo nome do arquivo ou abrindo tudo?
3. **Conferência (5 min · slide 8).** As duas comparam as respostas. Projete o diagrama e peça para alguém **apontar** cada resposta.
4. **A conversa (4 min · slide 9).** "Que pergunta o diagrama não respondeu?" A 5. A frase que fica: o diagrama conta **o que existe**; o código, **como funciona**.

| Pergunta | Resposta | O erro mais comum |
|---|---|---|
| 1 | `Nome` e `Estilo` | Listar também o construtor |
| 2 | `Marcado`, `NoPalco`, `Encerrado` | Responder com o texto da tela, "No palco" |
| 3 | A ficha: `Banda: Banda` | "O nome", porque a tela mostra o nome |
| 4 | Cinco, contando o construtor | Quatro: esquecer o construtor |
| 5 | O programa recusa, com o motivo | A pessoa B responder de memória |

**Dê o nome** só no fim: isso se chama **diagrama de classes**, e segue uma linguagem combinada, a **UML**.

### E3 — Monte o diagrama (28 min · slides 10 a 15)

#### Atividade 2 — Monte o diagrama (AT02 · 23 min · slides 10 a 12 e 15)

| | |
|---|---|
| **O que vai ser ensinado** | Traduzir uma linha do código para uma linha da caixa |
| **Ferramenta** | O diagrama vazio, o código e as tiras de papel. Sem computador |
| **O que esperar do aluno** | Colocar doze tiras e a seta, e explicar as quatro que sobraram |

1. **Papéis (2 min · slide 11).** Um lê o código, um procura a tira, um coloca, um confere. Na segunda classe, os papéis trocam. Em trio, quem coloca também confere.
2. **Demonstre uma linha.** "`public int Minuto`. Que tira diz isso?" `+ Minuto: int`. Dado vai no meio.
3. **Montagem (10 min · slide 12).** Só as linhas em **preto** viram tira. O que está em cinza é o miolo. Passe pelas mesas e pergunte: "por que essa e não a outra?".
4. **Conferência (5 min).** Compare com o projetor (anotações do slide 12). Cada grupo explica **uma** intrusa.

| Intrusa | O que costuma acontecer | O que perguntar |
|---|---|---|
| `+ string: Nome` | O grupo aceita, porque tem as mesmas palavras | "O que vem antes dos dois-pontos: o nome ou o tipo?" |
| `+ Autor: string` | O grupo aceita: autor é um nome, nome é texto | "Leia o tipo no código. É `string`?" |
| `- Narrar(): string` | Ninguém olha o sinal | "O que está escrito antes de `string Narrar`?" |
| `+ MarcarGol: int` | Confundem com um dado | "No código, tem parênteses?" |

**A seta é o ponto difícil.** Muita gente vai do jogador para o gol: "o jogador fez o gol". Pergunte: "em qual das duas classes está escrito o nome da outra?". É no `Gol`: `Autor: Jogador`.

#### Dar nome às coisas (5 min · slides 13 e 14)

1. **As três partes (3 min · slide 13).** Aponte no diagrama da mesa: nome, dados, o que sabe fazer.
2. **Os sinais (2 min · slide 14).** `+`, todos enxergam. `-`, só a classe. Volte ao `MinutoMaximo`: se alguém tentar ler de fora, o programa nem começa.

<img src="../img/partes_da_caixa.png" alt="A caixa da classe Gol, com as três partes numeradas e a legenda dos sinais" width="520">

#### O seu desenho (6 min · slide 15)

Cada um pega o desenho da BE-NP1a e transforma **uma** classe em caixa, com outra cor de caneta. **É aqui que você vê o item N5 de todos:** passe pelas mesas, olhe se os nomes parecem os do código e diga uma coisa boa e uma para ajustar. Quem não trouxe usa a classe `Filme`, que está no caderno.

### E4 — A caixa no draw.io (42 min · slides 16 a 26)

#### Do código para a caixa (10 min · slides 16 a 18)

1. **A tradução (4 min · slide 16).** Cubra o lado direito e peça para a turma falar a tradução de cada linha. Duas trocas: a ordem (**nome: tipo**) e o `void`, que some.
2. **O que fica de fora (3 min · slide 17).** O miolo, o `private set` e o `Program.cs`. Se alguém estranhar o `private set`, diga: "o mapa mostra que a porta existe; a fechadura está no código".
3. **A lista (3 min · slide 18).** Uma caixa com «enumeration», o nome e os valores. Sem sinal, sem tipo, sem parênteses.

#### Atividade 3 — O quadro de missões no draw.io, Partes A e B (AT03 · 32 min · slides 19 a 26)

| | |
|---|---|
| **O que vai ser ensinado** | Os gestos do draw.io para preencher uma caixa e uma lista |
| **Ferramenta** | draw.io, com `AT03_QuadroDeMissoes.drawio`; o código aberto ao lado |
| **O que esperar do aluno** | Fazer a primeira caixa junto e a segunda sozinho |

**Um gesto por vez, no projetor.** Mostre, espere, só então o próximo.

1. **Abrir (2 min · slide 20).** **Arquivo > Abrir de > Dispositivo...**. As peças já estão na página. O Visual Studio de um lado, o draw.io do outro: **tecla Windows + seta**.

<img src="../Atividades/img/tela_01_pecas.png" alt="O arquivo de início no draw.io: duas caixas de classe, a lista e a seta" width="560">

2. **O nome e o primeiro dado (4 min · slide 21).** Dois cliques em `NomeDaClasse`. O texto fica azul. Digitar por cima e **Enter**. O mesmo em `+ Dado: tipo`.
3. **O ritmo (4 min · slide 22).** **Ctrl + Enter** cria a linha; **F2** abre para escrever; **Enter** termina. Fale junto com a turma: "digita, Enter, Ctrl + Enter, F2".
4. **O construtor e salvar (2 min · slide 23).** A caixa `Personagem` tem três linhas. **Salvar como...**, na pasta `BE\Aula05`.
5. **Parte B, primeiro no papel (6 min · slide 24).** A turma completa a tabela das sete linhas **antes** de digitar. Confira em voz alta. Quem digita direto erra a ordem e perde mais tempo.
6. **Parte B, a caixa `Missao` (8 min).** Agora é o aluno. Passe pelas mesas.
7. **Parte B, a lista (6 min · slide 25).** O único gesto novo: dois cliques no nome e **mais dois** só na palavra `NomeDaLista`. Assim, «enumeration» fica. Mostre duas vezes.

<img src="../Atividades/img/tela_06_lista.png" alt="A caixa da lista com só a palavra NomeDaLista selecionada" width="330">

Deixe o slide 26 na tela enquanto a turma trabalha:

| O que o aluno vê | O que aconteceu | O que fazer |
|---|---|---|
| Apertou **Enter** e a linha não quebrou | O **Enter** termina a edição | **Ctrl + Enter** cria a linha nova |
| A linha saiu da caixa | Arrastou a linha, e não a caixa | **Ctrl + Z**. A caixa se move pelo nome |
| Sobrou `+ Dado: tipo` | Uma linha a mais | Clicar nela e **Delete** |
| «enumeration» sumiu | Digitou com tudo azul | **Ctrl + Z** e os quatro cliques, com calma |
| O texto aparece cortado | A linha é maior que a caixa | Clicar no nome e arrastar a bolinha azul da direita |

**Se a turma estiver atrasada,** faça a lista no projetor e deixe a seta para depois do intervalo, como está previsto.

### Intervalo (15 min · slide 27)

### E5 — A seta (20 min · slides 28 a 32)

#### Quem guarda quem (5 min · slides 28 e 29)

1. **A pergunta (3 min · slide 28).** Duas classes na tela, sem a seta. "Qual delas tem um dado do tipo da outra?" A linha está no código. A seta **sai** de quem guarda. O nome disso é **associação**.
2. **Os números (2 min · slide 29).** Leia do lado em que cada um está. **1**: cada gol guarda um jogador. **0..\***: cada jogador pode estar em nenhum, em um ou em vários gols. Os números já vêm prontos na peça.

#### Atividade 3, Parte C — Prender a seta e exportar (15 min · slides 30 a 32)

1. **Primeiro a ponta (3 min · slide 30).** Clicar na seta. Arrastar a bolinha da ponta até o **nome** da caixa `Personagem`. A caixa inteira ganha uma borda azul: soltar.
2. **Depois o começo (3 min · slide 31).** O mesmo, até o nome `Missao`. Nessa ordem, os números ficam no lugar.

<img src="../Atividades/img/tela_10_prender_comeco.png" alt="O começo da seta sendo levado até a caixa Missao, com a borda azul" width="480">

3. **O teste (4 min).** Arrastar a caixa `Personagem`. A seta foi junto? Voltar com **Ctrl + Z**. Cada um lê a seta para o colega, nos dois sentidos.
4. **Salvar e exportar (5 min · slide 32).** **Ctrl + S**; depois **Arquivo > Exportar... > PNG**. Abrir a imagem e ver se está inteira. É o ensaio da Parte D do desafio.

### E6 — Ache os seis erros (18 min · slides 33 a 35)

#### Atividade 4 — Ache os seis erros (AT04 · 18 min · slides 33 a 35)

| | |
|---|---|
| **O que vai ser ensinado** | Conferir um diagrama com método, item por item |
| **Ferramenta** | O diagrama com erros e o projeto `AT04_FaseDoChefe` |
| **O que esperar do aluno** | Começar pelo código e achar também o que **falta** |

1. **A regra (1 min · slide 33).** Um lê o código em voz alta; o outro põe o dedo no desenho.
2. **Achar (9 min · slides 34 e 35).** Um erro em cada item da lista. Não confirme nem negue: pergunte "o que o código diz?".
3. **Corrigir no draw.io (4 min).** Quem não chegar à seta, tudo bem: ela é a mais demorada.
4. **Fechar (4 min).** Uma dupla para cada item. Pergunte: "qual foi o mais difícil?". Costuma ser o método que falta, porque não há nada para ver.

As respostas estão no Gabarito, seção 4, e nas anotações do slide 35.

**A lista D1 a D6 é a mesma do desafio.** Diga isso à turma: quem aprendeu a usar aqui já sabe conferir a oficina.

### E7 — O diagrama da oficina (72 min · slides 36 a 44)

#### Atividade 5 — O diagrama da oficina (AT05 · 72 min · slides 36 a 44)

| | |
|---|---|
| **O que vai ser ensinado** | Desenhar o próprio projeto e provar que está certo |
| **Ferramenta** | draw.io, Terminal e GitHub |
| **O que esperar do aluno** | Quatro caixas, uma seta, a revisão de um colega e um commit |

| Quando | Parte | O que fazer |
|---|---|---|
| 0 a 20 min | A — a `Maquina` (slides 36 a 38) | O pedido da oficina em 2 min. Contar antes de desenhar: é a conferência mais barata que existe. A linha do `const` leva o `-`. |
| 20 a 44 min | B — a `OrdemDeServico` e as listas (slide 39) | O construtor é a linha mais comprida. Quem ainda está na Parte A aos 25 min recebe a AT07. |
| 44 a 60 min | C — a seta e a troca de lugar (slide 40) | 5 min para a seta, 7 para o colega conferir, 4 para corrigir. |
| 60 a 72 min | D — a imagem, o commit e o envio (slide 41) | Exportar **depois** de corrigir. Dois arquivos no commit. |

**O código manda.** O gabarito mostra o projeto do gabarito. Se o aluno criou mais um status, como `Cancelada`, o diagrama dele tem quatro valores, e está certo.

**A troca de lugar.** Quem confere **não mexe no mouse**. Ele lê o código, põe o dedo na tela e marca a coluna "Colega". Forme as duplas por tempo: quem terminou a Parte B junto troca junto. Ficou alguém sem par? Confira você.

**A devolutiva da BE-NP1a.** Enquanto a turma desenha, na Parte B, chame quem falta: 3 min por aluno, um ponto forte e um ajuste. Comece por quem está adiantado.

**D1 a D7 com cada aluno.** Cerca de 2 min, na Parte C ou na D. Comece pelo código aberto. O procedimento está nos Critérios, seção 3.

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Não sei se `Maquina: Maquina` está certo" | "Leia a linha no código. Quantas vezes a palavra aparece?" |
| "O diagrama tem cinco dados, e eu contei seis" | "Você contou o `const`? E desenhou?" |
| "Que sinal vai no `TemperaturaMaxima`?" | "Tem `public` na frente?" |
| "Escrevi `Iniciar()` e o colega disse que falta algo" | "O que o `Iniciar` recebe?" |
| "Para que lado vai a seta?" | "Qual das duas classes tem um dado do tipo da outra?" |
| "A seta não gruda" | "Você soltou em cima do nome da caixa? A borda ficou azul?" |
| "Ligo as listas também?" | "O tipo já não diz qual é a lista?" |
| "Meu código tem um erro de nome. Mudo no desenho?" | "O desenho mostra o código. Qual dos dois você quer corrigir primeiro?" |
| "O PNG saiu cortado" | "Tem alguma peça longe, no canto da página?" |

**Se o aluno achar um problema no próprio código** ao desenhar, ótimo: é para isso que o diagrama serve. Corrige o código, executa, corrige o desenho e grava os dois.

#### O commit e o envio

É o ciclo de todo dia (Guia do Git, seção 23). A resposta esperada:

```text
> git add .
> git commit -m "Diagrama de classes da oficina, versão 1"
[main ea2da1f] Diagrama de classes da oficina, versão 1
 2 files changed, 1 insertion(+)
 create mode 100644 Diagramas/Diagrama_de_Classes.drawio
 create mode 100644 Diagramas/Diagrama_de_Classes.png
```

O código do commit muda em cada computador. Confira o **2 files changed**: se aparecer 1, falta o PNG ou o `.drawio`. No site do GitHub, o `.png` abre com um clique: mostre no projetor o de alguém que autorizar.

**Sem internet?** O commit basta para hoje. O envio é a primeira coisa da Aula 6.

**Quem recebeu o ponto de partida** não tem repositório na pasta. Antes da Parte D: `git init`, `dotnet new gitignore`, o nome e o e-mail com `git config` e um commit do que recebeu. O primeiro envio está no Guia do Git, seções 21 e 22.

**Quem não vai terminar.** Sem a seta, o diagrama já mostra classes, dados, métodos e sinais. Grave o que está pronto. A seta é a primeira coisa da Aula 6.

**Quem terminar antes** faz a AT06: escrever as classes que um diagrama pede. É o caminho contrário, e mostra se a pessoa entendeu.

### E8 — Fechamento (15 min · slides 45 a 48)

1. **Mapa velho, caminho errado (4 min · slide 45).** O eletricista chega para consertar uma prensa. O desenho do painel diz que o disjuntor 3 desliga a máquina. Mudaram a ligação no mês passado, e ninguém mudou o desenho. "O que pode acontecer?" Espere. Depois: "e o nosso diagrama, se amanhã alguém mudar a classe?". A regra que fica: **mudou o código, muda o desenho no mesmo dia**.
2. **O que fica de hoje (3 min · slide 46).** A turma completa cada linha antes de você ler.
3. **Semáforo (4 min · slide 47).** Individual, no papel. Recolha.
4. **Próxima aula (4 min · slide 48).** A Aula 6 é a **entrega da SA1**: o programa, o diagrama e a tabela de testes. Peça para **anotar o que trazer**: o projeto com o diagrama e as folhas das Aulas 3 e 4, com os casos 1 a 14. Diga em voz alta o que a turma fez bem na BE-NP1a, sem citar nomes.

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O app.diagrams.net não abre | Rede da escola ou bloqueio | Usar o draw.io para computador, se a TI instalou. Sem nenhum dos dois: fazer a AT03 e a AT05 no papel, com a folha "O seu desenho", e passar para o draw.io quando houver acesso |
| O draw.io abriu em inglês | O navegador está em inglês | Os menus ficam no mesmo lugar: *File*, *Open from*, *Export as*. Os atalhos são iguais |
| O draw.io pergunta onde salvar | Primeira vez naquele computador | Escolher **Dispositivo** (Guia do draw.io, seção 7) |
| O arquivo foi parar em Downloads, às vezes com (1), (2)... no nome | O aluno usou **Baixar**, ou o navegador baixa direto, sem perguntar a pasta | Mover o mais novo para a pasta `Diagramas`, com o nome `Diagrama_de_Classes.drawio`. Da próxima vez: **Salvar como... > Dispositivo** (Guia do draw.io, seções 7 e 10) |
| Apareceu uma janela de propaganda | O draw.io mostra novidades | Fechar no X |
| A página está muito pequena | Tela pequena | **Ctrl** e a roda do mouse; fechar os painéis laterais |
| O projeto da Aula 4 não está no computador | O aluno usou outra máquina | Baixar do repositório dele (Guia do Git, seção 25) ou entregar o ponto de partida |
| O computador não abre o GitHub | Rede da escola ou bloqueio | Ficar com o commit e combinar o envio |

---

## 5. Registro depois da aula

- Anote na tabela dos Critérios, seção 8: quais itens D1 a D7 ficaram "sim" e quem recebeu a devolutiva da BE-NP1a.
- Escreva **um** ajuste por aluno. Ele é a primeira coisa da Aula 6, antes da entrega.
- Conte os vermelhos de cada frase do semáforo: a Aula 6 começa pela frase com mais vermelhos.
- Envie por escrito a devolutiva da BE-NP1a de quem você não conseguiu ver.
- Anote quantos acharam o D3 na AT04 sem ajuda. É a melhor pista de quem confere a partir do código.
- Anote os tempos reais da Parte B da AT03 e da Parte B da AT05: são os que mais podem variar.
