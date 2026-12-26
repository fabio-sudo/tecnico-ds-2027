# Aula 11 — Caderno de atividades

**Programação Back-End (BE) · SA2 — Uma oficina, muitos equipamentos**

> Empresa, pessoas, times e dados **fictícios**, criados para fins didáticos. Crie a pasta `BE\Aula11` e salve nela os treinos de hoje. A oficina continua no repositório da **dupla**.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Devolutiva da BE-NP1b: ler o projeto de outra pessoa | Em duplas novas, no Visual Studio | 18 min | E1 |
| AT02 | Jogo: o fiscal de JSON | Em dupla, no papel e no Visual Studio | 18 min | E2 |
| AT03 | Prática guiada: o jogo que lembra | Individual, no Visual Studio, junto com o docente | 30 min | E3 |
| AT04 | Prática guiada: o save estragado | Individual, no Visual Studio, junto com o docente | 28 min | E4 |
| AT05 | **Desafio da SA2:** a oficina não esquece | **Em dupla**, no Visual Studio e no GitHub | 80 min | E5 |
| AT06 | Complementar: a tabela que veio de outro programa | Individual, no Visual Studio | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com o código para completar | Em dupla, com o docente | 80 min | No lugar do enunciado da AT05, por indicação do docente |

Na última página está o **fechamento**: o semáforo da aula e da dupla (E6).

**Arquivos prontos** (entregues pelo docente), na pasta `Codigo_Fonte`:

- `AT01_ProjetoParaLer`, para quem está sem a BE-NP1b;
- `AT02_FiscalDeJson`, `AT03_JogoSalvo` e `AT06_TabelaDoCampeonato`, os pontos de partida;
- `AT05_Arquivos`, com a pasta que entra na oficina;
- `Exemplo_LeiturasDaPrensa`, o exemplo da aula.

Guias das ferramentas (os mesmos de Lógica, na pasta `01_Logica_de_Programacao/Ferramentas`):

- Visual Studio: seções 9 (erros), 10 (abrir um projeto) e 23 (procurar no projeto);
- Git: seções 23 (o ciclo de todo dia) e 38 (`git pull`).

---

## AT01 — Devolutiva da BE-NP1b: ler o projeto de outra pessoa

- **Contextualização:** cada pessoa criou o seu elenco em casa. Hoje, outra pessoa lê o seu código, **sem ajuda**, e conta o que entendeu. Se ela entendeu, o código está claro.
- **Objetivo:** ler um código que você não escreveu e receber a devolutiva da BE-NP1b.
- **Tempo estimado:** 18 min (troca de lugar 2, leitura 7, conversa 6, sua lista 3).
- **Recursos:** a sua BE-NP1b, aberta no Visual Studio; `AT01_ProjetoParaLer`, para quem não trouxe.
- **Conhecimentos envolvidos:** 4.6 Polimorfismo; 4.8.1 Herança (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (clean code) (PC p. 48).
- **Requisitos:** a BE-NP1b. **Entregáveis:** as duas tabelas abaixo.
- **Critérios de avaliação:** formativa, sem nota. Lista N1 a N6, do roteiro da BE-NP1b.
- **Evidências esperadas:** a leitura escrita por quem leu e a lista marcada por quem fez.

**1. Troque de lugar (2 min).** Forme dupla com alguém que **não** é a sua dupla da SA2. Deixe o projeto aberto e o texto da explicação **virado para baixo**. Sente no lugar da outra pessoa.

**2. Leia em silêncio (7 min).** Quem fez não explica nada ainda. Execute uma vez e preencha:

| O que eu li no projeto de \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | |
|---|---|
| O tema e os três tipos | |
| O que é comum aos três, e em que arquivo está | |
| O dado que só um dos tipos tem | |
| Quem gasta mais energia, e em que linha eu vi | |

**3. Conversem (6 min, 3 para cada um).** Primeiro, quem **leu** conta. Quem fez só escuta e, no fim, diz: "é isso" ou "faltou isto". Depois, troquem.

Uma coisa boa que eu vi no código: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

**4. Volte ao seu lugar (3 min).** Marque a **sua** BE-NP1b:

| Item | O que se confere | Sim | Ainda não |
|---|---|---|---|
| N1 | Três tipos meus | | |
| N2 | Cada tipo herda de `Personagem` e passa o nome para a base | | |
| N3 | Um dado só dele, que aparece na resposta do `Agir` | | |
| N4 | Nenhum `if` pergunta o tipo | | |
| N5 | A explicação diz o que é comum e o que é próprio | | |
| N6 | O projeto executa e está no meu repositório privado | | |

Um "ainda não" que eu vou arrumar: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Até quando? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## AT02 — Jogo: o fiscal de JSON

- **Contextualização:** um jogo guardou seis arquivos. Quatro estão com defeito, e o jogo não abre. Vocês são os fiscais.
- **Objetivo:** ler um JSON e achar o que está fora da regra.
- **Tempo estimado:** 18 min (no papel 8, o programa fiscal 4, o conserto 6).
- **Recursos:** o projeto `AT02_FiscalDeJson`; Material Teórico, seções 2 e 3.
- **Conhecimentos envolvidos:** 2.3 Padrão JSON; 2.3.1 Sintaxe básica; 2.3.2 Tipos de dados; 2.3.3 Formatação (PC p. 48).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** a exposição de hoje. **Entregáveis:** a tabela e os quatro arquivos corrigidos.
- **Critérios de avaliação:** formativa, sem nota. Os pontos são só do jogo.
- **Evidências esperadas:** a tela com os seis `passa`.

**1. No papel (8 min).** Leiam os seis arquivos, sem o computador. Eles estão na próxima página. Marquem aqui quem passa e quem não passa.

| | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| Passa? (sim ou não) | | | | | | |
| Em que linha está o defeito? | | | | | | |

<div style="break-before: page"></div>

**A**

```json
{
  "Jogador": "Bia",
  "Fase": 3,
  "Zerado": false
}
```

**B**

```json
{
  "Jogador": "Rafa"
  "Fase": 10,
  "Zerado": true
}
```

**C**

```json
{
  "Jogador": "Nina",
  Fase: 1,
  "Zerado": false
}
```

**D**

```json
[
  { "Jogador": "Lia", "Fase": 6 },
  { "Jogador": "Gil", "Fase": 4 }
]
```

**E**

```json
{
  "Jogador": "Otto",
  "Fase": 5,
  "Zerado": false,
}
```

**F**

```json
{
  "Jogador": "Mel",
  "Nota": 7,5,
  "Zerado": false
}
```

<div style="break-before: page"></div>

**2. O programa fiscal (4 min).** Copiem a pasta `AT02_FiscalDeJson` para `BE\Aula11`, abram e executem. Cada resposta certa da dupla vale **1 ponto**. Pontos: \_\_\_\_\_\_

O programa diz em que linha ele **parou**. No arquivo B, ele parou na linha 3, mas o defeito está na linha \_\_\_\_\_\_. Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**3. O conserto (6 min).** No Gerenciador de Soluções, abram a pasta `saves` e corrijam os quatro. O Visual Studio marca o lugar com um risquinho **verde**. Executem até aparecer isto:

```text
A: passa
B: passa
C: passa
D: passa
E: passa
F: passa
```

Escrevam uma regra para lembrar: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT03 — Prática guiada: o jogo que lembra

- **Contextualização:** três pessoas jogam no mesmo videogame. Quem joga passa de fase. Só que, toda vez que o programa abre, o jogo esqueceu tudo.
- **Objetivo:** gravar uma lista de objetos em JSON e carregar de volta.
- **Tempo estimado:** 30 min (ver o problema 4, gravar 8, um dado por linha 4, carregar 10, mexer no arquivo 4).
- **Recursos:** o projeto `AT03_JogoSalvo`; Material Teórico, seções 4 a 7.
- **Conhecimentos envolvidos:** 2.3.4 Coleção de objetos JSON (PC p. 48); 8.6 Manipulação de dados utilizando JSON (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (clean code) (PC p. 48).
- **Requisitos:** AT02. **Entregáveis:** o projeto em `BE\Aula11`, com o `saves.json`.
- **Critérios de avaliação:** formativa, sem nota. O jogo continua de onde parou.
- **Evidências esperadas:** a fase da Bia sobe a cada vez que o programa abre.

Copie o projeto para `BE\Aula11` e abra.

**Passo 1 — Ele esquece (4 min).** Execute **duas vezes**. Nas duas, a Bia está na fase \_\_\_\_\_\_. Ela jogou duas vezes. Onde a primeira ficou guardada? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Passo 2 — Gravar (8 min).** Na primeira linha do `Program.cs`, escreva:

```csharp
using System.Text.Json;
```

E, no fim do programa:

```csharp
string texto = JsonSerializer.Serialize(saves);
File.WriteAllText(caminho, texto);
```

Execute. A tela não mudou. Agora olhe o **Gerenciador de Soluções**: apareceu um arquivo, o \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_. Abra com dois cliques. Está tudo em \_\_\_\_\_\_ linha.

**Passo 3 — Um dado por linha (4 min).** Antes do `string texto`, crie o formato e entregue ao `Serialize`:

```csharp
JsonSerializerOptions formato = new JsonSerializerOptions();
formato.WriteIndented = true;

string texto = JsonSerializer.Serialize(saves, formato);
```

Execute e abra o arquivo de novo. Quantas linhas agora? \_\_\_\_\_\_ Aponte para o seu colega: a lista, um objeto, um texto, um número.

<div style="break-before: page"></div>

**Passo 4 — Carregar (10 min).** O programa ainda começa sempre com os mesmos três. **Apague** as quatro linhas que criam a lista (`List<JogoSalvo> saves = ...` e os três `saves.Add`). No lugar delas, leia o arquivo:

```csharp
string lido = File.ReadAllText(caminho);
List<JogoSalvo> saves = JsonSerializer.Deserialize<List<JogoSalvo>>(lido)
    ?? new List<JogoSalvo>();
```

As duas interrogações dizem: "se não veio nada, use uma lista vazia". Execute **três vezes** e anote a fase da Bia: \_\_\_\_\_\_ , \_\_\_\_\_\_ , \_\_\_\_\_\_ .

E a do Rafa? \_\_\_\_\_\_ Por que ela não muda? Procure a resposta na classe `JogoSalvo`. \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Passo 5 — Mexa no arquivo (4 min).** Feche o programa. No `saves.json`, ponha **um quarto jogador**, à mão. Cuidado com a vírgula de quem agora não é mais o último. Execute. Ele apareceu? \_\_\_\_\_\_\_\_\_\_

Agora mude a fase dele para `99` e execute. O programa desconfiou? \_\_\_\_\_\_\_\_\_\_ O que isso ensina sobre guardar dados num arquivo aberto? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

> **O que você acabou de fazer:** o programa grava o que tem na memória. Quando abre de novo, começa pelo arquivo.

<div style="break-before: page"></div>

## AT04 — Prática guiada: o save estragado

- **Contextualização:** alguém abriu o `saves.json` e apagou uma vírgula. E o jogo ganhou moedas, que teimam em voltar para o zero.
- **Objetivo:** tratar um arquivo com erro sem perder os dados, e descobrir o que volta do arquivo.
- **Tempo estimado:** 28 min (Parte A 6, Parte B 12, Parte C 10).
- **Recursos:** o **seu** projeto da AT03, com a pasta `exemplos`; Material Teórico, seções 8 e 9.
- **Conhecimentos envolvidos:** 2.3.1 Sintaxe básica (PC p. 48); 8.6 Manipulação de dados utilizando JSON (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (clean code) (PC p. 48).
- **Requisitos:** AT03. **Entregáveis:** o projeto, com o tratamento do erro e as moedas.
- **Critérios de avaliação:** formativa, sem nota. O arquivo com erro não derruba o programa.
- **Evidências esperadas:** a tela das Partes B e C.

#### Parte A — Estrague de propósito (6 min)

1. Abra `exemplos/tres_jogos_sem_virgula.json`, copie tudo e cole **no lugar** do que está no `saves.json`.
2. Execute. O programa parou. Leia a mensagem da exceção:

| O que a mensagem diz | O que eu li |
|---|---|
| O nome da exceção | |
| O número depois de `LineNumber` | |
| A linha onde falta a vírgula, olhando o arquivo | |

3. O computador conta as linhas a partir do \_\_\_\_\_\_. Então `LineNumber: 8` é a linha \_\_\_\_\_\_ do arquivo.

<div style="break-before: page"></div>

#### Parte B — Trate o erro (12 min)

4. Pare o programa. Troque as linhas que leem o arquivo por estas:

```csharp
List<JogoSalvo> saves = new List<JogoSalvo>();

try
{
    string lido = File.ReadAllText(caminho);
    saves = JsonSerializer.Deserialize<List<JogoSalvo>>(lido) ?? saves;
}
catch (JsonException erro)
{
    Console.WriteLine($"O arquivo parou na linha {erro.LineNumber + 1}.");
}
```

5. Execute. A tela agora:

```text
O arquivo parou na linha 9.
JOGOS SALVOS
```

6. O programa não caiu. Mas abra o `saves.json`. O que aconteceu com os três jogadores? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Quem apagou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

7. **Conserte.** Dentro do `catch`, guarde uma cópia **antes** que o programa grave por cima:

```csharp
    File.Copy(caminho, "../../../saves_com_erro.json", true);   // guarda uma cópia
```

8. Cole de novo o exemplo sem a vírgula no `saves.json` e execute. Quantos arquivos há agora no projeto, com os dados? \_\_\_\_\_\_\_\_\_\_ Qual deles dá para consertar? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

#### Parte C — As moedas que somem (10 min)

9. Cole o conteúdo de `exemplos/tres_jogos.json` no `saves.json`. O jogo ganhou moedas. Na classe `JogoSalvo`, ponha a propriedade e o método:

```csharp
public int Moedas { get; private set; }
```

```csharp
public void GanharMoedas(int moedas)
{
    Moedas = Moedas + moedas;
}
```

10. No `foreach` do `Program.cs`, depois do `PassarDeFase`, cada um ganha 10. Mostre na mesma linha da fase:

```csharp
    save.GanharMoedas(10);
    Console.WriteLine($"{save.Jogador,-8}fase {save.Fase}, zerado: {save.Zerado}, {save.Moedas} moedas");
```

11. Execute **três vezes**. As fases sobem. E as moedas? \_\_\_\_\_\_\_\_\_\_ Abra o `saves.json`: elas estão lá? \_\_\_\_\_\_\_\_\_\_
12. O arquivo tem as moedas, e o objeto não. **Quem monta o objeto** quando o arquivo é lido? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Conserte: o construtor passa a receber `int moedas` e guarda. Execute mais três vezes: 20, 30, 40?

```text
JOGOS SALVOS
Bia     fase 6, zerado: False, 20 moedas
Rafa    fase 10, zerado: True, 20 moedas
Nina    fase 4, zerado: False, 20 moedas
```

> Os seus números dependem de quantas vezes você já executou. O que importa: as moedas agora **sobem**.

**Escreva a regra do dia:** volta do arquivo o que \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ .

**Quem terminar antes:** apague o `saves.json` e execute. A exceção tem outro nome: `FileNotFoundException`. Ponha um segundo `catch`, com a mensagem `Primeira vez: ainda não há jogo salvo.`

<div style="break-before: page"></div>

## AT05 — Desafio da SA2: a oficina não esquece

- **Contextualização:** no fim do turno, alguém fecha o programa. No dia seguinte, as ordens voltam ao começo, e o que foi concluído sumiu. O supervisor não aceita mais isso.
- **Objetivo:** gravar as dez ordens em JSON, carregar quando o programa abre e não deixar um arquivo com erro derrubar a oficina.
- **Tempo estimado:** 80 min (preparação 6, Parte A 20, Parte B 22, Parte C 16, Parte D 16).
- **Recursos:** o repositório da dupla; Visual Studio; Terminal; a pasta `AT05_Arquivos`; as suas AT03 e AT04, abertas ao lado; Material Teórico, seções 8 a 13.
- **Conhecimentos envolvidos:** 2.3.4 Coleção de objetos JSON (PC p. 48); 8.6 Manipulação de dados utilizando JSON (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (clean code) (PC p. 48); BE-CS03 — Demonstrar inteligência emocional (PC p. 49).
- **Requisitos:** AT03 e AT04; a oficina da Aula 10.
- **Entregáveis:** o repositório da dupla com quatro commits novos e o arquivo `ordens.json`.
- **Critérios de avaliação:** formativa, sem nota. Lista V1 a V8, no fim da atividade.
- **Evidências esperadas:** a tela igual antes e depois de carregar do arquivo; a ordem concluída que continua concluída; a mensagem do arquivo com erro.

> **Hoje os papéis invertem de novo.** A **Pessoa 1** digita as Partes A e C. A **Pessoa 2** digita as Partes B e D. Quem não digita confere a tela e o arquivo, e pergunta.

#### Preparação (6 min)

1. **As duas pessoas**, cada uma no seu computador: `git pull`. Abram o projeto e executem. É a tela do fim da Aula 10? \_\_\_\_\_\_\_\_\_\_
2. Copiem a tela inteira para o Bloco de Notas. Ela é o gabarito da Parte B.
3. Conversem: por que não dá para gravar a lista `ordens` direto, como na AT03? Dica: dentro da ordem mora um `Equipamento`, e `Equipamento` é uma classe \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ .

#### Parte A — Gravar (20 min · digita a Pessoa 1)

1. Copiem a pasta `Arquivos`, que está dentro de `AT05_Arquivos`, para **dentro** da pasta `SA1_CadastroDaOficina`. Ela aparece no Gerenciador de Soluções.
2. Abram `OrdemGravada.cs`. É a **ficha** que vai para o arquivo. Comparem com a `OrdemDeServico`:

| | `OrdemDeServico` | `OrdemGravada` |
|---|---|---|
| Tem métodos? | | |
| O `Equipamento` é… | um objeto | |
| Serve para… | trabalhar | |

<div style="break-before: page"></div>

3. Abram `ArquivoDeOrdens.cs`. O `FazerFicha` e o `RefazerOrdem` já estão prontos. Falta o `Gravar`. São **três linhas**, na ordem dos gestos:

- a lista `fichas`: de cada ordem, a ficha dela. O gesto é o `Select`, e depois da seta vai `FazerFicha(ordem)`;
- a variável `texto`: o `Serialize` recebe as `fichas` e o `formato`;
- o `WriteAllText`, com o `Caminho` e o `texto`.

4. No `Program.cs`, ponham `using SA1_CadastroDaOficina.Arquivos;` junto dos outros. **Antes** da linha que cria a `ordem101`, criem quem cuida do arquivo:

```csharp
ArquivoDeOrdens arquivo = new ArquivoDeOrdens("../../../ordens.json");
```

5. No **fim** do programa, gravem e avisem:

```csharp
arquivo.Gravar(ordens);
Console.WriteLine();
Console.WriteLine($"{ordens.Count} ordens gravadas.");
```

6. Executem e abram o `ordens.json`. Procurem a ordem 103:

```json
  {
    "Numero": 103,
    "Equipamento": "PRENSA-08",
    "Tecnico": "",
    "Status": "Aberta",
    "Servicos": [
      {
        "Descricao": "Lubrificar as guias",
        "Minutos": 20
      }
    ]
  },
```

> No cartão **Y**, a 103 tem a técnica `Carla Dias` e o status `EmAndamento`.

7. **Pessoa 1** grava e envia. Depois, avisa: "enviei".

```powershell
git add .
git commit -m "Ordens gravadas em JSON"
git push
```

<div style="break-before: page"></div>

#### Parte B — Carregar (22 min · digita a Pessoa 2)

1. **Pessoa 2**, no seu computador: `git pull`. Executem. O `ordens.json` veio junto? \_\_\_\_\_\_\_\_\_\_
2. No `ArquivoDeOrdens`, apaguem o que está dentro do `Carregar` e escrevam a volta:

- a variável `texto`: o que o `ReadAllText` leu do `Caminho`;
- a lista `fichas`: o `Deserialize` de uma `List<OrdemGravada>`, com o `texto` e o **mesmo** `formato`. Com `?? new List<OrdemGravada>()`;
- o `return`: de cada ficha, a ordem refeita, com `RefazerOrdem(ficha, equipamentos)`, e o `ToList()`.

3. Leiam o `RefazerOrdem`. Por que ele chama `Iniciar` e `Concluir`, e não troca o status direto? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Agora, o `Program.cs`. **Apaguem** da linha `OrdemDeServico ordem101 = ...` até a linha `ordens.Add(ordem110);`. São mais de 50 linhas. No lugar, uma só:

```csharp
List<OrdemDeServico> ordens = arquivo.Carregar(equipamentos);
```

5. **T1.** Executem e comparem com a tela do Bloco de Notas. O que mudou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ De onde vieram as ordens? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. **Pessoa 2** grava e envia, com a mensagem `Ordens carregadas do arquivo`.

<div style="break-before: page"></div>

#### Parte C — O fim do turno (16 min · digita a Pessoa 1)

1. **Pessoa 1**, no seu computador: `git pull`. Executem.
2. Antes de fechar, o programa pergunta que ordem ficou pronta. Escrevam **antes** do `arquivo.Gravar(ordens);`:

```csharp
Console.WriteLine();
Console.Write("Antes de fechar: que ordem foi concluída? (0 para nenhuma) ");
int numero = Convert.ToInt32(Console.ReadLine());
```

3. Se o número for maior que zero, achem a ordem e concluam. O `First` devolve o **primeiro** que responde sim:

```csharp
ordens.First(ordem => ordem.Numero == numero).Concluir();
```

4. **T2.** Executem e digitem `108`. Fechem. Abram **de novo**, digitem `0` e olhem a pergunta 3 do supervisor: faltavam 310 minutos. E agora? \_\_\_\_\_\_\_\_\_\_

> No cartão **Y**: faltavam 325 minutos.

5. **T3.** Executem e digitem `105`. O programa caiu, porque a ordem está \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_. Ponham `try` e `catch (InvalidOperationException recusa)`, como na AT04, e mostrem `recusa.Message`:

```text
Antes de fechar: que ordem foi concluída? (0 para nenhuma) 105
A ordem 105 está Aberta. Só uma ordem Em andamento pode ser concluída.
```

6. Quem escreveu essa frase, e quando? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
7. **Pessoa 1** grava e envia, com a mensagem `Conclusão da ordem antes de fechar`.

<div style="break-before: page"></div>

#### Parte D — O arquivo com erro (16 min · digita a Pessoa 2)

1. **Pessoa 2**, no seu computador: `git pull`. Guardem uma cópia do `ordens.json` na área de trabalho, por segurança.
2. No `ordens.json`, **apaguem a vírgula** depois de `"Numero": 104`. Executem. Que exceção apareceu? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Tratem o erro, com a AT04 ao lado. A lista `ordens` nasce vazia, o `try` carrega e o `catch` mostra a linha e chama `arquivo.GuardarCopia();`, que já está pronto. No alto do `Program.cs`, vai `using System.Text.Json;`.
4. **T4.** Executem com o arquivo ainda com erro, e digitem `0`. No meio da tela aparece:

```text
O ordens.json parou na linha 44. Ficou uma cópia em ordens_com_erro.json.
```

E, no fim, `0 ordens gravadas.` O programa caiu? \_\_\_\_\_\_\_\_\_\_ As ordens se perderam? \_\_\_\_\_\_\_\_\_\_ Onde elas estão? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

5. Abram `ordens_com_erro.json`, ponham a vírgula de volta, copiem tudo e colem no `ordens.json`. Executem: `10 ordens gravadas.` Podem apagar a cópia com erro.
6. **Pessoa 2** grava e envia, com a mensagem `Arquivo com erro não derruba o programa`. **Pessoa 1**: `git pull`.

> **O `git pull` foi recusado, falando do `ordens.json`?** É porque o programa gravou o arquivo de novo no seu computador. Digitem `git restore ordens.json`, para voltar ao último commit, e depois `git pull`.

<div style="break-before: page"></div>

#### Confiram antes de chamar o docente

| | A gente conferiu | Sim |
|---|---|---|
| V1 | O `ordens.json` tem as dez ordens, um dado por linha e os acentos certos | |
| V2 | O `Program.cs` não cria mais as ordens uma a uma: elas vêm do arquivo | |
| V3 | T1: a tela é a mesma de antes, e mudou só a última linha | |
| V4 | T2: a ordem 108 continua concluída depois de fechar e abrir | |
| V5 | T3: a ordem 105 é recusada, e o programa não cai | |
| V6 | T4: o arquivo com erro vira um aviso com a linha, e a cópia fica guardada | |
| V7 | Só a classe `ArquivoDeOrdens` lê e grava: não há `File` nem `JsonSerializer` no `Program.cs` | |
| V8 | O `git log --oneline` mostra os quatro commits de hoje, e as **duas** pessoas digitaram | |

**Terminou?** Façam os dois:

- executem mais uma vez e concluam a ordem 107. Que respostas do supervisor mudam na próxima abertura? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- saiam da conta do GitHub (Guia do Git, seção 27) e façam a AT06.

> **O diagrama fica para a Aula 12.** As classes `ArquivoDeOrdens` e `OrdemGravada` entram nele na entrega.

<div style="break-before: page"></div>

## AT06 — Complementar: a tabela que veio de outro programa

- **Contextualização:** outro programa gravou a tabela de um campeonato (times inventados). Você só recebeu o arquivo `campeonato.json`.
- **Objetivo:** criar a classe que combina com um JSON pronto e responder com ela.
- **Tempo estimado:** 15 min.
- **Recursos:** o projeto `AT06_TabelaDoCampeonato`; Material Teórico, seções 7, 8 e 14.
- **Conhecimentos envolvidos:** 2.3.2 Tipos de dados; 2.3.4 Coleção de objetos JSON (PC p. 48); 8.6 Manipulação de dados utilizando JSON (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (clean code) (PC p. 48).
- **Requisitos:** AT05. **Entregáveis:** o projeto com a classe, a tela e o `lideres.json`.
- **Critérios de avaliação:** formativa, sem nota. A classe tem os mesmos nomes do arquivo.
- **Evidências esperadas:** a tela do programa e o arquivo novo.

1. Copie o projeto para `BE\Aula11` e abra o `campeonato.json`. Cada time tem quatro dados. Quais são os tipos? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Crie a pasta `Times` e, nela, a classe `TimeNaTabela`, com as quatro propriedades e o construtor. Os nomes são os **mesmos** do arquivo.
3. No `Program.cs`, leia o arquivo e mostre a classificação, do time com mais pontos para o que tem menos. Empatou? Decide o saldo. O segundo critério vai com `.ThenByDescending(...)`, logo depois do `OrderByDescending`.

```text
CLASSIFICAÇÃO
Onda Verde     24 pontos, saldo 12
Pedra Branca   24 pontos, saldo 8
Raio Azul      21 pontos, saldo 9
Trovão         18 pontos, saldo 4
Brasa          13 pontos, saldo -2
Maré Alta       9 pontos, saldo -7
```

4. O site do campeonato só quer os três primeiros, com nome e pontos. Monte a lista com `Take(3)` e `Select`, e grave em `lideres.json`, um dado por linha. O arquivo começa assim:

```json
[
  {
    "Nome": "Onda Verde",
    "Pontos": 24
  },
```

5. **Quer mais um?** Que classe você criou para gravar o `lideres.json`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Por que ela não faz falta? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT07 — Apoio: roteiro da AT05 com o código para completar

- **Contextualização:** se a dupla travou na AT05, siga este roteiro com o docente. As telas são as da AT05.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 80 min, no lugar do enunciado da AT05. A preparação, as telas, os testes T1 a T4 e a lista de conferência são os mesmos.
- **Recursos:** a AT05, para as telas; as suas AT03 e AT04, abertas ao lado.
- **Conhecimentos envolvidos:** os da AT05. **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente. **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (V1 a V8). **Evidências esperadas:** as mesmas da AT05.

#### Passo 1 — O método `Gravar` (Parte A, itens 1 a 3)

Copiem a pasta `Arquivos` para dentro de `SA1_CadastroDaOficina`. No `ArquivoDeOrdens`:

```csharp
public void Gravar(List<OrdemDeServico> ordens)
{
    List<OrdemGravada> fichas = ordens.____________(ordem => ____________(ordem)).ToList();
    string texto = JsonSerializer.____________(fichas, formato);
    File.____________(Caminho, ____________);
}
```

#### Passo 2 — Quem cuida do arquivo (Parte A, itens 4 a 7)

No `Program.cs`: o `using SA1_CadastroDaOficina.Arquivos;`, a linha que cria o `arquivo` (antes da `ordem101`) e, no fim:

```csharp
arquivo.____________(ordens);
Console.WriteLine();
Console.WriteLine($"{ordens.____________} ordens gravadas.");
```

Executem, abram o `ordens.json`, gravem e enviem.

#### Passo 3 — O método `Carregar` (Parte B, item 2)

```csharp
public List<OrdemDeServico> Carregar(List<Equipamento> equipamentos)
{
    string texto = File.____________(Caminho);
    List<OrdemGravada> fichas = JsonSerializer.____________<List<OrdemGravada>>(texto, ____________)
        ?? new List<OrdemGravada>();

    return fichas.Select(ficha => ____________(ficha, equipamentos)).____________();
}
```

<div style="break-before: page"></div>

#### Passo 4 — Uma linha no lugar de cinquenta (Parte B, itens 4 a 6)

Apaguem da `ordem101` até `ordens.Add(ordem110);`. No lugar:

```csharp
List<OrdemDeServico> ordens = arquivo.____________(____________);
```

Comparem as telas, gravem e enviem.

#### Passo 5 — A pergunta do fim do turno (Parte C)

Antes do `arquivo.Gravar(ordens);`:

```csharp
Console.WriteLine();
Console.Write("Antes de fechar: que ordem foi concluída? (0 para nenhuma) ");
int numero = Convert.ToInt32(Console.____________());

if (numero > ____________)
{
    try
    {
        ordens.First(ordem => ordem.____________ == numero).____________();
    }
    catch (InvalidOperationException recusa)
    {
        Console.WriteLine(recusa.____________);
    }
}
```

Façam o T2 e o T3, gravem e enviem.

#### Passo 6 — O arquivo com erro (Parte D)

No alto, `using System.Text.Json;`. No lugar da linha do Passo 4:

```csharp
List<OrdemDeServico> ordens = new List<OrdemDeServico>();

try
{
    ordens = ____________.Carregar(equipamentos);
}
catch (____________ erro)
{
    Console.WriteLine($"O ordens.json parou na linha {erro.LineNumber + ____________}. Ficou uma cópia em ordens_com_erro.json.");
    arquivo.____________();
}
```

Façam o T4, consertem o arquivo, gravem e enviem.

<div style="break-before: page"></div>

## Fechamento — O semáforo da aula e da dupla

Nome: ______________________________    Trabalhei com: ______________________________

**Individual.** Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei ler um JSON e achar o que está fora da regra. | | | |
| 2. Sei gravar uma lista de objetos num arquivo e carregar de volta. | | | |
| 3. Sei explicar por que um dado não voltou do arquivo, e tratar um arquivo com erro. | | | |

Agora, a dupla. São as mesmas frases das últimas aulas. Marque **sempre**, **às vezes** ou **ainda não**:

| Frase | Sempre | Às vezes | Ainda não |
|---|---|---|---|
| 4. Digitei a minha parte e expliquei o que fazia. | | | |
| 5. Li e perguntei enquanto a outra pessoa digitava, sem tomar o teclado. | | | |
| 6. Quando a gente discordou, os dois falaram antes de decidir. | | | |

- Uma coisa que a outra pessoa fez hoje e que ajudou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

- Na próxima aula, eu vou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Lembrete:** a Aula 12 é a entrega da SA2. Chega um **equipamento surpresa**, e a dupla apresenta a oficina. Tragam o repositório com os quatro commits de hoje.
