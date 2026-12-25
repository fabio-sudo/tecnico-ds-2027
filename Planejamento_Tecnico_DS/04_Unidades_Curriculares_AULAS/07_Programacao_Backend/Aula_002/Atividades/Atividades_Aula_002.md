# Aula 2 — Caderno de atividades

**Programação Back-End (BE) · SA1 — Da planilha ao objeto: o cadastro da oficina**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `BE\Aula02` e salve nela os treinos de hoje. O projeto da oficina continua em `BE\SA1_CadastroDaOficina`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Retomada: o método longe da ficha | Individual, no papel e depois na tela | 15 min | E2 |
| AT02 | Dinâmica: a ficha que responde | Em grupos de quatro, com as fichas e as chamadas | 15 min | E3 |
| AT03 | Prática guiada: a ficha que sabe fazer | Individual, no Visual Studio, junto com o docente | 30 min | E4 |
| AT04 | Prática guiada: a batalha do castelo | Individual, no Visual Studio, junto com o docente | 28 min | E5 |
| AT05 | **Desafio da SA1:** a máquina que sabe fazer | Individual, no Visual Studio e no Terminal | 64 min | E6 |
| AT06 | Complementar: a máquina que ninguém mediu | Individual, no Visual Studio | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com as telas esperadas | Individual, com o docente | 64 min | No lugar do enunciado da AT05, por indicação do docente |

**Arquivos prontos** (entregues pelo docente, na pasta `Codigo_Fonte`):

- `Exemplo_MarcarGol`, `Exemplo_FazOuResponde`, `Exemplo_Construtor`, `Exemplo_TimeQueSabeFazer` e `Exemplo_GuardarOuCalcular`: exemplos do Material Teórico;
- `AT01_MetodoLongeDaFicha`, `AT03_FichaQueSabeFazer`, `AT04_BatalhaDoCastelo` e `AT06_MaquinaQueNinguemMediu`: os pontos de partida dos treinos;
- as fichas e as chamadas da AT02, em papel.

A AT05 continua o **seu** projeto da Aula 1. Se ele não está pronto, peça ao docente o ponto de partida.

Guias das ferramentas (os mesmos de Lógica, na pasta `01_Logica_de_Programacao/Ferramentas`):

- Visual Studio: seções 7 (executar), 9 (ler um erro) e 10 (abrir um projeto pronto);
- Git: seção 20 (o commit que fecha uma etapa).

---

## AT01 — Retomada: o método longe da ficha

- **Contextualização:** em Lógica você aprendeu a escrever métodos. Na Aula 1, aprendeu a guardar os dados numa ficha. Este programa usa os dois, mas cada um no seu canto. **Não vale nota:** serve para ver o que ficou.
- **Objetivo:** ler um programa com uma classe e um método e dizer o que ele mostra.
- **Tempo estimado:** 15 min (papel 9, conferência na tela 6).
- **Recursos:** este caderno. Depois, o projeto `AT01_MetodoLongeDaFicha` no Visual Studio.
- **Conhecimentos envolvidos:** retomada da Aula 1 (4.3.4 Atributos e 4.4 Objetos, PC p. 50) e dos métodos de Lógica.
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** Aula 1 de Back-End; Lógica, Aula 14.
- **Entregáveis:** as seis respostas.
- **Critérios de avaliação:** diagnóstica, sem nota (MSEP p. 125).
- **Evidências esperadas:** a folha respondida antes de executar, com as correções depois.

<div style="break-before: page"></div>

Leia o programa **sem executar**:

```csharp
Jogador ana = new Jogador();
ana.Nome = "Ana";
ana.Camisa = 10;
ana.Gols = 7;

Jogador bia = new Jogador();
bia.Nome = "Bia";
bia.Camisa = 4;
bia.Gols = 3;

ana.Gols = SomarGol(ana.Gols);
ana.Gols = SomarGol(ana.Gols);
bia.Gols = SomarGol(bia.Gols);

Console.WriteLine($"{ana.Camisa} - {ana.Nome}: {ana.Gols} gols");
Console.WriteLine($"{bia.Camisa} - {bia.Nome}: {bia.Gols} gols");

int SomarGol(int gols)
{
    return gols + 1;
}

class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;
}
```

1. Qual é a **classe**? \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Quais são os **objetos**? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. O método `SomarGol` recebe o quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Devolve o quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Quantos gols a Ana tem no fim? \_\_\_\_\_\_\_\_ E a Bia? \_\_\_\_\_\_\_\_
4. Alguém copiou a linha e se enganou: `bia.Gols = SomarGol(ana.Gols);`. Com quantos gols a Bia fica? \_\_\_\_\_\_\_\_
5. O programa avisa que há um engano? \_\_\_\_\_\_\_\_\_\_\_\_
6. O método sabe **de quem** é o gol? Explique em uma frase: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Conferência (6 min).** Abra o projeto, execute e corrija a sua folha com outra cor. Depois troque a terceira chamada pela linha da pergunta 4 e execute de novo.

---

<div style="break-before: page"></div>

## AT02 — Dinâmica: a ficha que responde

- **Contextualização:** hoje a ficha ganha uma segunda parte: o que ela **sabe fazer**. Cada um de vocês é um objeto.
- **Objetivo:** descobrir quem trabalha em cada chamada e se a ficha **faz** ou **responde**.
- **Tempo estimado:** 15 min (combinar 2, chamadas 9, conversa 4).
- **Recursos:** as quatro fichas e as dez chamadas do grupo; lápis e borracha.
- **Conhecimentos envolvidos:** 4.3.5 Métodos; 4.4 Objetos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** AT01.
- **Entregáveis:** a tabela do grupo e as fichas atualizadas.
- **Critérios de avaliação:** formativa, sem nota. O grupo diz quem trabalha em cada chamada e acha as três que não funcionam.
- **Evidências esperadas:** a tabela preenchida.

**Regras**

1. Cada um segura uma ficha: `ana`, `bia`, `caio` ou `duda`. **Você só se mexe quando chamarem o seu nome.** Em trio, alguém segura duas.
2. As chamadas ficam empilhadas, com a 1 em cima. Virem uma por vez e leiam em voz alta.
3. O que a ficha sabe fazer:

| A chamada | O que você faz |
|---|---|
| `MarcarGol()` | Some 1 nos gols da **sua** ficha. **Em silêncio** |
| `TrocarCamisa(9)` | Escreva o número que veio nos parênteses na camisa da **sua** ficha. **Em silêncio** |
| `Apresentar()` | Fale em voz alta: camisa, nome e gols. **Não mude nada** |

4. **Três chamadas não funcionam.** Quando acharem uma, escrevam o que falta nela.

| Nº | Quem trabalha? | Faz ou responde? | O que mudou, o que foi dito ou o que falta |
|---|---|---|---|
| 1 | \_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |
| 7 | | | |
| 8 | | | |
| 9 | | | |
| 10 | | | |

**No fim, como ficou cada ficha?**

| | ana | bia | caio | duda |
|---|---|---|---|---|
| Camisa | \_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_ |
| Gols | | | | |

**Para fechar**

- Quem trabalha é quem está \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ do ponto.
- Por que `TrocarCamisa` precisa de um número nos parênteses, e `MarcarGol` não? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

<div style="break-before: page"></div>

## AT03 — Prática guiada: a ficha que sabe fazer

- **Contextualização:** as fichas da dinâmica vão para o código. O projeto já tem a `ana` e a `bia`, só com dados.
- **Objetivo:** escrever métodos dentro da classe e chamar cada um pelo objeto.
- **Tempo estimado:** 30 min.
- **Recursos:** o projeto `AT03_FichaQueSabeFazer`; Material Teórico, seções 2 a 6.
- **Conhecimentos envolvidos:** 4.3 Classes (PC p. 49); 4.3.5 Métodos; 4.4 Objetos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (PC p. 48).
- **Requisitos:** AT02.
- **Entregáveis:** o projeto em `BE\Aula02`, com três métodos na classe `Jogador`.
- **Critérios de avaliação:** formativa, sem nota. O programa executa em cada passo, com a tela esperada.
- **Evidências esperadas:** a tela do passo 5.

Copie o projeto para `BE\Aula02`, abra e execute. Aparece `10 - Ana: 8 gols` e `4 - Bia: 3 gols`.

#### Passo 1 — O primeiro método (7 min)

1. Dentro da classe, depois dos atributos e **antes da última chave**, escreva:

```csharp
    public void MarcarGol()
    {
        Gols = Gols + 1;
    }
```

2. No programa, troque a linha `ana.Gols = ana.Gols + 1;   // gol da Ana` por esta:

```csharp
ana.MarcarGol();
```

3. Execute. A tela é **a mesma**. O que mudou foi quem faz a conta.

> **Leia em voz alta:** "ficha **ana**, marque um gol".

#### Passo 2 — Quem está antes do ponto (5 min)

Chame de novo: mais **um** gol da Ana e **um** da Bia. **Antes de executar**, escreva: Ana \_\_\_\_\_\_\_\_ gols, Bia \_\_\_\_\_\_\_\_ gols.

```text
10 - Ana: 9 gols
4 - Bia: 4 gols
```

Quantas vezes você escreveu o método? \_\_\_\_\_\_\_\_ Quantas vezes você chamou? \_\_\_\_\_\_\_\_

#### Passo 3 — A ficha se apresenta (8 min)

1. As duas linhas que mostram os jogadores são quase iguais. Escreva, dentro da classe, depois do `MarcarGol`:

```csharp
    public string Apresentar()
    {
        return $"{Camisa} - {Nome}: {Gols} gols";
    }
```

2. No programa, troque as duas linhas por:

```csharp
Console.WriteLine(ana.Apresentar());
Console.WriteLine(bia.Apresentar());
```

3. Execute. A tela é a mesma do passo 2.

**Pergunta:** por que este método tem `string` no lugar de `void`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Passo 4 — Um método que recebe (6 min)

A Bia vai jogar com a camisa 7. Escreva, dentro da classe, o método `TrocarCamisa`:

```csharp
    public void TrocarCamisa(int nova)
    {
        Camisa = nova;
    }
```

Agora chame o método para a Bia, antes das linhas que mostram. Escreva a chamada aqui: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

```text
10 - Ana: 9 gols
7 - Bia: 4 gols
```

#### Passo 5 — Um lugar só para mudar (4 min)

O técnico quer outro formato. Mude **só** a linha do `return`, dentro do `Apresentar`:

```csharp
        return $"{Nome} (camisa {Camisa}): {Gols} gols";
```

```text
Ana (camisa 10): 9 gols
Bia (camisa 7): 4 gols
```

Em quantos lugares você mexeu? \_\_\_\_\_\_\_\_ Quantas linhas da tela mudaram? \_\_\_\_\_\_\_\_

---

## AT04 — Prática guiada: a batalha do castelo

- **Contextualização:** o grupo da missão chegou ao castelo. Mas o Kai entrou na batalha **sem vida**, e ninguém percebeu.
- **Objetivo:** escrever um construtor, para a ficha nascer completa, e dois métodos do personagem.
- **Tempo estimado:** 28 min (Parte A 5, Parte B 12, Parte C 11).
- **Recursos:** o projeto `AT04_BatalhaDoCastelo`; Material Teórico, seções 7 a 10.
- **Conhecimentos envolvidos:** 4.3 Classes (PC p. 49); 4.3.5 Métodos; 4.4 Objetos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (PC p. 48).
- **Requisitos:** AT03.
- **Entregáveis:** o projeto com o construtor, `ReceberDano` e `CalcularSituacao`.
- **Critérios de avaliação:** formativa, sem nota. Nenhum personagem nasce sem vida, e a vida não fica negativa.
- **Evidências esperadas:** a tela da Parte C.

#### Parte A — O que faltou? (5 min)

Copie o projeto para `BE\Aula02`, abra e execute. Na tela do jogo, os três têm: Lia, nível 5, vida 80; Theo, nível 12, vida 60; Kai, nível 9, vida **100**.

1. O que aparece na vida do Kai? \_\_\_\_\_\_\_\_
2. Que linha falta no programa? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. O Visual Studio avisou? \_\_\_\_\_\_\_\_ Com três personagens dá para achar. E com trezentos? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — A ficha nasce completa (12 min)

1. Dentro da classe, depois dos atributos, escreva o **construtor**:

```csharp
    public Personagem(string nome, int nivel, int vida)
    {
        Nome = nome;
        Nivel = nivel;
        Vida = vida;
    }
```

2. O programa ficou cheio de erros. É esperado: agora a ficha **não aceita** nascer em branco.
3. Apague as linhas que criam e preenchem os três personagens. No lugar, escreva a `lia`:

```csharp
Personagem lia = new Personagem("Lia", 5, 80);
```

4. Faça o `theo`. Depois faça o `kai` **esquecendo a vida, de propósito**: `new Personagem("Kai", 9)`.
5. Leia o erro. Que palavra da mensagem diz o que faltou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. Complete o Kai e execute:

```text
GRUPO DA MISSÃO
Lia: nível 5, vida 80
Theo: nível 12, vida 60
Kai: nível 9, vida 100
```

#### Parte C — A batalha (11 min)

1. Escreva o método `ReceberDano`. Ele recebe o dano e tira da vida. **A vida não pode ficar negativa:**

```csharp
    public void ReceberDano(int dano)
    {
        Vida = Vida - dano;

        if (Vida < 0)
        {
            Vida = 0;
        }
    }
```

2. Antes do vetor, chame: a Lia recebe **30** de dano, e o Theo recebe **80**.
3. Agora é com você: escreva `CalcularSituacao`. Ele **responde** `"em combate"`, se a vida é maior que 0, e `"fora de combate"`, se não é. Que palavra fica no lugar de `void`? \_\_\_\_\_\_\_\_\_\_\_\_
4. No `for`, mostre a situação no fim da linha, com `grupo[i].CalcularSituacao()`:

```text
GRUPO DA MISSÃO
Lia: nível 5, vida 50, em combate
Theo: nível 12, vida 0, fora de combate
Kai: nível 9, vida 100, em combate
```

---

<div style="break-before: page"></div>

## AT05 — Desafio da SA1: a máquina que sabe fazer

- **Contextualização:** na Aula 1, cada prensa ganhou a sua ficha. O supervisor gostou, mas reclamou: "qualquer linha do programa muda o status. Um dia alguém escreveu *Em manutencao*, sem o ç e o til, e a contagem deu zero". Ele quer que **a própria máquina** registre a leitura, diga a situação e mude o status.
- **Objetivo:** dar à classe `Maquina` um construtor e os métodos pedidos.
- **Tempo estimado:** 64 min (Parte A 8, Parte B 16, Parte C 17, Parte D 13, Parte E 10).
- **Recursos:** o seu projeto `BE\SA1_CadastroDaOficina`; Visual Studio; Terminal; Material Teórico, seções 5 a 12; o projeto `Exemplo_TimeQueSabeFazer`; Guia do Git, seção 20.
- **Conhecimentos envolvidos:** 4.3 Classes (PC p. 49); 4.3.5 Métodos; 4.4 Objetos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (PC p. 48).
- **Requisitos:** AT03 e AT04; o projeto da Aula 1 funcionando.
- **Entregáveis:** a tabela da Parte A; o projeto com o construtor, os quatro métodos e dois commits novos.
- **Critérios de avaliação:** formativa, sem nota. Lista V1 a V6, no fim da atividade.
- **Evidências esperadas:** a tela final; o código; o `git log --oneline` e o `git status`.

#### A tela esperada no fim (execução real)

```text
CADASTRO DA OFICINA
Máquina      Limite    Ano   Leitura   Situação           Status
PRENSA-02     80 °C   2015     76 °C   Dentro do limite   Operando
PRENSA-05     95 °C   2019     31 °C   Dentro do limite   Operando
PRENSA-08     70 °C   2012     90 °C   ACIMA DO LIMITE    Em manutenção
Em manutenção: 1
```

> **Uma parte de cada vez.** Execute no fim de cada parte. Só passe para a próxima quando a atual funcionar.

#### Parte A — Os pedidos do supervisor (8 min, no papel)

<img src="img/ficha_da_maquina.png" alt="A ficha da máquina em duas partes: os dados Nome, Limite, Ano, Status e Última leitura; e o que ela sabe fazer: RegistrarLeitura, CalcularSituacao, EnviarParaManutencao e um nome em branco" width="600">

| O pedido | O nome do método | Faz ou responde? | O que entra nos parênteses? | `void` ou que tipo? |
|---|---|---|---|---|
| "O sensor mediu. Guarde a temperatura." | `RegistrarLeitura` | \_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_ |
| "Você está dentro do seu limite?" | `CalcularSituacao` | | | |
| "Você vai para a oficina." | `EnviarParaManutencao` | | | |
| "O conserto terminou. Pode trabalhar." | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | | | |

**Pense:** por que `CalcularSituacao` não precisa receber o limite? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — Nenhuma ficha nasce em branco (16 min)

1. O que a máquina precisa para nascer? **Nome, limite e ano.** Escreva o construtor da classe `Maquina`, com `string nome`, `int limite` e `int ano`.
2. O status não entra nos parênteses: toda máquina nova começa trabalhando. Escreva, dentro do construtor: `Status = "Operando";`
3. Troque as cinco linhas de cada prensa por **uma**, com os valores das placas: PRENSA-02, 80, 2015; PRENSA-05, 95, 2019; PRENSA-08, 70, 2012.
4. A PRENSA-05 está em manutenção. Por enquanto, logo depois das três fichas, deixe a linha antiga: `prensa05.Status = "Em manutenção";`
5. Execute. **A tela precisa ser igual à da Aula 1:** você melhorou o código sem mudar o resultado.

```text
CADASTRO DA OFICINA
Máquina      Limite    Ano   Status
PRENSA-02     80 °C   2015   Operando
PRENSA-05     95 °C   2019   Em manutenção
PRENSA-08     70 °C   2012   Operando
Em manutenção: 1
```

6. Grave o primeiro commit de hoje:

```powershell
git add .
git commit -m "Construtor da classe Maquina: nenhuma ficha nasce em branco"
```

#### Parte C — A leitura e a situação (17 min)

1. Um atributo novo: `UltimaLeitura`, número inteiro, em °C.
2. O método `RegistrarLeitura`, que recebe `int temperatura` e guarda em `UltimaLeitura`.
3. O método `CalcularSituacao`, que **responde** `"ACIMA DO LIMITE"`, quando a última leitura **passa** do limite, e `"Dentro do limite"`, quando não passa.
4. **Teste antes de mexer na tabela.** Registre 79, 80 e 81 na PRENSA-02 e mostre a situação depois de cada uma:

```text
79: Dentro do limite
80: Dentro do limite
81: ACIMA DO LIMITE
```

5. Deu certo? Apague o teste. Depois das três fichas, registre as leituras de hoje: PRENSA-02, **76**; PRENSA-05, **31**; PRENSA-08, **90**.
6. Mostre na tabela, depois do ano, a leitura e a situação:
    - o título novo é `Máquina      Limite    Ano   Leitura   Situação           Status`;
    - depois de `{maquinas[i].Ano,7}`, escreva `{maquinas[i].UltimaLeitura,7} °C   {maquinas[i].CalcularSituacao(),-16}`.

```text
CADASTRO DA OFICINA
Máquina      Limite    Ano   Leitura   Situação           Status
PRENSA-02     80 °C   2015     76 °C   Dentro do limite   Operando
PRENSA-05     95 °C   2019     31 °C   Dentro do limite   Em manutenção
PRENSA-08     70 °C   2012     90 °C   ACIMA DO LIMITE    Operando
Em manutenção: 1
```

#### Parte D — A máquina muda o próprio status (13 min)

1. Escreva o método `EnviarParaManutencao` e o método que você batizou na Parte A.
2. Troque a linha `prensa05.Status = "Em manutenção";` por `prensa05.EnviarParaManutencao();`.
3. **As notícias do dia**, depois das leituras. Escreva uma chamada para cada uma:
    - a PRENSA-08 passou do limite e **foi para a oficina**;
    - o conserto da PRENSA-05 terminou, e ela **voltou a operar**.
4. Procure `.Status =` no programa, fora da classe. **Não pode sobrar nenhum.**
5. Execute e compare com a tela esperada, no começo da AT05.

#### Parte E — Commit e conferência (10 min)

```powershell
git status
git add .
git commit -m "Maquina registra leitura, calcula a situação e muda o status"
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
| V1 | Preenchi a tabela da Parte A e sei dizer por que a situação não recebe o limite. | | |
| V2 | A classe `Maquina` tem um construtor, e cada prensa nasce em **uma** linha, com os três dados. | | |
| V3 | Os quatro métodos estão dentro da classe. Fora dela, nenhuma linha muda o `Status`. | | |
| V4 | O teste deu 79 dentro, 80 dentro e 81 acima, e a tela é igual à esperada. | | |
| V5 | Sei explicar a diferença entre o método que faz e o que responde, com um exemplo do meu programa. | | |
| V6 | O `git log --oneline` mostra os dois commits de hoje, e o `git status` mostra `working tree clean`. | | |

---

<div style="break-before: page"></div>

## AT06 — Complementar: a máquina que ninguém mediu

- **Contextualização:** a PRENSA-11 chegou hoje. Ninguém mediu a temperatura dela, mas o programa diz que está tudo bem.
- **Objetivo:** fazer a máquina dizer quando ainda não tem leitura.
- **Tempo estimado:** 15 min.
- **Recursos:** o projeto `AT06_MaquinaQueNinguemMediu`; Material Teórico, seções 5 e 11.
- **Conhecimentos envolvidos:** 4.3.5 Métodos; 4.4 Objetos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** a AT05 terminada, conferida e com o commit gravado.
- **Entregáveis:** o programa corrigido e as respostas.
- **Critérios de avaliação:** formativa, sem nota. A máquina sem leitura não aparece como "Dentro do limite".
- **Evidências esperadas:** a tela corrigida.

1. Execute o projeto. O que aparece para a PRENSA-11? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Por que isso é perigoso? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. A máquina precisa saber **quantas leituras** já recebeu. Crie o atributo `QuantidadeDeLeituras`. Em qual método você soma 1? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. No `CalcularSituacao`, antes das outras perguntas, responda `"Sem leitura"` quando a quantidade for 0. Use `if`, `else if` e `else`.

```text
PRENSA-02: 76 °C, Dentro do limite
PRENSA-11: 0 °C, Sem leitura
```

5. Você precisou mudar alguma linha do programa, fora da classe? \_\_\_\_\_\_\_\_\_\_\_\_

---

<div style="break-before: page"></div>

## AT07 — Apoio: roteiro da AT05 com as telas esperadas

- **Contextualização:** se você travou na AT05, siga este roteiro com o docente. As telas são de uma execução real.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 64 min, no lugar do enunciado da AT05. A tabela da Parte A, as telas e a lista de conferência são as mesmas.
- **Recursos:** a AT05, para as telas; o projeto `Exemplo_TimeQueSabeFazer`, aberto ao lado.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (V1 a V6).
- **Evidências esperadas:** as mesmas da AT05.

**Passo 1 — Os pedidos.** Faça a Parte A da AT05 com o docente. Em cada pedido, pergunte: "a máquina muda alguma coisa nela ou me dá uma resposta?".

#### Passo 2 — O construtor

Dentro da classe `Maquina`, depois dos atributos, complete:

```csharp
    public Maquina(string nome, int limite, int ano)
    {
        Nome = nome;
        LimiteDeTemperatura = ________;
        Ano = ________;
        Status = "Operando";
    }
```

Agora as fichas. Apague as cinco linhas de cada prensa e escreva:

```csharp
Maquina prensa02 = new Maquina("PRENSA-02", 80, 2015);
Maquina prensa05 = new Maquina("PRENSA-05", ____, ____);
Maquina prensa08 = new Maquina("PRENSA-08", ____, ____);
prensa05.Status = "Em manutenção";
```

Execute. A tela é a da Parte B da AT05. Grave o commit da Parte B.

#### Passo 3 — A leitura

Um atributo e um método:

```csharp
    public int UltimaLeitura;         // em °C
```

```csharp
    public void RegistrarLeitura(int temperatura)
    {
        UltimaLeitura = ____________;
    }
```

#### Passo 4 — A situação

Este método **responde**. Olhe o `CalcularSituacao` da AT04 e complete:

```csharp
    public string CalcularSituacao()
    {
        if (UltimaLeitura ____ LimiteDeTemperatura)
        {
            return "ACIMA DO LIMITE";
        }
        else
        {
            return "________________";
        }
    }
```

Teste com estas linhas, logo depois das fichas:

```csharp
prensa02.RegistrarLeitura(80);
Console.WriteLine(prensa02.CalcularSituacao());
```

Com 80 aparece `Dentro do limite`. Troque o 80 por 81: aparece `ACIMA DO LIMITE`. Apague as duas linhas de teste.

#### Passo 5 — A tabela

1. Registre as três leituras: 76, 31 e 90.
2. Troque o título e a linha do `for`. Faça uma troca por vez e execute:

| Estava | Fica |
|---|---|
| `Ano   Status` | `Ano   Leitura   Situação           Status` |
| `{maquinas[i].Ano,7}` | `{maquinas[i].Ano,7}{maquinas[i].UltimaLeitura,7} °C` |
| `   {maquinas[i].Status}` | `   {maquinas[i].CalcularSituacao(),-16}   {maquinas[i].Status}` |

A tela é a da Parte C da AT05.

#### Passo 6 — O status

Dois métodos, um para cada pedido. O primeiro está quase pronto:

```csharp
    public void EnviarParaManutencao()
    {
        Status = "________________";
    }
```

O segundo é igual, com outro nome e com `"Operando"`. Depois:

```csharp
prensa08.EnviarParaManutencao();
prensa05.____________();
```

Troque também a linha `prensa05.Status = "Em manutenção";` por uma chamada. Compare com a tela esperada no começo da AT05 e faça a **Parte E**.

---

<div style="break-before: page"></div>

## Semáforo da aula

Nome: ______________________________

Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei dizer quem trabalha numa chamada como `bia.MarcarGol();`. | | | |
| 2. Sei a diferença entre o método que faz e o que responde. | | | |
| 3. Sei escrever um método dentro da classe. | | | |
| 4. Sei escrever um construtor e criar o objeto com todos os dados. | | | |
| 5. Minha `Maquina` registra a leitura, calcula a situação e muda o status, com os commits gravados. | | | |
