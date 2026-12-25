# Aula 3 — Caderno de atividades

**Programação Back-End (BE) · SA1 — Da planilha ao objeto: o cadastro da oficina**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `BE\Aula03` e salve nela os treinos de hoje. O projeto da oficina continua em `BE\SA1_CadastroDaOficina`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Retomada: o placar maluco | Individual, no papel e depois na tela | 13 min | E2 |
| AT02 | Dinâmica: o porteiro da ficha | Em grupos de quatro, com a ficha, as regras e os pedidos | 15 min | E3 |
| AT03 | Prática guiada: a ficha que se protege | Individual, no Visual Studio, junto com o docente | 30 min | E4 |
| AT04 | Prática guiada: o personagem impossível | Individual, no Visual Studio, junto com o docente | 25 min | E5 |
| AT05 | **Desafio da SA1:** a máquina que se protege | Individual, no Visual Studio, no Terminal e no GitHub | 65 min | E6 |
| AT06 | Complementar: o cofrinho que recusa | Individual, no Visual Studio | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com as telas esperadas | Individual, com o docente | 65 min | No lugar do enunciado da AT05, por indicação do docente |

**Atividade para fazer fora da aula:** `Roteiro_BE-NP1a.pdf` — *Minha ficha: um cadastro com o meu tema*. O docente explica no fim da aula.

**Arquivos prontos** (entregues pelo docente, na pasta `Codigo_Fonte`):

- `Exemplo_FichaTrancada`, `Exemplo_PortaQueConfere`, `Exemplo_TimeProtegido` e `Exemplo_BauComSegredo`: exemplos do Material Teórico;
- `AT01_PlacarMaluco`, `AT03_FichaQueSeProtege`, `AT04_PersonagemImpossivel` e `AT06_CofrinhoQueRecusa`: os pontos de partida dos treinos;
- `NP1a_Exemplo_Filmes`: o exemplo da atividade para fazer fora da aula;
- a ficha, as regras do porteiro e os pedidos da AT02, em papel.

A AT05 continua o **seu** projeto da Aula 2. Se ele não está pronto, peça ao docente o ponto de partida.

Guias das ferramentas (os mesmos de Lógica, na pasta `01_Logica_de_Programacao/Ferramentas`):

- Visual Studio: seções 9 (ler um erro), 10 (abrir um projeto pronto) e 16 (ler a exceção);
- Git: seções 20 (o commit que fecha uma etapa), 21 e 22 (o repositório no GitHub e o primeiro envio).

---

## AT01 — Retomada: o placar maluco

- **Contextualização:** o placar do campeonato está estranho. Alguém escreveu no programa coisas que não existem no futebol. **Não vale nota:** serve para ver o que ficou da Aula 2.
- **Objetivo:** ler um programa com classe, construtor e métodos, dizer o que ele mostra e achar de onde veio cada absurdo.
- **Tempo estimado:** 13 min (papel 8, conferência na tela 5).
- **Recursos:** este caderno. Depois, o projeto `AT01_PlacarMaluco` no Visual Studio.
- **Conhecimentos envolvidos:** retomada das Aulas 1 e 2 (4.3.4 Atributos e 4.3.5 Métodos, PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** Aulas 1 e 2 de Back-End.
- **Entregáveis:** as seis respostas.
- **Critérios de avaliação:** diagnóstica, sem nota (MSEP p. 125).
- **Evidências esperadas:** a folha respondida antes de executar, com as correções depois.

<div style="break-before: page"></div>

Leia o programa **sem executar**:

```csharp
Jogador ana = new Jogador("Ana", 10, 7);
Jogador bia = new Jogador("Bia", 4, 3);

ana.MarcarGol();
bia.MarcarGol();
ana.Gols = -5;
bia.TrocarCamisa(0);

Console.WriteLine(ana.Apresentar());
Console.WriteLine(bia.Apresentar());

class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;

    public Jogador(string nome, int camisa, int gols)
    {
        Nome = nome;
        Camisa = camisa;
        Gols = gols;
    }

    public void MarcarGol()
    {
        Gols = Gols + 1;
    }

    public void TrocarCamisa(int nova)
    {
        Camisa = nova;
    }

    public string Apresentar()
    {
        return $"{Camisa} - {Nome}: {Gols} gols";
    }
}
```

1. Qual método **responde**? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Quais **fazem**? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Logo depois de `ana.MarcarGol();`, quantos gols a Ana tem? \_\_\_\_\_\_\_\_
3. O que aparece na tela? 1ª linha: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ 2ª linha: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Quais são os **dois absurdos** da tela? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. Que linha causou cada um? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ e \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. Uma dessas linhas escreveu **direto no campo**. A outra **usou um método**. Qual é qual? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Conferência (5 min).** Abra o projeto, execute e corrija a sua folha com outra cor.

<div style="break-before: page"></div>

## AT02 — Dinâmica: o porteiro da ficha

- **Contextualização:** a ficha da Bia agora tem um porteiro. Ninguém escreve nela sem passar por ele.
- **Objetivo:** descobrir a diferença entre **ler** e **gravar**, e os dois motivos para um pedido ser recusado.
- **Tempo estimado:** 15 min (combinar 2, pedidos 9, conversa 4).
- **Recursos:** a ficha da Bia, as regras do porteiro e os dez pedidos do grupo; lápis e borracha.
- **Conhecimentos envolvidos:** 4.3.6 Modificadores de acesso (encapsulamento); 4.3.4 Atributos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** AT01.
- **Entregáveis:** a tabela do grupo e a ficha da Bia atualizada.
- **Critérios de avaliação:** formativa, sem nota. O grupo separa os pedidos aceitos dos recusados e diz o motivo.
- **Evidências esperadas:** a tabela preenchida.

**Regras**

1. Um segura a **ficha** e só escreve nela quando o porteiro deixa. Um é o **porteiro**: segura as regras e decide. Os outros dois leem os **pedidos** em voz alta, um de cada vez. Em trio, só um lê.
2. Os pedidos ficam empilhados, com o 1 em cima. No pedido 6, o porteiro e a ficha trocam de lugar com quem estava lendo.
3. O porteiro responde **"aceito"** ou **"recusado"**. Se recusar, diz o motivo.
4. Um pedido como `Console.WriteLine(bia.Gols);` só quer **ler**. O porteiro lê a ficha em voz alta, e nada muda.

| Nº | Aceito ou recusado? | O que mudou, o que foi lido ou o motivo da recusa |
|---|---|---|
| 1 | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| 6 | | |
| 7 | | |
| 8 | | |
| 9 | | |
| 10 | | |

**No fim, como ficou a ficha?** Nome \_\_\_\_\_\_\_\_\_\_\_\_ Camisa \_\_\_\_\_\_\_\_ Gols \_\_\_\_\_\_\_\_

**Para fechar**

- Há dois motivos para recusar. Escrevam os números dos pedidos:
    - **a porta não existe** (ninguém grava direto): \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
    - **o valor não serve** (a porta existe, mas o porteiro conferiu): \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- O pedido 6 queria a camisa 10, que é um número bom. Por que ele foi recusado? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT03 — Prática guiada: a ficha que se protege

- **Contextualização:** o placar maluco da AT01 vai ganhar um porteiro, agora no código.
- **Objetivo:** trancar os dados da classe `Jogador` e fazer o método recusar uma camisa que não existe.
- **Tempo estimado:** 30 min.
- **Recursos:** o projeto `AT03_FichaQueSeProtege`; Material Teórico, seções 2 a 7.
- **Conhecimentos envolvidos:** 4.3.6 Modificadores de acesso (encapsulamento); 4.3.4 Atributos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (PC p. 48).
- **Requisitos:** AT02.
- **Entregáveis:** o projeto em `BE\Aula03`, com os três dados trancados e o `TrocarCamisa` que recusa.
- **Critérios de avaliação:** formativa, sem nota. O programa se comporta como esperado em cada passo.
- **Evidências esperadas:** a tela do passo 5 e a previsão do passo 4.

Copie o projeto para `BE\Aula03`, abra e execute. É o placar da AT01: `10 - Ana: -5 gols` e `0 - Bia: 4 gols`.

#### Passo 1 — Piore de propósito (4 min)

Depois da linha `ana.Gols = -5;`, escreva mais dois absurdos e execute:

```csharp
ana.Nome = "";
bia.Gols = 900000;
```

```text
10 - : -5 gols
0 - Bia: 900000 gols
```

O Visual Studio reclamou de alguma linha? \_\_\_\_\_\_\_\_

#### Passo 2 — Tranque os dados (9 min)

1. Dentro da classe `Jogador`, troque os três atributos por estas três linhas:

```csharp
    public string Nome { get; private set; }
    public int Camisa { get; private set; }
    public int Gols { get; private set; }
```

2. O programa ficou com **três erros**. É o que a gente quer. Leia a mensagem. Que palavra diz o que está trancado: `get` ou `set`? \_\_\_\_\_\_\_\_
3. Apague as três linhas com erro. Execute:

```text
10 - Ana: 8 gols
0 - Bia: 4 gols
```

> **Leia em voz alta:** "todo mundo lê os gols; só a ficha grava".

Os absurdos dos gols sumiram. Mas a camisa **0** continua lá. Por onde ela entrou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Passo 3 — O porteiro confere (8 min)

1. No método `TrocarCamisa`, **antes** da linha que guarda, escreva a regra:

```csharp
    public void TrocarCamisa(int nova)
    {
        if (nova < 1 || nova > 99)
        {
            throw new ArgumentException("A camisa vai de 1 a 99.");
        }

        Camisa = nova;
    }
```

2. Execute. O programa **para** e mostra o motivo. Que linha ele aponta? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Pare a depuração (**Shift + F5**). Troque o pedido para a camisa **7** e execute de novo:

```text
10 - Ana: 8 gols
7 - Bia: 4 gols
```

#### Passo 4 — Teste no limite (5 min)

**Antes de executar**, escreva "aceita" ou "recusa". Depois teste um por um, trocando o número do pedido.

| Camisa | Eu acho que | O programa |
|---|---|---|
| 1 | \_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_ |
| 99 | | |
| 100 | | |

Volte para a camisa 7 no fim.

#### Passo 5 — O número ganha nome (4 min)

O 99 aparece duas vezes: na pergunta e na mensagem. A regra de Lógica vale aqui: **sem número mágico**. Na primeira linha dentro da classe, escreva:

```csharp
    const int CamisaMaxima = 99;
```

Agora troque os dois 99 pelo nome. Na mensagem, use o cifrão:

```csharp
if (nova < 1 || nova > CamisaMaxima)
{
    throw new ArgumentException($"A camisa vai de 1 a {CamisaMaxima}.");
}
```

A tela é a mesma do passo 3. Se o campeonato aceitar até a camisa 50, em quantos lugares você mexe? \_\_\_\_\_\_\_\_

---

## AT04 — Prática guiada: o personagem impossível

- **Contextualização:** o Kai entrou no jogo com nível 999. E a Lia levou um golpe e saiu com **mais** vida. Os dados já estão trancados. Então, por onde os absurdos entraram?
- **Objetivo:** fazer o construtor e o método conferirem o que chega.
- **Tempo estimado:** 25 min (Parte A 5, Parte B 10, Parte C 10).
- **Recursos:** o projeto `AT04_PersonagemImpossivel`; Material Teórico, seções 5 a 8.
- **Conhecimentos envolvidos:** 4.3.6 Modificadores de acesso (encapsulamento); 4.3.4 Atributos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (PC p. 48).
- **Requisitos:** AT03.
- **Entregáveis:** o projeto com o construtor e o `ReceberDano` que recusam.
- **Critérios de avaliação:** formativa, sem nota. Os dois absurdos são recusados, cada um com o seu motivo.
- **Evidências esperadas:** a tela da Parte C.

#### Parte A — Por onde entrou? (5 min)

Copie o projeto para `BE\Aula03`, abra e execute:

```text
Lia: nível 5, vida 130
Theo: nível 12, vida 0
Kai: nível 999, vida 100
```

No jogo, o nível vai de **1 a 50**, e a Lia começou com vida **80**.

| O absurdo | Que linha do programa causou? | Entrou pelo construtor ou por um método? |
|---|---|---|
| Kai com nível 999 | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Lia com vida 130 | | |

#### Parte B — O construtor também confere (10 min)

1. Na primeira linha dentro da classe, dê nome ao limite: `const int NivelMaximo = 50;`
2. No construtor, **antes** de guardar, escreva a regra:

```csharp
if (nivel < 1 || nivel > NivelMaximo)
{
    throw new ArgumentException($"Nível inválido: {nivel}. Use de 1 a {NivelMaximo}.");
}
```

3. Execute. O programa recusa o Kai: `Nível inválido: 999. Use de 1 a 50.`
4. O nível certo do Kai é **9**. Corrija e execute de novo. A Lia ainda está com 130.

**Pense:** por que a mensagem mostra o número que chegou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte C — Agora é com você (10 min)

1. O golpe da Lia foi de **−50**. Conta de menos com número negativo **soma**. Escreva no `ReceberDano` a regra que recusa dano menor que 0. A mensagem é sua: ela precisa dizer **o que chegou** e **o que serve**.
2. Execute. O programa recusa o −50 com a sua mensagem.
3. O golpe certo é **30**. Corrija e execute:

```text
Lia: nível 5, vida 50
Theo: nível 12, vida 0
Kai: nível 9, vida 100
```

4. O dano **0** é aceito ou recusado? \_\_\_\_\_\_\_\_\_\_\_\_ Faz sentido no jogo? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

<div style="break-before: page"></div>

## AT05 — Desafio da SA1: a máquina que se protege

- **Contextualização:** na Aula 2, a máquina aprendeu a registrar a leitura e a cuidar do próprio status. Mas o programa ainda aceita um limite de **300 graus negativos** e um status **"Batata"**. O supervisor foi direto: "se o cadastro aceita qualquer coisa, eu não posso confiar em nada que está nele".
- **Objetivo:** proteger os dados da classe `Maquina` e provar, com uma tabela de testes, que ela recusa o que não faz sentido.
- **Tempo estimado:** 65 min (Parte A 7, Parte B 14, Parte C 16, Parte D 14, Parte E 14).
- **Recursos:** o seu projeto `BE\SA1_CadastroDaOficina`; Visual Studio; Terminal; navegador; Material Teórico, seções 3 a 10; o projeto `Exemplo_TimeProtegido`; Guia do Git, seções 20 a 22.
- **Conhecimentos envolvidos:** 4.3.6 Modificadores de acesso (encapsulamento); 4.3.4 Atributos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (PC p. 48).
- **Requisitos:** AT03 e AT04; o projeto da Aula 2 funcionando; a conta no GitHub, criada na Aula 15 de Lógica.
- **Entregáveis:** as tabelas das Partes A e D; o projeto com os dados protegidos, dois commits novos e o envio ao GitHub.
- **Critérios de avaliação:** formativa, sem nota. Lista V1 a V6, no fim da atividade.
- **Evidências esperadas:** a tabela de testes; o código; o `git log --oneline`; o repositório privado no GitHub.

**O sensor da oficina mede de 0 a 150 °C** (faixa fictícia, a mesma do Monitor de Turno). Então:

- uma **leitura** precisa estar entre 0 e 150;
- um **limite** precisa estar entre 1 e 150: uma prensa com limite 0 nunca poderia trabalhar.

> **Uma parte de cada vez.** Execute no fim de cada parte. Só passe para a próxima quando a atual funcionar.

#### Parte A — Por onde cada dado muda? (7 min, no papel)

<img src="img/ficha_da_maquina.png" alt="A ficha trancada da máquina, com Nome, Limite, Ano, Status e Última leitura, e as quatro portas: o construtor, RegistrarLeitura, EnviarParaManutencao e VoltarAOperar. O sensor mede de 0 a 150 graus" width="600">

| O dado | Por onde ele muda? | Que valores fazem sentido? |
|---|---|---|
| Nome | Só no construtor | Um texto, como PRENSA-02 |
| Limite de temperatura | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Ano | | O ano da placa |
| Status | | |
| Última leitura | | |

**Pense:** depois que a máquina nasceu, alguém precisa mudar o limite dela? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — Tranque os cinco dados (14 min)

1. Troque os **cinco** atributos da classe `Maquina` por propriedades com `{ get; private set; }`. O `= ""` do nome e do status sai: quem preenche é o construtor.
2. Execute. **A tela precisa ser igual à da Aula 2:**

```text
CADASTRO DA OFICINA
Máquina      Limite    Ano   Leitura   Situação           Status
PRENSA-02     80 °C   2015     76 °C   Dentro do limite   Operando
PRENSA-05     95 °C   2019     31 °C   Dentro do limite   Operando
PRENSA-08     70 °C   2012     90 °C   ACIMA DO LIMITE    Em manutenção
Em manutenção: 1
```

3. Agora ataque. Logo depois das três fichas, escreva estas duas linhas e veja o que o Visual Studio diz (casos **1** e **2** da tabela de testes, na Parte D):

```csharp
prensa02.LimiteDeTemperatura = -300;
prensa02.Status = "Batata";
```

4. Apague as duas linhas, execute e grave o primeiro commit de hoje:

```powershell
git add .
git commit -m "Maquina: só a própria classe grava os dados"
```

#### Parte C — O construtor confere o limite (16 min)

1. Dê nome ao número do sensor, na primeira linha dentro da classe:

```csharp
    const int TemperaturaMaxima = 150;   // em °C: o que o sensor consegue medir
```

2. No construtor, **antes** de guardar, recuse o limite menor que 1 ou maior que o máximo. A mensagem precisa dizer **qual máquina**, **o que chegou** e **o que serve**:

```text
Limite inválido na PRENSA-02: -300 °C. Use de 1 a 150.
```

3. Teste os casos **3** e **4** da tabela, um de cada vez: mude a linha do `new`, execute, leia, anote e desfaça (**Ctrl + Z**).
4. O caso 4 troca o limite e o ano de lugar. Na Aula 2, o programa aceitava. E agora? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte D — A leitura também passa pelo porteiro (14 min)

1. No `RegistrarLeitura`, antes de guardar, recuse a temperatura menor que 0 ou maior que o máximo. A mensagem tem o mesmo formato, com a palavra `Leitura`.
2. Teste os casos **5 a 9**: mude a leitura da PRENSA-02, execute, leia e anote.
3. No fim, volte a leitura para **76**.

**A tabela de testes.** Escreva o que você espera **antes** de executar.

| Caso | O que tentar | Espero: aceita ou recusa? | O que aconteceu |
|---|---|---|---|
| 1 | `prensa02.LimiteDeTemperatura = -300;` | \_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| 2 | `prensa02.Status = "Batata";` | | |
| 3 | `new Maquina("PRENSA-02", -300, 2015)` | | |
| 4 | `new Maquina("PRENSA-08", 2012, 70)` | | |
| 5 | `prensa02.RegistrarLeitura(900);` | | |
| 6 | `prensa02.RegistrarLeitura(-1);` | | |
| 7 | `prensa02.RegistrarLeitura(0);` | | |
| 8 | `prensa02.RegistrarLeitura(150);` | | |
| 9 | `prensa02.RegistrarLeitura(151);` | | |

**Guarde esta tabela.** Ela volta na entrega da SA1, na Aula 6.

#### Parte E — Commit, GitHub e conferência (14 min)

1. Confira que a tela é a da Parte B e grave o segundo commit:

```powershell
git add .
git commit -m "Maquina recusa limite e leitura fora da faixa do sensor"
git log --oneline
```

2. No GitHub, crie um repositório **privado** e **vazio** chamado `cadastro-da-oficina`, como na Aula 15 de Lógica (Guia do Git, seção 21).
3. Ligue e envie. Troque `SEU-USUARIO` pelo nome da sua conta:

```powershell
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/cadastro-da-oficina.git
git push -u origin main
```

4. Atualize a página do repositório. O `Program.cs` está lá? O cadeado de **Private** também?

**Sem internet ou sem acesso à conta?** Os commits já estão guardados no computador. Combine o envio com o docente para a próxima aula.

Quando travar, tente nesta ordem: **ler a mensagem**, **procurar no material ou no guia**, **perguntar a um colega**, **chamar o docente**.

#### Registro de decisões (anote pelo menos uma)

| A dúvida | O que decidi | Por quê |
|---|---|---|
| | | |
| | | |

#### Confira antes de chamar o docente

| Item | Descrição | Sim | Ainda não |
|---|---|---|---|
| V1 | Preenchi a tabela da Parte A e sei dizer por onde cada dado muda. | | |
| V2 | Os cinco dados da `Maquina` estão trancados: todo mundo lê, só a ficha grava. | | |
| V3 | O construtor recusa o limite fora de 1 a 150, e o `RegistrarLeitura` recusa a leitura fora de 0 a 150. As mensagens dizem o motivo. | | |
| V4 | Os nove casos da tabela de testes deram o esperado, e a tela final é igual à da Aula 2. | | |
| V5 | Sei explicar a diferença entre "a porta não existe" e "o porteiro recusou", com um exemplo do meu programa. | | |
| V6 | O `git log --oneline` mostra os dois commits de hoje, e o projeto está no GitHub, privado (ou o envio foi combinado com o docente). | | |

---

<div style="break-before: page"></div>

## AT06 — Complementar: o cofrinho que recusa

- **Contextualização:** o cofrinho recusa valores errados. Só que, na primeira recusa, o programa inteiro para, e os outros valores nem são guardados.
- **Objetivo:** fazer o programa ouvir a recusa, avisar e continuar.
- **Tempo estimado:** 15 min.
- **Recursos:** o projeto `AT06_CofrinhoQueRecusa`; Material Teórico, seção 9.
- **Conhecimentos envolvidos:** 4.3.6 Modificadores de acesso (encapsulamento) (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** a AT05 terminada, conferida e com o commit gravado.
- **Entregáveis:** o programa corrigido e as respostas.
- **Critérios de avaliação:** formativa, sem nota. O programa trata os cinco valores e conta os recusados.
- **Evidências esperadas:** a tela corrigida.

1. Execute o projeto com **Ctrl + F5**. Quantos valores foram guardados antes de parar? \_\_\_\_\_\_\_\_ Quantos ficaram sem ser lidos? \_\_\_\_\_\_\_\_
2. Dentro do `for`, coloque as duas linhas dentro de um `try`. Depois dele, escreva o `catch`:

```csharp
    try
    {
        viagem.Guardar(valores[i]);
        Console.WriteLine($"Guardou {valores[i]}");
    }
    catch (ArgumentException recusa)
    {
        Console.WriteLine($"RECUSADO. {recusa.Message}");
    }
```

3. Conte os recusados com um contador e mostre no fim:

```text
Guardou 10
RECUSADO. Valor inválido: 0. Guarde 1 real ou mais.
Guardou 15
RECUSADO. Valor inválido: -20. Guarde 1 real ou mais.
Guardou 5
Viagem: 30 reais
Recusados: 2
```

4. Você mudou alguma linha da classe `Cofrinho`? \_\_\_\_\_\_\_\_ Quem recusa? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Quem decide o que fazer depois? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. O que acontece se o `catch` ficar **vazio**? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Por que isso é perigoso? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

<div style="break-before: page"></div>

## AT07 — Apoio: roteiro da AT05 com as telas esperadas

- **Contextualização:** se você travou na AT05, siga este roteiro com o docente. As telas são de uma execução real.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 65 min, no lugar do enunciado da AT05. As tabelas, as telas e a lista de conferência são as mesmas.
- **Recursos:** a AT05, para as tabelas e as telas; o projeto `Exemplo_TimeProtegido`, aberto ao lado.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (V1 a V6).
- **Evidências esperadas:** as mesmas da AT05.

**Passo 1 — As portas.** Faça a Parte A da AT05 com o docente. Em cada dado, pergunte: "qual linha da classe escreve neste campo?".

#### Passo 2 — Trancar

Troque os cinco atributos. Os dois primeiros estão prontos:

```csharp
    public string Nome { get; private set; }
    public int LimiteDeTemperatura { get; private set; }   // em °C
    public string Status { ____; ____________; }
    public int Ano { ____; ____________; }
    public int UltimaLeitura { ____; ____________; }         // em °C
```

Execute. A tela é a da Parte B da AT05. Faça os casos 1 e 2 da tabela de testes, apague as duas linhas e grave o commit da Parte B.

#### Passo 3 — O construtor confere

Primeiro o número com nome, na primeira linha dentro da classe:

```csharp
    const int TemperaturaMaxima = 150;   // em °C: o que o sensor consegue medir
```

Agora a regra, dentro do construtor, **antes** de `Nome = nome;`:

```csharp
if (limite < ____ || limite > TemperaturaMaxima)
{
    throw new ArgumentException($"Limite inválido na {nome}: {________} °C. Use de 1 a {TemperaturaMaxima}.");
}
```

Execute: a tela não muda. Teste o caso 3, com −300. Aparece:

```text
Limite inválido na PRENSA-02: -300 °C. Use de 1 a 150.
```

Desfaça, teste o caso 4 e desfaça de novo.

#### Passo 4 — A leitura confere

Copie a regra do construtor para dentro do `RegistrarLeitura`, antes de guardar, e troque o que for preciso:

| No construtor | No `RegistrarLeitura` |
|---|---|
| `limite` | `temperatura` |
| `< 1` | `< ____` |
| `Limite inválido na {nome}` | `Leitura inválida na {Nome}` |
| `Use de 1 a` | `Use de ____ a` |

Por que aqui é `Nome`, com maiúscula? Porque a máquina **já nasceu**: o nome está guardado na ficha.

Teste os casos 5 a 9 e volte a leitura para 76.

#### Passo 5 — Commit e envio

Faça a **Parte E** da AT05 com o docente.

---

<div style="break-before: page"></div>

## Semáforo da aula

Nome: ______________________________

Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei a diferença entre ler e gravar um dado. | | | |
| 2. Sei trancar os dados com `{ get; private set; }`. | | | |
| 3. Sei escrever um método que recusa um valor e diz o motivo. | | | |
| 4. Sei por que o construtor também precisa conferir. | | | |
| 5. Minha `Maquina` passou nos nove casos da tabela de testes, com os commits gravados. | | | |
