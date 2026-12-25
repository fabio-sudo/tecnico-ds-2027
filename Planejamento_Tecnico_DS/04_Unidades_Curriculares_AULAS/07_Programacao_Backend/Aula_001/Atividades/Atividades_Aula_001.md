# Aula 1 — Caderno de atividades

**Programação Back-End (BE) · SA1 — Da planilha ao objeto: o cadastro da oficina**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `BE\Aula01` e salve nela os treinos de hoje. O projeto da oficina fica em `BE\SA1_CadastroDaOficina`, a partir da AT05.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Diagnóstico: o elenco em três vetores | Individual, no papel e depois na tela | 20 min | E2 |
| AT02 | Dinâmica: soltos ou em ficha? | Em grupos de quatro, com as cartas | 18 min | E3 |
| AT03 | Prática guiada: a ficha do jogador | Individual, no Visual Studio, junto com o docente | 35 min | E4 |
| AT04 | Prática guiada: os personagens do jogo | Individual, no Visual Studio, junto com o docente | 25 min | E5 |
| AT05 | **Desafio da SA1:** o cadastro da oficina | Individual, no Excel, no Visual Studio e no Terminal | 65 min | E6 |
| AT06 | Complementar: duas variáveis, uma ficha só | Individual, no Visual Studio | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com as telas esperadas | Individual, com o docente | 65 min | No lugar do enunciado da AT05, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- pasta `Codigo_Fonte`:
    - `Exemplo_SoOsGolsMudaram`, `Exemplo_UmaFicha`, `Exemplo_DuasFichas`, `Exemplo_FichaEmBranco`, `Exemplo_TimeDeFichas` e `Exemplo_LugarVazio`: exemplos do Material Teórico;
    - `AT01_ElencoDoTime`, `AT04_PersonagensDoJogo` e `AT06_DuasVariaveis`: os pontos de partida dos treinos;
    - `SA1_CadastroDaOficina`: o programa antigo da oficina, ponto de partida da AT05;
- `Atividades/Planilha_da_Oficina.xlsx`: a planilha que o supervisor usa (AT05);
- as cartas da AT02, em papel.

Guias das ferramentas (os mesmos de Lógica, na pasta `01_Logica_de_Programacao/Ferramentas`):

- Visual Studio: seções 2 a 5 (criar um projeto), 7 (executar), 9 (ler um erro) e 10 (abrir um projeto pronto);
- Git: seções 19 (um repositório novo) e 20 (o commit que fecha uma etapa).

---

## AT01 — Diagnóstico: o elenco em três vetores

- **Contextualização:** você já sabe guardar uma lista num vetor e percorrer a lista com o `for`. Antes de aprender algo novo, mostre o que ficou de Lógica. **Não vale nota:** serve para o docente saber por onde começar.
- **Objetivo:** ler um programa com três vetores e dizer o que ele mostra.
- **Tempo estimado:** 20 min (papel 12, conferência na tela 8).
- **Recursos:** este caderno. Depois, o projeto `AT01_ElencoDoTime` no Visual Studio.
- **Conhecimentos envolvidos:** retomada de Lógica: vetor, `for`, acumulador e `if` (PC p. 29-30).
- **Capacidades desenvolvidas:** preparação para BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** Lógica, Aulas 6 a 11.
- **Entregáveis:** as seis respostas.
- **Critérios de avaliação:** diagnóstica, sem nota (MSEP p. 125).
- **Evidências esperadas:** a folha respondida antes de executar, com as correções depois.

Leia o programa **sem executar**:

```csharp
string[] nomes = { "Ana", "Bia", "Caio", "Duda" };
int[] camisas = { 10, 4, 8, 11 };
int[] gols = { 7, 3, 5, 9 };
int total = 0;   // acumulador

for (int i = 0; i < nomes.Length; i++)
{
    Console.WriteLine($"{camisas[i]} - {nomes[i]}: {gols[i]} gols");
    total = total + gols[i];
}

Console.WriteLine($"Total: {total} gols");
```

1. Quantas linhas aparecem na tela? \_\_\_\_\_\_\_\_\_\_
2. Quanto vale `nomes[2]`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Escreva a **terceira** linha da tela, igualzinha: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Quanto aparece no total? \_\_\_\_\_\_\_\_\_\_
5. O técnico quer ver só quem fez **5 gols ou mais**. Escreva o `if` que falta: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. A Eva entrou no time: camisa 7, com 12 gols em outro campeonato. Em **quantos lugares** do programa você mexe? \_\_\_\_\_\_\_\_ E se esquecer um deles? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Conferência (8 min).** Abra o projeto `AT01_ElencoDoTime`, execute e corrija a sua folha com outra cor. Não apague: a correção também conta o que você aprendeu.

---

<div style="break-before: page"></div>

## AT02 — Dinâmica: soltos ou em ficha?

- **Contextualização:** os dados do time estão em três vetores. E se alguém mexer em **um** deles? Vocês são os vetores.
- **Objetivo:** perceber, com as cartas na mão, por que os dados de uma pessoa precisam andar juntos.
- **Tempo estimado:** 18 min (combinar 2, rodada A 7, rodada B 5, conversa 4).
- **Recursos:** o envelope A (12 cartas soltas) e o envelope B (4 fichas preenchidas e 2 em branco); lápis.
- **Conhecimentos envolvidos:** 4 Programação orientada a objetos; 4.1 Definição (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48); BE-CS02 — Demonstrar pensamento analítico (PC p. 49).
- **Requisitos:** AT01.
- **Entregáveis:** a tabela do grupo e as duas frases do fim.
- **Critérios de avaliação:** formativa, sem nota. O grupo explica o que ficou errado e por que a ficha resolve.
- **Evidências esperadas:** a tabela preenchida.

**Papéis.** Quem cuida dos **nomes**, quem cuida das **camisas**, quem cuida dos **gols** e quem é o **narrador**, que lê as ordens e escreve. Em trio, o narrador também cuida das camisas.

#### Rodada A — Cartas soltas (envelope A)

1. Montem as linhas do time: um nome, uma camisa e os gols, lado a lado. A ordem é a da AT01.
2. O narrador lê: "**Organizem os gols, do maior para o menor.**" Só quem cuida dos gols mexe nas cartas.
3. Leiam cada linha em voz alta e preencham:

| Nome | Gols na mesa, depois da ordem | Gols de verdade (AT01) | Certo ou errado? |
|---|---|---|---|
| Ana | \_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Bia | | | |
| Caio | | | |
| Duda | | | |

4. Somem os gols da mesa. Mudou? \_\_\_\_\_\_\_\_\_\_ Alguém perceberia o erro só olhando o total? \_\_\_\_\_\_\_\_\_\_
5. A Eva chegou: camisa 7, 12 gols. Quantas cartas novas vocês precisam fazer? \_\_\_\_\_\_\_\_

#### Rodada B — Em ficha (envelope B)

1. Montem o time de novo, agora com as fichas preenchidas.
2. O narrador lê a **mesma** ordem: "Organizem os gols, do maior para o menor."
3. Alguma linha ficou errada? \_\_\_\_\_\_\_\_\_\_ Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. A Eva chegou. Usem uma ficha em branco. Quantas fichas novas? \_\_\_\_\_\_\_\_

#### Para fechar

- A ficha **em branco** serve para \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- A ficha **preenchida** é \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT03 — Prática guiada: a ficha do jogador

- **Contextualização:** a ficha de papel vai virar código. Você escreve o programa do zero, junto com o docente.
- **Objetivo:** escrever uma classe e criar objetos com ela.
- **Tempo estimado:** 35 min.
- **Recursos:** Visual Studio; Material Teórico, seções 4 a 8; Guia do Visual Studio, seções 2 a 5, 7 e 9.
- **Conhecimentos envolvidos:** 4.3 Classes (PC p. 49); 4.3.4 Atributos; 4.4 Objetos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** AT02.
- **Entregáveis:** o projeto `BE\Aula01\AT03_FichaDoJogador`.
- **Critérios de avaliação:** formativa, sem nota. O programa executa em cada passo, com a tela esperada.
- **Evidências esperadas:** a tela do passo 6.

#### Passo 1 — O projeto e o modelo (8 min)

1. Crie o projeto de console `AT03_FichaDoJogador` em `BE\Aula01`.
2. Apague tudo e escreva:

```csharp
// AT03 - A ficha do jogador (prática guiada)

class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;
}
```

3. **Ainda não execute.** Este é só o modelo: a ficha em branco. O programa ainda não tem nada para fazer.

#### Passo 2 — A primeira ficha (7 min)

Escreva **acima** da classe, logo depois do comentário:

```csharp
Jogador ana = new Jogador();
ana.Nome = "Ana";
ana.Camisa = 10;
ana.Gols = 7;

Console.WriteLine($"{ana.Camisa} - {ana.Nome}: {ana.Gols} gols");
```

Execute. A tela:

```text
10 - Ana: 7 gols
```

> **Leia em voz alta:** `ana.Nome` é "da ficha **ana**, o **Nome**".

#### Passo 3 — Outra ficha, o mesmo modelo (5 min)

Crie a `bia`, camisa 4, 3 gols, antes do `Console.WriteLine`. Mostre as duas. A tela:

```text
10 - Ana: 7 gols
4 - Bia: 3 gols
```

Você escreveu a classe de novo? \_\_\_\_\_\_\_\_ Quantos objetos existem agora? \_\_\_\_\_\_\_\_

#### Passo 4 — Gol da Ana! (4 min)

Antes das linhas que mostram, escreva:

```csharp
ana.Gols = ana.Gols + 1;   // gol da Ana
```

**Antes de executar**, responda: os gols da Bia mudam? \_\_\_\_\_\_\_\_\_\_ Execute e confira:

```text
10 - Ana: 8 gols
4 - Bia: 3 gols
```

#### Passo 5 — A ficha em branco (4 min)

No fim, antes da classe, crie uma ficha e mostre **sem preencher**:

```csharp
Jogador caio = new Jogador();
Console.WriteLine($"{caio.Camisa} - {caio.Nome}: {caio.Gols} gols");
```

O que aparece? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Depois de ver, **apague essas duas linhas**.

#### Passo 6 — Um campo novo no modelo (7 min)

O técnico quer a posição de cada jogador.

1. Na classe, escreva um atributo novo: `public string Posicao = "";`
2. Preencha: a Ana é `atacante`, e a Bia é `goleira`.
3. Mostre a posição no fim de cada linha. A tela final:

```text
10 - Ana: 8 gols, atacante
4 - Bia: 3 gols, goleira
```

**Pergunta:** na AT01, um dado novo pedia um vetor novo. Aqui, em quantos lugares do **modelo** você mexeu? \_\_\_\_\_\_\_\_

---

## AT04 — Prática guiada: os personagens do jogo

- **Contextualização:** três amigos montaram um grupo para uma missão. Alguém organizou só os níveis, do maior para o menor, e o programa passou a mostrar tudo trocado.
- **Objetivo:** trocar três vetores por um vetor de fichas.
- **Tempo estimado:** 25 min (Parte A 5, Parte B 13, Parte C 7).
- **Recursos:** o projeto `AT04_PersonagensDoJogo`; Material Teórico, seções 9 e 10; o projeto `Exemplo_TimeDeFichas`.
- **Conhecimentos envolvidos:** 4.3 Classes (PC p. 49); 4.3.4 Atributos; 4.4 Objetos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** AT03.
- **Entregáveis:** o projeto com a classe `Personagem` e um vetor só.
- **Critérios de avaliação:** formativa, sem nota. Cada personagem aparece com o próprio nível.
- **Evidências esperadas:** a tela da Parte C.

#### Parte A — O que está errado? (5 min)

Copie o projeto para `BE\Aula01`, abra e execute. Este é o perfil de cada um, **na tela do jogo**:

| Personagem | Nível | Vida |
|---|---|---|
| Lia | 5 | 80 |
| Theo | 12 | 60 |
| Kai | 9 | 100 |

Quem está com o nível errado no programa? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — Um personagem, uma ficha (13 min)

1. No fim do `Program.cs`, escreva a classe `Personagem`, com `Nome`, `Nivel` e `Vida`.
2. Acima dela, crie os três objetos: `lia`, `theo` e `kai`. Os valores são os da **tabela acima**, e não os dos vetores.
3. Coloque as fichas num vetor só:

```csharp
Personagem[] grupo = { lia, theo, kai };
```

4. No `for`, troque `nomes.Length` por `grupo.Length` e `nomes[i]` por `grupo[i].Nome`. Faça o mesmo com o nível e a vida.
5. **Apague os três vetores antigos.** Se aparecer um erro, ainda há uma linha usando um deles.
6. Execute:

```text
GRUPO DA MISSÃO
Lia: nível 5, vida 80
Theo: nível 12, vida 60
Kai: nível 9, vida 100
```

#### Parte C — Quem pode ir? (7 min)

A missão pede **nível 9 ou mais**. Conte quantos podem ir, com um contador e um `if` dentro do mesmo `for`, e mostre no fim:

```text
Prontos para a missão: 2
```

O seu `if`: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Pergunta:** se alguém organizar o vetor `grupo` pelo nível, o nome acompanha? Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

<div style="break-before: page"></div>

## AT05 — Desafio da SA1: o cadastro da oficina

- **Contextualização:** a oficina da Metalúrgica Horizonte (fictícia) controla as prensas numa planilha. Na semana passada, alguém organizou só a coluna dos limites, e o programa antigo copiou os valores. A PRENSA-08 chegou a 90 °C, e ninguém estranhou. O supervisor pediu um cadastro em que os dados de cada máquina **andem juntos**.
- **Objetivo:** achar o defeito da planilha e refazer o cadastro com uma classe `Maquina` e três objetos.
- **Tempo estimado:** 65 min (Parte A 15, Parte B 10, Parte C 16, Parte D 10, Parte E 7, Parte F 7).
- **Recursos:** `Planilha_da_Oficina.xlsx`; as placas das máquinas (abaixo); o projeto `SA1_CadastroDaOficina`; Visual Studio; Terminal; Material Teórico, seções 6 a 15; Guia do Git, seções 19 e 20.
- **Conhecimentos envolvidos:** 4 Programação orientada a objetos; 4.3 Classes (PC p. 49); 4.3.4 Atributos; 4.4 Objetos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48); BE-CS02 — Demonstrar pensamento analítico (PC p. 49).
- **Requisitos:** AT03 e AT04.
- **Entregáveis:** as tabelas da Parte A; o projeto `BE\SA1_CadastroDaOficina`, com a classe `Maquina` e dois commits.
- **Critérios de avaliação:** formativa, sem nota. Lista V1 a V6, no fim da atividade.
- **Evidências esperadas:** a tela final; o código; o `git log --oneline` e o `git status`.

#### A tela esperada no fim (execução real)

```text
CADASTRO DA OFICINA
Máquina      Limite    Ano   Status
PRENSA-02     80 °C   2015   Operando
PRENSA-05     95 °C   2019   Em manutenção
PRENSA-08     70 °C   2012   Operando
Em manutenção: 1
```

> **Uma parte de cada vez.** Execute no fim de cada parte. Só passe para a próxima quando a atual funcionar.

#### Parte A — O defeito da planilha (15 min)

Estas são as placas presas nas máquinas. **A placa é do fabricante: ela está certa.**

<img src="img/placas_das_maquinas.png" alt="Placas das três prensas: PRENSA-02 com limite de 80 graus e ano 2015, PRENSA-05 com 95 graus e 2019, PRENSA-08 com 70 graus e 2012" width="620">

1. Abra a `Planilha_da_Oficina.xlsx`, aba **Maquinas**, e compare:

| Máquina | Limite na planilha | Limite na placa | Certo ou errado? |
|---|---|---|---|
| PRENSA-02 | \_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| PRENSA-05 | | | |
| PRENSA-08 | | | |

2. A PRENSA-08 chegou a **90 °C**. Pela planilha, estava tudo bem? \_\_\_\_\_\_\_\_\_\_ E pela placa? \_\_\_\_\_\_\_\_\_\_
3. Explique em uma frase o que aconteceu com a planilha: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Abra a aba **Ordens**. **De quem é este dado?** Marque um X e diga por quê:

| Dado | Da máquina | Da ordem de serviço | Por quê? |
|---|---|---|---|
| Limite de temperatura | | | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Ano de fabricação | | | |
| Serviço ("Trocar a correia do motor") | | | |
| Técnico que fez | | | |
| Status "Operando" ou "Em manutenção" | | | |
| Status "Aberta" ou "Concluída" | | | |

> Hoje você faz só a **máquina**. A ordem de serviço vira uma classe na Aula 4.

#### Parte B — O programa antigo e o primeiro commit (10 min)

1. Copie a pasta `SA1_CadastroDaOficina` para dentro de `BE`. Abra o projeto e execute. A tela tem os mesmos limites errados da planilha.
2. Abra o Terminal **na pasta** `BE\SA1_CadastroDaOficina`, a que tem o `Program.cs`.
3. Digite, um por vez, com o **seu** nome e o **seu** e-mail:

```powershell
git init
dotnet new gitignore
git config user.name "Ana Souza"
git config user.email "ana.souza@example.com"
git add .
git commit -m "Programa antigo da oficina: um vetor para cada coluna"
```

4. `git status` mostra `working tree clean`? \_\_\_\_\_\_\_\_\_\_

#### Parte C — A ficha da máquina (16 min)

1. No fim do `Program.cs`, escreva a classe `Maquina`, com três atributos:

| Atributo | Tipo |
|---|---|
| `Nome` | \_\_\_\_\_\_\_\_\_\_\_\_ |
| `LimiteDeTemperatura` | \_\_\_\_\_\_\_\_\_\_\_\_ |
| `Status` | \_\_\_\_\_\_\_\_\_\_\_\_ |

2. Logo depois dos comentários do começo, crie os três objetos: `prensa02`, `prensa05` e `prensa08`. **O limite vem da placa.** O status vem da planilha.
3. Teste antes de mexer na tabela. Escreva, depois dos objetos, três linhas que mostram só os limites, e execute:

```text
80
95
70
```

4. Deu certo? Apague essas três linhas de teste.

#### Parte D — Um vetor só (10 min)

1. Coloque as três fichas num vetor chamado `maquinas`.
2. No `for`, troque os três vetores pelos atributos de `maquinas[i]`. O alinhamento continua: onde havia `{nomes[i],-10}`, agora há `{maquinas[i].Nome,-10}`.
3. **Apague os vetores** `nomes`, `limites` e `status`.
4. Execute:

```text
CADASTRO DA OFICINA
Máquina      Limite   Status
PRENSA-02     80 °C   Operando
PRENSA-05     95 °C   Em manutenção
PRENSA-08     70 °C   Operando
```

#### Parte E — O supervisor pediu mais (7 min)

1. O **ano de fabricação** também precisa aparecer. Mexa no modelo, nas fichas e na tabela. O título novo é `Máquina      Limite    Ano   Status`, e o ano usa `{maquinas[i].Ano,7}`.
2. Conte quantas máquinas estão com o status `"Em manutenção"` e mostre no fim.
3. Compare com a tela esperada, no começo da AT05.

#### Parte F — Commit e conferência (7 min)

```powershell
git status
git add .
git commit -m "Cadastro com a classe Maquina e três objetos"
git log --oneline
git status
```

Quando travar, tente nesta ordem: **ler a mensagem**, **procurar no material ou no guia**, **perguntar a um colega**, **chamar o docente**.

#### Registro de decisões (anote pelo menos uma)

| A dúvida | O que decidi | Por quê |
|---|---|---|
| | | |
| | | |

#### Confira antes de chamar o docente

| Item | Descrição | Sim | Ainda não |
|---|---|---|---|
| V1 | Achei os três limites errados e preenchi a tabela "De quem é este dado?", com o porquê. | | |
| V2 | A classe `Maquina` tem os atributos pedidos, e os limites são os das placas: 80, 95 e 70. | | |
| V3 | O programa não tem mais os vetores `nomes`, `limites` e `status`. Há três `new Maquina()` e um vetor só. | | |
| V4 | A tela é igual à esperada. | | |
| V5 | Sei explicar a diferença entre a classe e o objeto, e em que lugar entra um dado novo. | | |
| V6 | O `git log --oneline` mostra dois commits, e o `git status` mostra `working tree clean`. | | |

---

## AT06 — Complementar: duas variáveis, uma ficha só

- **Contextualização:** a Ana se machucou, e a Eva vai jogar no lugar dela. Alguém quis aproveitar a ficha da Ana como cópia e depois trocar o nome.
- **Objetivo:** descobrir o que acontece quando uma variável recebe o objeto de outra.
- **Tempo estimado:** 15 min.
- **Recursos:** o projeto `AT06_DuasVariaveis`; papel; Material Teórico, seção 6.
- **Conhecimentos envolvidos:** 4.4 Objetos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** a AT05 terminada, conferida e com o commit gravado.
- **Entregáveis:** as respostas e o programa corrigido.
- **Critérios de avaliação:** formativa, sem nota. O aluno explica por que as duas linhas saíram iguais.
- **Evidências esperadas:** o desenho e a tela corrigida.

1. Leia o programa **sem executar**. O que você acha que vai aparecer?

    \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

2. Execute. O que apareceu? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Com número é diferente. Num projeto de teste, ou no papel, veja: `int a = 7; int b = a; b = 0;`. Quanto vale `a` no fim? \_\_\_\_\_\_\_\_ E `b`? \_\_\_\_\_\_\_\_
4. **Desenhe** as duas variáveis, `ana` e `reserva`, e a ficha ou as fichas que existem. Quantas vezes a palavra `new` aparece no programa? \_\_\_\_\_\_\_\_

<div style="height: 90px"></div>

5. Corrija o programa para que a Ana continue com os 7 gols:

```text
Ana: 7 gols
Eva: 0 gols
```

6. Complete: só nasce uma ficha nova quando aparece a palavra \_\_\_\_\_\_\_\_\_\_\_\_.

---

<div style="break-before: page"></div>

## AT07 — Apoio: roteiro da AT05 com as telas esperadas

- **Contextualização:** se você travou na AT05, siga este roteiro com o docente. As telas são de uma execução real.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 65 min, no lugar do enunciado da AT05. As tabelas da Parte A e a lista de conferência são as mesmas.
- **Recursos:** as telas abaixo; o projeto `Exemplo_TimeDeFichas`, aberto ao lado.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (V1 a V6).
- **Evidências esperadas:** as mesmas da AT05.

**Passo 1 — A planilha e as placas.** Faça a Parte A da AT05 com o docente. Comece pela tabela dos limites: uma linha de cada vez, a planilha e depois a placa.

**Passo 2 — O programa antigo.** Faça a Parte B da AT05. Quando o primeiro commit termina, a resposta é parecida com esta (o código do commit é diferente em cada computador):

```text
[master (root-commit) abb08ea] Programa antigo da oficina: um vetor para cada coluna
 3 files changed, 508 insertions(+)
```

> Se o Visual Studio salvou um arquivo de solução na pasta, aparecem **4** arquivos. Também está certo.

#### Passo 3 — O modelo

No **fim** do arquivo, depois da última chave, complete o que falta:

```csharp
class Maquina
{
    public string Nome = "";
    public int ____________;      // em °C
    public string ____________ = "";
}
```

#### Passo 4 — As três fichas

Logo depois dos comentários do começo. A primeira está quase pronta:

```csharp
Maquina prensa02 = new Maquina();
prensa02.Nome = "PRENSA-02";
prensa02.LimiteDeTemperatura = ____;      // olhe a placa
prensa02.Status = "Operando";
```

Copie as quatro linhas e faça a `prensa05` e a `prensa08`. **Cuidado:** troque o nome da variável nas quatro linhas. Depois teste:

```csharp
Console.WriteLine(prensa02.LimiteDeTemperatura);
Console.WriteLine(prensa05.LimiteDeTemperatura);
Console.WriteLine(prensa08.LimiteDeTemperatura);
```

Precisa aparecer `80`, `95` e `70`. Apague o teste.

#### Passo 5 — Um vetor só

O vetor vem depois das fichas:

```csharp
Maquina[] maquinas = { prensa02, prensa05, prensa08 };
```

Agora troque dentro do `for`, uma coisa por vez, e execute depois de cada troca:

| Estava | Fica |
|---|---|
| `nomes.Length` | `maquinas.Length` |
| `nomes[i],-10` | `maquinas[i].Nome,-10` |
| `limites[i],6` | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| `status[i]` | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |

Apague os três vetores antigos. A tela é a da Parte D da AT05.

#### Passo 6 — O ano e o contador

1. Na classe: `public int Ano;`
2. Em cada ficha, uma linha. Exemplo: `prensa02.Ano = 2015;`
3. Na tabela, depois do `°C`: `{maquinas[i].Ano,7}`. O título novo é `Máquina      Limite    Ano   Status`.
4. O contador é igual ao da AT04. A pergunta do `if` muda: `maquinas[i].Status == "Em manutenção"`. Escreva igual ao que está na ficha, com o acento.

Compare com a tela esperada no começo da AT05. Depois faça a **Parte F**: o segundo commit.

---

<div style="break-before: page"></div>

## Semáforo da aula

Nome: ______________________________

Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei explicar por que os dados de uma pessoa ou de uma máquina precisam andar juntos. | | | |
| 2. Sei escrever uma classe com atributos. | | | |
| 3. Sei criar um objeto com `new` e preencher os dados dele. | | | |
| 4. Sei percorrer um vetor de objetos com o `for`. | | | |
| 5. Meu cadastro da oficina usa a classe `Maquina`, com o commit gravado. | | | |
