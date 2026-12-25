# Gabarito — Aula 1 (BE-A001) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 25/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_be_a001.py testar`).
>
> - Foram testados 54 programas (exemplos, pontos de partida, demonstração, passos das atividades, soluções e versões com erro). 37 compilaram com 0 erros, e 2 deles param no meio de propósito; 17 não compilam, também de propósito (seção 8).
> - **Os códigos dos commits (por exemplo, `b11c7a0`) são diferentes em cada computador.**
>
> Soluções prontas: pasta `Codigo` (projetos C\#).

---

## 1. AT01 — O elenco em três vetores

| Pergunta | Resposta |
|---|---|
| 1. Quantas linhas? | **5**: quatro jogadores e o total |
| 2. `nomes[2]` | **Caio**. A primeira posição é a 0 |
| 3. A terceira linha | `8 - Caio: 5 gols` |
| 4. O total | **24** |
| 5. O `if` | `if (gols[i] >= 5)`, em volta do `Console.WriteLine` |
| 6. Quantos lugares? | **3**: um valor novo em cada vetor |

```text
10 - Ana: 7 gols
4 - Bia: 3 gols
8 - Caio: 5 gols
11 - Duda: 9 gols
Total: 24 gols
```

**Pergunta 5.** Com o `if` só em volta da linha que mostra, aparecem a Ana, o Caio e a Duda, e o total continua 24. Se o aluno colocar também a soma dentro do `if`, o total vira 21. As duas leituras do enunciado são aceitáveis.

**Pergunta 6.** Se a Eva entrar só no vetor `nomes`, o programa mostra as quatro primeiras linhas e para:

```text
Unhandled exception. System.IndexOutOfRangeException: Index was outside the bounds of the array.
```

Com os três vetores completos, o total é 36.

## 2. AT02 — Soltos ou em ficha?

**Rodada A.** Depois da ordem, os gols na mesa ficam 9, 7, 5, 3:

| Nome | Gols na mesa | Gols de verdade | Certo ou errado? |
|---|---|---|---|
| Ana | 9 | 7 | Errado |
| Bia | 7 | 3 | Errado |
| Caio | 5 | 5 | Certo, **por sorte**: o 5 já estava no lugar |
| Duda | 3 | 9 | Errado |

- A soma é 24, igual à de antes. **Quem olha só o total não percebe.**
- A Eva pede **3** cartas: nome, camisa e gols.

**Rodada B.** Nenhuma linha fica errada: a ficha vai inteira. A Eva pede **1** ficha.

**Para fechar** (respostas livres; exemplos):

- A ficha em branco serve para fazer todas as outras. É o modelo.
- A ficha preenchida é um jogador, com os dados dele.

## 3. AT03 — A ficha do jogador

Solução: `Codigo/AT03_FichaDoJogador_solucao`.

| Passo | Resposta |
|---|---|
| 1 | Quem executar vê o erro CS5001. Ainda não há programa, só o modelo. Não é erro de digitação |
| 3 | A classe **não** é escrita de novo. Existem **2** objetos |
| 4 | Os gols da Bia **não** mudam |
| 5 | Aparece `0 - : 0 gols`: o texto está vazio, e os números são 0 |
| 6 | **1** lugar no modelo. Depois, uma linha em cada ficha |

```csharp
// AT03 - A ficha do jogador (prática guiada)

Jogador ana = new Jogador();
ana.Nome = "Ana";
ana.Camisa = 10;
ana.Gols = 7;
ana.Posicao = "atacante";

Jogador bia = new Jogador();
bia.Nome = "Bia";
bia.Camisa = 4;
bia.Gols = 3;
bia.Posicao = "goleira";

ana.Gols = ana.Gols + 1;   // gol da Ana

Console.WriteLine($"{ana.Camisa} - {ana.Nome}: {ana.Gols} gols, {ana.Posicao}");
Console.WriteLine($"{bia.Camisa} - {bia.Nome}: {bia.Gols} gols, {bia.Posicao}");

class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;
    public string Posicao = "";
}
```

```text
10 - Ana: 8 gols, atacante
4 - Bia: 3 gols, goleira
```

## 4. AT04 — Os personagens do jogo

**Parte A.** Os **três** níveis estão errados. As vidas estão certas.

| Personagem | No programa | O certo |
|---|---|---|
| Lia | 12 | 5 |
| Theo | 9 | 12 |
| Kai | 5 | 9 |

**Parte B e Parte C.** Solução: `Codigo/AT04_PersonagensDoJogo_solucao`. O trecho do `for`:

```csharp
Personagem[] grupo = { lia, theo, kai };
int prontos = 0;   // contador

Console.WriteLine("GRUPO DA MISSÃO");

for (int i = 0; i < grupo.Length; i++)
{
    Console.WriteLine($"{grupo[i].Nome}: nível {grupo[i].Nivel}, vida {grupo[i].Vida}");

    if (grupo[i].Nivel >= 9)
    {
        prontos = prontos + 1;
    }
}

Console.WriteLine($"Prontos para a missão: {prontos}");
```

```text
GRUPO DA MISSÃO
Lia: nível 5, vida 80
Theo: nível 12, vida 60
Kai: nível 9, vida 100
Prontos para a missão: 2
```

**Pergunta final.** O nome acompanha, porque está na mesma ficha. Quem muda de lugar é a ficha inteira.

**Demonstração "Trocar de lugar".** Solução: `Codigo/Demonstracao_TrocaDeLugar_pronta`. São três linhas, depois do vetor:

```csharp
Jogador guardada = fila[0];
fila[0] = fila[1];
fila[1] = guardada;
```

| Antes | Depois |
|---|---|
| `0: Ana, 7 gols` | `0: Duda, 9 gols` |
| `1: Duda, 9 gols` | `1: Ana, 7 gols` |

## 5. AT05 — O cadastro da oficina

**Parte A, tabela dos limites.** Os três estão errados:

| Máquina | Planilha | Placa |
|---|---|---|
| PRENSA-02 | 70 | **80** |
| PRENSA-05 | 80 | **95** |
| PRENSA-08 | 95 | **70** |

- A PRENSA-08 a 90 °C: pela planilha (95), tudo bem; pela placa (70), passou **20 °C** do limite.
- O que aconteceu: alguém organizou só a coluna do limite, do menor para o maior, e os valores saíram da linha da sua máquina.

**Parte A, "De quem é este dado?":**

| Dado | De quem é | Um bom porquê |
|---|---|---|
| Limite de temperatura | Máquina | Está na placa. Não muda de um serviço para outro |
| Ano de fabricação | Máquina | É da máquina, mesmo que ela nunca vá para a oficina |
| Serviço | Ordem | Cada ordem tem o seu serviço |
| Técnico que fez | Ordem | A mesma máquina pode ser atendida por técnicos diferentes |
| "Operando" ou "Em manutenção" | Máquina | Diz como a máquina está |
| "Aberta" ou "Concluída" | Ordem | Diz como o serviço está |

O nome da máquina aparece nas duas abas. Na ordem, ele diz **qual** máquina foi atendida: é uma ligação, assunto das Aulas 5 e 7. Se alguém notar, elogie e anote.

A ordem 102 está concluída, mas sem técnico: é o outro problema contado na SA1. Ele volta na Aula 4.

**Partes C a E.** Solução: `Codigo/SA1_CadastroDaOficina_aula01`.

```csharp
Maquina prensa02 = new Maquina();
prensa02.Nome = "PRENSA-02";
prensa02.LimiteDeTemperatura = 80;
prensa02.Status = "Operando";
prensa02.Ano = 2015;

Maquina prensa05 = new Maquina();
prensa05.Nome = "PRENSA-05";
prensa05.LimiteDeTemperatura = 95;
prensa05.Status = "Em manutenção";
prensa05.Ano = 2019;

Maquina prensa08 = new Maquina();
prensa08.Nome = "PRENSA-08";
prensa08.LimiteDeTemperatura = 70;
prensa08.Status = "Operando";
prensa08.Ano = 2012;

Maquina[] maquinas = { prensa02, prensa05, prensa08 };
int emManutencao = 0;   // contador

Console.WriteLine("CADASTRO DA OFICINA");
Console.WriteLine("Máquina      Limite    Ano   Status");

for (int i = 0; i < maquinas.Length; i++)
{
    Console.WriteLine($"{maquinas[i].Nome,-10}{maquinas[i].LimiteDeTemperatura,6} °C{maquinas[i].Ano,7}   {maquinas[i].Status}");

    if (maquinas[i].Status == "Em manutenção")
    {
        emManutencao = emManutencao + 1;
    }
}

Console.WriteLine($"Em manutenção: {emManutencao}");

class Maquina
{
    public string Nome = "";
    public int LimiteDeTemperatura;   // em °C
    public string Status = "";
    public int Ano;
}
```

```text
CADASTRO DA OFICINA
Máquina      Limite    Ano   Status
PRENSA-02     80 °C   2015   Operando
PRENSA-05     95 °C   2019   Em manutenção
PRENSA-08     70 °C   2012   Operando
Em manutenção: 1
```

**Partes B e F, o Git** (execução real, com identidade fictícia):

```text
> git commit -m "Programa antigo da oficina: um vetor para cada coluna"
[master (root-commit) abb08ea] Programa antigo da oficina: um vetor para cada coluna
 3 files changed, 508 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 Program.cs
 create mode 100644 SA1_CadastroDaOficina.csproj

> git commit -m "Cadastro com a classe Maquina e três objetos"
[master b11c7a0] Cadastro com a classe Maquina e três objetos
 1 file changed, 40 insertions(+), 7 deletions(-)
> git log --oneline
b11c7a0 Cadastro com a classe Maquina e três objetos
abb08ea Programa antigo da oficina: um vetor para cada coluna
> git status
On branch master
nothing to commit, working tree clean
```

Se o Visual Studio salvou um arquivo de solução na pasta, o primeiro commit tem 4 arquivos. Está certo.

**V5, respostas que atendem.** "A classe é o modelo, só existe uma. O objeto é a máquina de verdade, com os valores dela; existem três." "Um dado novo entra primeiro no modelo, depois em cada ficha."

## 6. AT06 — Duas variáveis, uma ficha só

1. A maioria espera `Ana: 7 gols` e `Eva: 0 gols`.
2. Aparece a mesma linha duas vezes:

```text
Eva: 0 gols
Eva: 0 gols
```

3. Com números, `a` continua **7**, e `b` vale **0**. O número é copiado.
4. O `new` aparece **uma** vez: existe **uma** ficha, com dois nomes.

<img src="img/at06_duas_variaveis.png" alt="À esquerda, ana e reserva apontam para a mesma ficha. À direita, com dois new, cada uma tem a sua" width="600">

5. Trocar `Jogador reserva = ana;` por `Jogador reserva = new Jogador();`. Solução: `Codigo/AT06_DuasVariaveis_solucao`.
6. A palavra é **new**.

**Para o docente.** O nome técnico é *tipo de referência*: a variável guarda onde está o objeto, e não o objeto. Só use o termo se o aluno perguntar.

## 7. Verificação do Material Teórico (seção 18)

1. `Aurora: 4 min` e `Maré Alta: 4 min` (executado).
2. A classe é `Musica`. Os objetos são `primeira` e `segunda`.
3. `Titulo`, que é texto (`string`), e `Minutos`, que é número inteiro (`int`).
4. Duas. A palavra `new` aparece duas vezes.
5. `Musica[] lista = { primeira, segunda };`
6. `lista[i].Titulo`
7. `public string Artista = "";`, dentro da classe `Musica`. Depois, preencher em cada objeto.
8. Porque `Musica` é o modelo. O título é de uma música: `primeira.Titulo`.
9. O nome é do cliente. A data é da compra: o mesmo cliente pode comprar em vários dias.
10. Porque só a posição liga os dados. Ao organizar um vetor, a posição muda, e o dado vai parar na pessoa errada, sem aviso.

## 8. Versões com erro testadas (para reconhecer o sintoma)

### Não compilam

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| Executou só com a classe | CS5001: `Programa não contém um método "Main" estático adequado para um ponto de entrada` | "Além do modelo, o que o programa faz?" |
| Classe no começo do arquivo | CS8803: `As instruções de nível superior precisam preceder as declarações de namespace e de tipo.` | "O que vem primeiro: o programa ou o modelo?" |
| Atributo sem `public` | CS0122: `"Jogador.Nome" é inacessível devido ao seu nível de proteção` | "O que há antes de `int Camisa` que não há antes de `string Nome`?" |
| `Jogador ana;`, sem `new` | CS0165: `Uso de variável local não atribuída "ana"` | "Quem criou a ficha?" |
| `new Jogador;` | CS1526: `Uma expressão new requer uma lista de argumentos ou (), [] ou {} após o tipo` | "Compare com a linha do slide 20. O que há depois do nome?" |
| `Jogador.Nome = "Ana";` | CS0120: `Uma referência de objeto é necessária para o campo, o método ou a propriedade "Jogador.Nome" não estática` | "De qual jogador é esse nome?" |
| `ana.nome` | CS1061: `‘Jogador’ não contém uma definição para "nome"...` | "Como está escrito no modelo?" |
| `jogador ana = new jogador();` | CS0246: `O nome do tipo ou do namespace "jogador" não pode ser encontrado...` | "Qual é o nome do modelo, letra por letra?" |
| `ana.Gols = "7";` | CS0029: `Não é possível converter implicitamente tipo "string" em "int"` | "Gols é texto ou número?" |
| Atributo sem `;` | CS1002: `; esperado` | "Em que linha? O que falta no fim dela?" |
| Falta a chave do fim | CS1513: `} esperada` | "Quantas chaves abrem? Quantas fecham?" |
| Duas variáveis `ana` | CS0128: `Uma variável de local ou função denominada 'ana' já está definida neste escopo` | "Você copiou a ficha. Trocou o nome da variável?" |
| Classe escrita duas vezes | CS0101: `O namespace "<global namespace>" já contém uma definição para "Jogador"` | "Quantos modelos são necessários?" |
| Usou `ana.Posicao` sem criar o atributo | CS1061: `‘Jogador’ não contém uma definição para "Posicao"...` | "Esse campo existe na ficha em branco?" |
| `Jogador[] time = { "Ana", "Bia" };` | CS0029: `Não é possível converter implicitamente tipo "string" em "Jogador"` | "O vetor guarda nomes ou fichas?" |
| Apagou o vetor `nomes`, mas o `for` ainda usa `nomes.Length` | CS0103: `O nome "nomes" não existe no contexto atual` | "Em que linha? O que entra no lugar desse nome?" |
| Copiou um projeto para dentro da pasta de outro | CS8802: `Apenas uma unidade de compilação pode ter instruções de nível superior.`, junto com o CS0101 | "Quantos `Program.cs` há dentro desta pasta?" |

### Compilam, mas o resultado está errado

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| `Console.WriteLine(ana);` | `Jogador` | "Você quer a ficha ou um campo da ficha?" |
| `{time[i]}` no lugar de `{time[i].Nome}` | `10 - Jogador: 7 gols`, em todas as linhas | "Depois da posição, qual campo?" |
| `public string Nome;`, sem `= ""` | Funciona, com o aviso CS8618 | "O que o aviso pede?" |
| Na demonstração, trocou sem guardar: `fila[0] = fila[1]; fila[1] = fila[0];` | `0: Duda, 9 gols` e `1: Duda, 9 gols` | "Quando a primeira linha terminou, onde estava a Ana?" |
| `Jogador bia = ana;` | A Bia aparece duas vezes, e a Ana some | "Quantas vezes você escreveu `new`?" |
| Vetor com mais lugares que fichas | Mostra as fichas e para: `NullReferenceException` | "Na janela Locais, qual posição está com `null`?" |
| Copiou os limites da planilha | 70, 80 e 95 | "De onde veio este 70?" |
| Esqueceu o ano da PRENSA-08 | `0` no lugar do ano | "Em que ficha faltou uma linha?" |
| Mostrou o limite na coluna do ano | 80, 95 e 70 repetidos | "Leia em voz alta: da máquina i, o quê?" |
| `"Em manutencao"` no `if`, sem o acento | `Em manutenção: 0` | "O texto do `if` é igual ao da ficha, letra por letra?" |
