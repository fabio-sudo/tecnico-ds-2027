# Aula 12 — Caderno de atividades

**Programação Back-End (BE) · SA2 — Uma oficina, muitos equipamentos**

> Empresa, pessoas, clube e dados **fictícios**, criados para fins didáticos. A oficina continua no repositório da **dupla**. Crie a pasta `BE\Aula12` para o que você fizer sozinho hoje.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Jogo: quantos arquivos mudam? | Em dupla, no papel | 10 min | E2 |
| AT02 | **Prova prática da SA2:** o equipamento surpresa | **Em dupla**, com uma parte individual | 55 min | E3 |
| AT03 | Dois minutos de oficina: a apresentação | Em dupla, para a turma | 28 min | E4 |
| AT04 | O meu roteiro de recuperação | Individual, com o docente | 62 min | E5, para quem tem critério aberto |
| AT05 | A vitrine do projeto | Individual ou em dupla | 35 min | E5, para quem não tem critério aberto |
| AT06 | Complementar: o painel da oficina | Individual, no Visual Studio | 25 min | Para quem terminar a AT05 ou a AT04 |
| AT07 | Apoio: roteiro da AT02 com o código para completar | Em dupla, com o docente | 55 min | No lugar do enunciado da AT02, por indicação do docente |

A folha **Autoavaliação da SA2** é entregue à parte, no começo da E5. Na última página está o **fechamento** (E6).

**Arquivos prontos** (entregues pelo docente):

- na pasta `Codigo_Fonte`: `Exemplo_ChegouONinja`, `AT05_Modelo_README` e `AT06_PainelDaOficina`;
- na pasta `drawio`: `AT02_Pecas_v5.drawio`;
- o cartão da prova, em papel, só na hora da AT02.

**O que a dupla traz:** o repositório da oficina, com os quatro commits da Aula 11.

Guias das ferramentas (os mesmos de Lógica, na pasta `01_Logica_de_Programacao/Ferramentas`):

- Visual Studio: seções 9 (erros), 10 (abrir um projeto) e 22 (escrever o README);
- draw.io: seções 8 (abrir) e 9 (exportar PNG);
- Git: seções 23 (o ciclo de todo dia), 24 (ver o projeto no site) e 38 (`git pull`).

#### Antes de começar (E1 · 5 min)

**As duas pessoas**, cada uma no seu computador: `git pull`, abrir o projeto e executar, digitando `0` no fim. Marquem:

| O projeto da dupla | Sim | Ainda não |
|---|---|---|
| Abre e executa nos **dois** computadores | | |
| Mostra as dez ordens, vindas do `ordens.json` | | |
| `git status` diz `nothing to commit` | | |
| A Parte D da Aula 11 está pronta (o arquivo com erro vira um aviso) | | |

Um "ainda não"? Chamem o docente **agora**. Se o `git pull` for recusado por causa do `ordens.json`, digitem `git restore ordens.json` e tentem de novo.

<div style="break-before: page"></div>

## AT01 — Jogo: quantos arquivos mudam?

- **Contextualização:** o time da Aula 9 está pronto: guerreiro, mago, arqueiro e curandeiro. Toda semana, o jogo muda alguma coisa. Um projeto bem dividido abre **poucos** arquivos.
- **Objetivo:** dizer, antes de digitar, que arquivos mudam quando chega uma novidade.
- **Tempo estimado:** 10 min (jogo 7, conferência 3).
- **Recursos:** papel e lápis. O computador fica fechado.
- **Conhecimentos envolvidos:** 4.6 Polimorfismo; 4.8.1 Herança (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** as Aulas 8 e 9. **Entregáveis:** a tabela.
- **Critérios de avaliação:** formativa, sem nota. Os pontos são só do jogo.
- **Evidências esperadas:** o nome dos arquivos em cada linha.

**O projeto do time**

```text
Program.cs               cria os quatro, põe na lista grupo e manda todos atacarem
Personagens/
    Personagem.cs        a base: Nome, Vida (começa em 100) e o Atacar, abstract
    Guerreiro.cs         o ataque dele
    Mago.cs              o ataque dele, que gasta mana
    Arqueiro.cs          o ataque dele, que gasta flechas
    Curandeiro.cs        o ataque dele
```

Escrevam **o nome** de cada arquivo que vocês abririam. Se é um arquivo novo, escrevam "novo".

| | A novidade da semana | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Que&nbsp;arquivos?&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Quantos? |
|---|---|---|---|
| 1 | Entra **mais um mago** no time, o Theo | | |
| 2 | O golpe do guerreiro passa a dar 40 de dano | | |
| 3 | Todo mundo começa com 120 de vida | | |
| 4 | Chega um tipo novo: o **ninja**, com bombas de fumaça | | |
| 5 | O ninja chega ao projeto **antigo**, aquele com `if (Tipo == "guerreiro")` em cada método | | |

**Pontos:** 1 por linha certa, com o nome e a quantidade. Os nossos: \_\_\_\_\_\_\_\_

**Depois da demonstração.** O docente pôs o ninja no projeto. Copiem o que o `git status --short` mostrou:

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

O que quer dizer o `M`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ E o `??`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT02 — Prova prática da SA2: o equipamento surpresa

Pessoa 1: ______________________________ Pessoa 2: ______________________________

Cartão: ( ) X ( ) Y Data: \_\_\_\_/\_\_\_\_/\_\_\_\_\_\_

- **Contextualização:** chegou um equipamento novo na oficina. Ninguém avisou antes, como acontece na vida real. O sistema de vocês está preparado?
- **Objetivo:** incluir um tipo novo de equipamento sem mexer nas classes que já funcionavam, com o arquivo e o diagrama em dia.
- **Tempo estimado:** 55 min (Parte A 20, Parte B 13, Parte C 14, Parte D 8).
- **Recursos:** o repositório da dupla; o cartão; Visual Studio; draw.io; Terminal; `AT02_Pecas_v5.drawio`.
- **Conhecimentos envolvidos:** 4.8 Relacionamentos de objetos; 4.8.1 Herança; 4.6 Polimorfismo; 4.5 Interface; 8.6 Manipulação de dados utilizando JSON (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01, BE-CT02 e BE-CT03 (PC p. 48); BE-CS03 — Demonstrar inteligência emocional (PC p. 49).
- **Requisitos:** a oficina da Aula 11.
- **Entregáveis:** estas folhas; o repositório com três commits novos, o `ordens.json` e o diagrama versão 5.
- **Critérios de avaliação:** os cinco critérios da SA2 (BE-SA2-CR01 a CR05), abaixo.
- **Evidências esperadas:** a tela com o equipamento novo; o `git status --short`; os testes; o diagrama; a explicação de cada pessoa.

**Regras.** **Podem consultar:** o projeto de vocês, os cadernos, os materiais teóricos, os exemplos e os guias. **Não podem:** outra dupla nem assistente de inteligência artificial. As **duas** pessoas conversam o tempo todo nas Partes A, B e C. A Parte D é individual e em silêncio.

**O docente vai passar uma vez** e perguntar a cada pessoa sobre a parte que a **outra** digitou. Se um teste falhar, vocês podem corrigir até o fim do tempo.

#### Os critérios (BE-SA2)

| Critério | O que o docente vai conferir |
|---|---|
| CR01 | Herança, interface e polimorfismo são usados onde o problema pede: incluir o equipamento surpresa não exige mudar as classes que já existiam |
| CR02 | As ordens gravadas em JSON voltam iguais quando o programa é aberto de novo, e o arquivo com erro não derruba o programa |
| CR03 | O diagrama diferencia herança, agregação e composição e corresponde ao código |
| CR04 | Código limpo: sem repetição, sem sequência de `if` por tipo e com nomes que explicam (rubrica de 4 níveis) |
| CR05 | Inteligência emocional: ouve, divide as tarefas e resolve as divergências da dupla com respeito (rubrica de 4 níveis) |

<div style="break-before: page"></div>

#### Parte A — O equipamento (20 min · digita a Pessoa 2)

1. **Antes de digitar (3 min).** Leiam o cartão e completem:

| O que **já vem** da classe `Equipamento` | O que só o equipamento novo tem |
|---|---|
| <br><br><br> | <br><br><br> |

2. Na pasta `Maquinas`, usem **Adicionar > Classe**. O nome é o do equipamento, sem espaço e com maiúsculas. A classe:

- herda de quem é comum a todos;
- recebe nome, limite e ano, e recusa o limite fora da faixa;
- registra a medida de hoje, e recusa a medida fora da faixa;
- responde à inspeção do jeito dela.

3. No `Program.cs`, criem os **dois** equipamentos do cartão, registrem a medida de hoje de cada um e ponham na lista `equipamentos`.
4. Executem e digitem `0`. Copiem as linhas novas:

| Na tela | Primeiro equipamento | Segundo equipamento |
|---|---|---|
| No cadastro | <br><br> | |
| Na inspeção do dia | <br><br> | |

5. No Terminal, na pasta do projeto: `git status --short`. Copiem **tudo** o que apareceu:

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Quantas classes que já existiam vocês mudaram? \_\_\_\_\_\_

6. **Pessoa 2** grava e envia, com a mensagem `Equipamento surpresa na oficina`. Depois, avisa: "enviei".

<div style="break-before: page"></div>

#### Parte B — A ordem 111 (13 min · digita a Pessoa 1)

1. **Pessoa 1**, no seu computador: `git pull`.
2. Abram o `ordens.json` e escrevam a ordem 111 do cartão, **depois** da 110. Usem outra ordem como modelo. Olhem as vírgulas.
3. Executem e digitem `0`. No fim, a tela diz `11 ordens gravadas.`? ( ) Sim ( ) Não

> **Disse `0 ordens gravadas.`?** O arquivo tem um erro, e a tela diz em que linha. O que vocês escreveram está guardado no `ordens_com_erro.json`: corrijam lá, copiem tudo e colem no `ordens.json`.

4. **Pessoa 1** grava e envia **agora**, antes dos testes, com a mensagem `Ordem 111 no arquivo`.
5. **Testem.** Escrevam primeiro o que deve acontecer:

| Teste | O que fazer | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Deve&nbsp;acontecer&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Aconteceu&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|
| T1 | No `Program.cs`, criem um equipamento novo com limite `0` | <br><br> | |
| T2 | Apaguem a linha do T1. Executem, concluam a `111`, fechem e abram de novo | <br><br> | |
| T3 | No `ordens.json`, apaguem a vírgula depois de `"Numero": 111` e executem | <br><br> | |

6. **Arrumem a casa.** Apaguem o `ordens_com_erro.json` e tragam de volta o arquivo gravado:

```powershell
git restore ordens.json
git status
```

A resposta termina com `nothing to commit, working tree clean`? ( ) Sim ( ) Não. Se não, sobrou uma linha de teste.

<div style="break-before: page"></div>

#### Parte C — O diagrama, versão 5 (14 min · desenha a Pessoa 2)

1. **Pessoa 2**, no seu computador: `git pull`. Abram no draw.io, em **duas abas**, o `Diagrama_de_Classes.drawio` de vocês e o `AT02_Pecas_v5.drawio`.
2. Nas peças, arrastem o mouse do `1` ao `2`, em volta das duas classes da Aula 11, e usem **Ctrl + C**:

<img src="img/tela_01_escolher_pecas.png" alt="O arquivo das peças no draw.io. O mouse arrastado do ponto 1, em cima à esquerda, ao ponto 2, embaixo à direita, marca as caixas OrdemGravada e ArquivoDeOrdens. Ao lado, a caixa NomeDaClasse para preencher e três ligações: herança, composição e agregação" width="560">

3. No diagrama de vocês, diminuam o zoom (`1`) e usem **Ctrl + V**. As peças chegam **por cima** das outras. Sem clicar em mais nada, segurem pelo nome (`2`) e arrastem para o espaço vazio da direita:

<img src="img/tela_02_colar.png" alt="O diagrama da oficina com as peças coladas por cima das caixas. 1: o botão de menos, no zoom. 2: o nome da caixa OrdemGravada, por onde se arrasta" width="470">

<div style="break-before: page"></div>

<img src="img/tela_03_afastar.png" alt="O diagrama da oficina com as caixas OrdemGravada e ArquivoDeOrdens no espaço vazio da direita" width="470">

4. Tragam, do mesmo jeito, a caixa `NomeDaClasse`. Preencham com o equipamento novo. **O sinal conta:** `+` para o que é público, `-` para o que é privado.
5. Das três ligações do arquivo de peças, **duas** servem. Escolham, tragam e prendam nas caixas certas:

| Ligação | De que caixa | Para que caixa | Por que esta |
|---|---|---|---|
| <br><br> | | | |
| <br><br> | | | |

6. Mudem o título para `versão 5`. Salvem por cima do antigo e exportem a **imagem** de novo, também por cima.
7. No alto do `Program.cs`, escrevam `// Aula 12: versão entregue da SA2.` Executem pela última vez.
8. **Pessoa 2** grava e envia, com a mensagem `Versão entregue da SA2`. **Pessoa 1**: `git pull` e `git log --oneline`.

| Confiram no site do GitHub | Sim |
|---|---|
| Os três commits de hoje estão no alto da lista | |
| Há commits com o nome das **duas** pessoas | |
| A pasta `Diagramas` mostra a versão 5, no `.drawio` e no `.png` | |

<div style="break-before: page"></div>

#### Parte D — A minha explicação (8 min · **individual, em silêncio**)

Nome: ______________________________________

**1.** Leia no `Program.cs` o `foreach` da inspeção do dia. Ele não mudou, e o equipamento novo apareceu na tela com a resposta dele. **Como isso é possível?** (CR01)

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**2.** Alguém conclui a ordem 111 e fecha o programa. Amanhã, o programa abre e mostra que ela está concluída. **Conte o caminho**, do fim de hoje ao começo de amanhã. (CR02)

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**3.** Escreva uma ligação de cada tipo que existe no diagrama da oficina. (CR03)

| Ligação | De qual classe para qual | Como eu sei, olhando o código |
|---|---|---|
| Herança<br><br> | | |
| Composição<br><br> | | |
| Agregação<br><br> | | |

Terminou? Entregue as folhas da AT02 e o cartão. Depois, leia a AT03 com a sua dupla.

---

<div style="break-before: page"></div>

## AT03 — Dois minutos de oficina

- **Contextualização:** numa empresa, quem faz o sistema também mostra. Em dois minutos, quem assiste precisa entender o que mudou e por que isso importa.
- **Objetivo:** apresentar o resultado e contar como a dupla trabalhou.
- **Tempo estimado:** 28 min (preparar 4, apresentar 2 por dupla).
- **Recursos:** o projeto aberto; o Terminal; as três frases abaixo.
- **Conhecimentos envolvidos:** 4.6 Polimorfismo; 4.8.1 Herança (PC p. 50).
- **Capacidades desenvolvidas:** BE-CS03 — Demonstrar inteligência emocional (PC p. 49).
- **Requisitos:** AT02, até onde deu. **Entregáveis:** as frases e a tabela de quem ouviu.
- **Critérios de avaliação:** é uma evidência do BE-SA2-CR05. **Falar bem não vale ponto**, e errar uma palavra não tira.
- **Evidências esperadas:** as duas pessoas falam.

<img src="../img/dois_minutos.png" alt="Três cartões. 1, Mostre, 40 segundos: o programa aberto, com o equipamento novo no cadastro e na inspeção. 2, Prove, 40 segundos: que arquivo é novo, qual mudou e quais ficaram como estavam. 3, Conte, 40 segundos: uma hora em que vocês discordaram e como resolveram" width="470">

**Preparem (4 min).** Decidam quem fala o quê e escrevam só o começo de cada frase:

| Cartão | Quem fala | A frase começa assim |
|---|---|---|
| 1. Mostre | | "Chegou na oficina..."<br> |
| 2. Prove | | "O arquivo novo é... O único que mudou foi..."<br> |
| 3. Conte | | "A gente discordou quando... e resolveu..."<br> |

> **Nunca discordaram?** Contem uma decisão: quem propôs, o que a outra pessoa perguntou e por que ficou assim.

**Ouçam.** Anotem uma coisa boa de **três** duplas. Uma coisa que vocês viram, não um elogio qualquer:

| Dupla | O que eu vi de bom |
|---|---|
| | |
| | |
| | |

<div style="break-before: page"></div>

## AT04 — O meu roteiro de recuperação

- **Contextualização:** no jogo, quem perde uma fase não recomeça o jogo inteiro. Volta **àquela** fase, com o que já aprendeu.
- **Objetivo:** retomar os critérios que ficaram abertos no semestre e mostrar que agora você sabe.
- **Tempo estimado:** 62 min.
- **Recursos:** o **Roteiro individual**, preenchido pelo docente; os materiais que ele indica; o seu computador.
- **Conhecimentos envolvidos:** os das partes marcadas no roteiro.
- **Capacidades desenvolvidas:** as dos critérios marcados no roteiro.
- **Requisitos:** o roteiro em mãos. **Entregáveis:** as partes marcadas.
- **Critérios de avaliação:** os **mesmos** da SA1 e da SA2, com outro tema: a loja de jogos (SA1) e o clube do bairro (SA2).
- **Evidências esperadas:** a parte refeita e a sua explicação.

<img src="../img/caminho_da_recuperacao.png" alt="Quatro passos: 1, ache o critério aberto, no seu roteiro. 2, releia só a parte que o roteiro indica. 3, refaça em outro tema, a loja ou o clube. 4, explique o que mudou, em um minuto. Embaixo: um critério de cada vez, primeiro os da SA1, que são a base dos outros" width="600">

1. Leia o roteiro. Pergunte ao docente o que não ficou claro **antes** de começar.
2. Comece pela **primeira** linha marcada. Releia só as seções indicadas (até 10 min).
3. Faça a parte. Travou por mais de 5 minutos? Levante a mão.
4. Terminou a parte? Chame. Você executa e explica em um minuto **o que entendeu agora que não tinha entendido antes**. Escreva antes, para não esquecer:

| Critério | O que eu entendi agora |
|---|---|
| | <br><br> |
| | <br><br> |

5. O tempo acabou e falta uma parte? Combine a data com o docente. Ela vai no roteiro.

<div style="break-before: page"></div>

## AT05 — A vitrine do projeto

- **Contextualização:** o repositório da oficina é o seu primeiro sistema de verdade. Quem abre a página vê uma lista de pastas e não entende nada. Falta a vitrine.
- **Objetivo:** escrever o `README.md` da oficina.
- **Tempo estimado:** 35 min.
- **Recursos:** `AT05_Modelo_README`; Guia do Visual Studio, seção 22; Material Teórico, seção 10; o `README.md` que você fez na SA3 de Lógica.
- **Conhecimentos envolvidos:** 4.8 Relacionamentos de objetos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT03 — Aplicar técnicas de código limpo (clean code) (PC p. 48).
- **Requisitos:** AT02 entregue. **Entregáveis:** o `README.md` no repositório da dupla.
- **Critérios de avaliação:** sem nota. Não muda nenhum critério da SA2.
- **Evidências esperadas:** a página do repositório com o texto e o diagrama.

1. Copie o `README.md` do modelo para a pasta do projeto, ao lado do `Program.cs`. Se a sua dupla também não tem critério aberto, façam juntos.
2. Complete as lacunas. Em "O que o programa faz", escreva para **uma pessoa da oficina**: sem "classe", sem "herança".
3. Em "A tela", cole cinco ou seis linhas que mostrem o programa em ação.
4. Confira se o diagrama aparece. O caminho dele no texto é `Diagramas/Diagrama_de_Classes.png`.
5. **Não ponha** telefone, endereço, e-mail nem sobrenome completo.
6. Grave com a mensagem `README da oficina`, envie e abra a página no site.
7. Troque com alguém de outra dupla. Leia a página dela e responda: o que o programa faz? O que faltou?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT06 — Complementar: o painel da oficina

- **Contextualização:** a gerência quer um painel na parede com três números da oficina. O painel é **outro programa**. Ele só recebe um arquivo.
- **Objetivo:** ler o `ordens.json` da oficina e gravar um resumo para outro programa usar.
- **Tempo estimado:** 25 min.
- **Recursos:** o projeto `AT06_PainelDaOficina`; Material Teórico da Aula 10, seções de LINQ, e da Aula 11, seção 13.
- **Conhecimentos envolvidos:** 2.3.4 Coleção de objetos JSON (PC p. 48); 8.6 Manipulação de dados utilizando JSON (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (clean code) (PC p. 48).
- **Requisitos:** AT05, ou a AT04 terminada. **Entregáveis:** o projeto com o `painel.json`.
- **Critérios de avaliação:** sem nota. O resumo vem das ordens, e não de números digitados.
- **Evidências esperadas:** o arquivo novo.

1. Copie o projeto para `BE\Aula12` e execute. A tela mostra `Ordens no arquivo: 11`. O programa já lê o arquivo da oficina.
2. Faça a lista `pendentes`: as ordens que não estão `"Concluida"`.
3. Monte o `painel` com um tipo anônimo, como na Aula 11: quantas ordens, quantas pendentes e quantos minutos faltam.
4. Grave em `painel.json`, um dado por linha. Ele começa assim:

```json
{
  "Ordens": 11,
  "Pendentes": 7,
  "MinutosQueFaltam": 390,
```

5. **Quer mais um?** Acrescente `PorTecnico`: para cada técnico, quantas ordens pendentes. Use o `GroupBy` da Aula 10 e deixe de fora as ordens sem técnico.

```json
  "PorTecnico": [
    {
      "Tecnico": "Carla Dias",
      "Ordens": 2
    },
```

6. Para pensar: o painel lê o arquivo toda vez que alguém abre o programa da oficina. E se o painel ficasse em **outra cidade**? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT07 — Apoio: roteiro da AT02 com o código para completar

- **Contextualização:** se a dupla travou na AT02, siga este roteiro com o docente. As respostas são escritas nas folhas da AT02.
- **Objetivo:** o mesmo da AT02.
- **Tempo estimado:** 55 min, no lugar do enunciado da AT02. Os testes, as perguntas e a Parte D são os mesmos.
- **Recursos:** os da AT02; o `Torno.cs` de vocês, aberto ao lado.
- **Conhecimentos envolvidos:** os da AT02. **Capacidades desenvolvidas:** as da AT02.
- **Requisitos:** indicação do docente. **Entregáveis:** os mesmos da AT02, até onde a dupla chegar.
- **Critérios de avaliação:** os mesmos da AT02. O que faltar hoje entra na recuperação, com outro tema.
- **Evidências esperadas:** as mesmas da AT02.

#### Passo 1 — A classe (Parte A, item 2)

O `Torno` é o parente mais próximo. Completem com os nomes de vocês:

```csharp
public class ____________ : ____________
{
    const int ____________ = ____________;   // o que o medidor consegue ler

    public int LimiteDe____________ { get; private set; }
    public int Ultima____________ { get; private set; }

    public ____________(string nome, int limite, int ano) : ____________(nome, ano)
    {
        if (limite < 1 || limite > ____________)
        {
            throw new ArgumentException($"Limite inválido na {nome}: {limite}.");
        }

        ____________ = limite;
    }
```

O método que registra segue o mesmo desenho: pergunta se está fora da faixa, recusa com `throw`, ou guarda.

<div style="break-before: page"></div>

#### Passo 2 — A resposta à inspeção (Parte A, item 2)

```csharp
    public ____________ string Inspecionar()
    {
        string medidas = $"{____________} (até {____________})";

        if (____________ > ____________)
        {
            return $"ACIMA DO LIMITE: {medidas}";
        }
        else
        {
            return $"____________: {medidas}";
        }
    }
}
```

A unidade do cartão (kg ou m/min) entra dentro do texto `medidas`. Se aparecer `CS0534`, falta o `Inspecionar` ou a palavra que combina com o `abstract`.

#### Passo 3 — Os dois objetos (Parte A, item 3)

Depois do último torno, três gestos para cada um: criar com `new`, registrar a medida, `equipamentos.Add(...)`. Esquecer o `Add` deixa o equipamento fora da tela **e** derruba a ordem 111.

#### Passo 4 — A ordem 111 (Parte B, item 2)

O `ordens.json` termina com `}` e `]`. A 111 entra **entre** os dois, com uma vírgula depois do `}` da 110:

```json
  },
  {
    "Numero": 111,
    "Equipamento": "____________",
    "Tecnico": "____________",
    "Status": "EmAndamento",
    "Servicos": [
      {
        "Descricao": "____________",
        "Minutos": ____
      },
      {
        "Descricao": "____________",
        "Minutos": ____
      }
    ]
  }
]
```

<div style="break-before: page"></div>

#### Passo 5 — As ligações (Parte C, item 5)

Para cada uma, façam a pergunta em voz alta:

| Pergunta | Se a resposta é sim |
|---|---|
| O equipamento novo **é um** `Equipamento`? | Herança: o triângulo encosta na caixa da base |
| A `OrdemGravada` faz `new Servico(...)` dentro dela? | Composição, o losango cheio |
| Ou ela **recebe** a lista de serviços já pronta, no construtor? | Agregação, o losango vazio |

#### Passo 6 — Os três commits

| Quem | Mensagem | Depois de |
|---|---|---|
| Pessoa 2 | `Equipamento surpresa na oficina` | A Parte A |
| Pessoa 1 | `Ordem 111 no arquivo` | A ordem 111 aparecer na tela |
| Pessoa 2 | `Versão entregue da SA2` | O diagrama e a imagem prontos |

Sempre a mesma sequência: `git add .`, `git commit -m "..."`, `git push`. A outra pessoa: `git pull`.

<div style="break-before: page"></div>

## Fechamento — Para levar ao segundo semestre

Nome: ______________________________________

**Individual, 4 min.** Entregue esta folha na saída.

| | |
|---|---|
| Uma coisa que eu sei fazer hoje e não sabia no começo do ano | <br><br> |
| Uma coisa que eu ainda quero entender melhor | <br><br> |
| Uma coisa que eu vou fazer igual com a próxima dupla | <br><br> |
| Uma coisa que eu vou fazer diferente | <br><br> |

**No segundo semestre:** a oficina sai da tela preta. Outros programas vão pedir as ordens pela internet, e o nosso vai responder em JSON. Na Aula 13, a pergunta é: **o que acontece quando o navegador pede uma página?**
