# Gabarito — Aula 11 (BE-A011) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 26/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_be_a011.py testar`).
>
> - Foram testados 45 programas (exemplos, pontos de partida, passos das atividades, soluções, testes e versões com erro). 38 compilaram; 7 não compilam, de propósito. Os que leem arquivo foram executados várias vezes, com o arquivo certo, com erro e sem o arquivo.
> - **Os códigos dos commits (por exemplo, `a00576e`) são diferentes em cada computador.**
>
> Soluções prontas: pasta `Codigo` (projetos C#).

---

## 1. AT01 — Ler o projeto de outra pessoa

A resposta depende do projeto lido. Para quem usou o `AT01_ProjetoParaLer`:

| O que eu li | Resposta |
|---|---|
| O tema e os três tipos | Uma cozinha: chef, confeiteira e garçom |
| O que é comum, e onde está | `Nome`, `Energia`, `GastarEnergia` e a promessa do `Agir`, em `Personagem.cs` |
| O dado que só um tipo tem | `Prato` (chef), `Camadas` (confeiteira) ou `Mesas` (garçom) |
| Quem gasta mais energia | O **garçom**, 40, na linha do `GastarEnergia(40)`. O chef gasta 30, e a confeiteira, `Camadas * 5` = 20 |

```text
HORA DE AGIR
- Ivo prepara moqueca e prova o sal
- Lina monta um bolo de 4 camadas
- Beto atende uma mesa: faltam 5

ENERGIA QUE SOBROU
- Ivo: 70
- Lina: 80
- Beto: 60
```

**A devolutiva é a leitura.** Se a pessoa que leu não achou o que é comum, o problema costuma ser o **N5** (a explicação) ou nomes pouco claros, e não a herança. Se ela disse "tem um `if` que pergunta o tipo", é o **N4**.

## 2. AT02 — O fiscal de JSON

| Arquivo | Passa? | O defeito | O programa para na linha | O conserto |
|---|---|---|---|---|
| A | **Sim** | | | |
| B | Não | Falta a vírgula, na linha **2** | 3 | `"Jogador": "Rafa",` |
| C | Não | O nome sem aspas, na linha 3 | 3 | `"Fase": 1,` |
| D | **Sim** | É uma lista, com dois objetos | | |
| E | Não | Vírgula sobrando, na linha **4** | 5 | `"Zerado": false` |
| F | Não | Vírgula no número, na linha 3 | 3 | `"Nota": 7.5,` |

```text
A: passa
B: parou na linha 3
C: parou na linha 3
D: passa
E: parou na linha 5
F: parou na linha 3
```

**Por que B e E param uma linha depois?** O programa lê da esquerda para a direita. Depois de `"Rafa"`, uma quebra de linha é permitida. Só quando aparece `"Fase"` ele tem certeza de que faltou a vírgula. No E é igual: depois da última vírgula ele espera outro dado, e encontra `}`.

**Quem marcou o D como errado** estranhou os colchetes. Pergunte: "o que está dentro deles?". São dois objetos com chaves. É uma lista.

**Quem marcou o A como errado** procurou defeito demais. Um dos seis está certo de propósito, e outro também.

O arquivo F aceita outra resposta: `"7,5"` entre aspas também **passa** no fiscal. Só que virou texto: não dá para somar.

## 3. AT03 — O jogo que lembra

Solução: `Codigo/AT03_JogoSalvo_solucao`.

| Passo | Resposta |
|---|---|
| 1 | Fase **4**, nas duas. A primeira vez não ficou guardada em lugar nenhum: a memória se apagou |
| 2 | O `saves.json`. Tudo em **uma** linha |
| 3 | **17** linhas |
| 4 | A Bia: **5**, **6** e **7**. Rafa: **10**. No `PassarDeFase`, quem já zerou não sobe |
| 5 | Sim. E o 99: o programa **não** desconfiou |

A tela da primeira execução do passo 4:

```text
JOGOS SALVOS
Bia     fase 5, zerado: False
Rafa    fase 10, zerado: True
Nina    fase 3, zerado: False
```

**Os números podem variar.** Quem executou uma vez a mais começa de outra fase. O que importa: sobe de um em um.

**Sobre o 99:** depois do `PassarDeFase`, aparece `fase 100`. Um arquivo de texto não protege nada. Quem conhece jogo entende na hora: é "hackear o save". A defesa é a classe recusar no construtor, como a `Servico` faz com 0 minuto.

## 4. AT04 — O save estragado

Solução: `Codigo/AT04_SaveEstragado_solucao`.

| Item | Resposta |
|---|---|
| 2 | `JsonException` (nome completo: `System.Text.Json.JsonException`); `8`; a vírgula falta na linha **8** do editor, depois de `"Rafa"` |
| 3 | Do **zero**. É a linha **9** |
| 6 | O arquivo ficou só com `[]`. Quem apagou foi o **nosso programa**: a lista estava vazia, e o `WriteAllText` gravou por cima |
| 8 | **Dois.** Dá para consertar o `saves_com_erro.json`, que tem os três jogadores |
| 11 | As moedas ficam sempre em **10**. No arquivo elas estão |
| 12 | O **construtor** |

**A regra do dia:** volta do arquivo o que **o construtor recebe**.

O construtor consertado:

```csharp
public JogoSalvo(string jogador, int fase, bool zerado, int moedas)
{
    Jogador = jogador;
    Fase = fase;
    Zerado = zerado;
    Moedas = moedas;
}
```

**A conta da linha confunde.** O defeito está na linha 8 do editor (falta a vírgula **no fim** dela). O programa só percebe na 9. O `LineNumber` diz 8, porque conta do zero, e isso dá 9. A coincidência do "8" engana: refaça com a turma, linha por linha.

**Quem terminar antes**, com o arquivo apagado:

```csharp
catch (FileNotFoundException)
{
    Console.WriteLine("Primeira vez: ainda não há jogo salvo.");
}
```

```text
Primeira vez: ainda não há jogo salvo.
JOGOS SALVOS
```

Nessa execução o arquivo nasce com `[]`, porque a lista está vazia.

<div style="break-before: page"></div>

## 5. AT05 — A oficina não esquece

Soluções completas: `Codigo/Turno_X` (quem fez o cartão X) e `Codigo/Turno_Y` (cartão Y). O `ordens.json` de cada pasta é o que a Parte A grava.

#### Preparação

**3.** `Equipamento` é uma classe **abstrata**. O programa não consegue fazer `new Equipamento(...)` quando lê. Foi testado: gravar, até grava; na leitura para, com `Deserialization of interface or abstract types is not supported`.

#### Parte A

| | `OrdemDeServico` | `OrdemGravada` |
|---|---|---|
| Tem métodos? | Sim | Não, só o construtor |
| O `Equipamento` é… | um objeto | um texto, o nome |
| Serve para… | trabalhar | ir para o arquivo e voltar |

```csharp
public void Gravar(List<OrdemDeServico> ordens)
{
    List<OrdemGravada> fichas = ordens.Select(ordem => FazerFicha(ordem)).ToList();
    string texto = JsonSerializer.Serialize(fichas, formato);
    File.WriteAllText(Caminho, texto);
}
```

A tela é a da Aula 10, com `10 ordens gravadas.` no fim. O arquivo tem 130 linhas no cartão X.

#### Parte B

```csharp
public List<OrdemDeServico> Carregar(List<Equipamento> equipamentos)
{
    string texto = File.ReadAllText(Caminho);
    List<OrdemGravada> fichas = JsonSerializer.Deserialize<List<OrdemGravada>>(texto, formato)
        ?? new List<OrdemGravada>();

    return fichas.Select(ficha => RefazerOrdem(ficha, equipamentos)).ToList();
}
```

| Item | Resposta |
|---|---|
| 1 | **Sim.** O `ordens.json` foi no commit |
| 3 | Porque o `Status` tem `private set`, e porque assim as regras da ordem continuam valendo: só se conclui o que foi iniciado |
| 5 (T1) | **Nada** mudou na tela. As ordens vieram do **arquivo** |

No nosso gabarito, saem 55 linhas do `Program.cs` e entra uma: de 244 para 190. As telas das Partes A e B foram comparadas linha por linha, nos cartões X e Y: são iguais.

**Quem deixou uma `ordem101` para trás** recebe CS0103, com o nome da variável. Era alguma consulta da Aula 10 que usava a variável direto. Troque pela lista.

#### Parte C

```csharp
Console.WriteLine();
Console.Write("Antes de fechar: que ordem foi concluída? (0 para nenhuma) ");
int numero = Convert.ToInt32(Console.ReadLine());

if (numero > 0)
{
    try
    {
        ordens.First(ordem => ordem.Numero == numero).Concluir();
    }
    catch (InvalidOperationException recusa)
    {
        Console.WriteLine(recusa.Message);
    }
}
```

| Teste | Cartão X | Cartão Y |
|---|---|---|
| T2: minutos que faltam, antes da 108 | 310 | 325 |
| T2: ao abrir de novo | **270** | **285** |
| T3 | A 105 está **Aberta** | Igual |

**6.** Quem escreveu a frase foi a própria dupla, na classe `OrdemDeServico`, quando fez o `Concluir` recusar (Aula 4). A regra estava lá, esperando.

**Digitaram 999?** O `First` não acha, e a tela mostra `Sequence contains no matching element`. Também é uma `InvalidOperationException`: por isso o `catch` pega. O programa não cai, mas a frase está em inglês. Quem quiser melhorar pergunta antes, com o `Any`, da seção 14 da Aula 10.

**A primeira tela ainda mostra 310.** Está certo: a pergunta vem no fim. O efeito aparece quando o programa abre de novo. É a prova de que veio do arquivo.

<div style="break-before: page"></div>

#### Parte D

```csharp
List<OrdemDeServico> ordens = new List<OrdemDeServico>();

try
{
    ordens = arquivo.Carregar(equipamentos);
}
catch (JsonException erro)
{
    Console.WriteLine($"O ordens.json parou na linha {erro.LineNumber + 1}. Ficou uma cópia em ordens_com_erro.json.");
    arquivo.GuardarCopia();
}
```

| Item | Resposta |
|---|---|
| 2 | `JsonException` |
| 4 (T4) | O programa **não** caiu. As ordens **não** se perderam: estão no `ordens_com_erro.json` |

A linha é a **44** nos dois cartões: o número 104 está na 43, e o programa só percebe na seguinte.

**Sem o `GuardarCopia`,** a tela é quase igual, e o `ordens.json` vira `[]`. Se a dupla esqueceu, a cópia da área de trabalho salva o dia. Faça-os perceber: "e se fosse o arquivo da oficina de verdade?".

**Terminou: a ordem 107.** Mudam as respostas **1, 2 e 3**: ela sai da lista das pendentes e da fila, e faltam 50 minutos a menos. A 4 e a 5 não mudam: a ordem continua sendo da Carla e já tinha técnica.

#### O Git da dupla

A execução real, com duas pessoas fictícias, em duas pastas do mesmo computador:

```text
> git commit -m "Ordens gravadas em JSON"
[main a00576e] Ordens gravadas em JSON
 4 files changed, 232 insertions(+), 1 deletion(-)
```

```text
> git commit -m "Ordens carregadas do arquivo"
[main a956873] Ordens carregadas do arquivo
 2 files changed, 6 insertions(+), 57 deletions(-)
```

```text
> git log --oneline
152e9e7 Arquivo com erro não derruba o programa
c13e801 Conclusão da ordem antes de fechar
a956873 Ordens carregadas do arquivo
a00576e Ordens gravadas em JSON
af1299b A pergunta da outra dupla
```

Se uma pessoa concluiu uma ordem só para testar, depois do último commit, o `git pull` é recusado:

```text
> git pull
error: Your local changes to the following files would be overwritten by merge:
	ordens.json
Please commit your changes or stash them before you merge.
Aborting
```

O `git restore ordens.json` volta o arquivo para o último commit. Depois, o `git pull` funciona. **Atenção:** o `restore` joga fora o que mudou naquele arquivo. Aqui, era só um teste.

## 6. AT06 — A tabela que veio de outro programa

Solução: `Codigo/AT06_TabelaDoCampeonato_solucao`.

| Item | Resposta |
|---|---|
| 1 | `Nome` é texto (`string`). `Pontos`, `Vitorias` e `Saldo` são números inteiros (`int`). O saldo pode ser negativo |
| 5 | **Nenhuma:** foi um tipo anônimo. Ele só vai para o arquivo, e ninguém precisa carregar de volta |

```csharp
string lido = File.ReadAllText(caminho);
List<TimeNaTabela> times = JsonSerializer.Deserialize<List<TimeNaTabela>>(lido)
    ?? new List<TimeNaTabela>();

List<TimeNaTabela> tabela = times
    .OrderByDescending(time => time.Pontos)
    .ThenByDescending(time => time.Saldo)
    .ToList();
```

```csharp
var lideres = tabela.Take(3).Select(time => new { time.Nome, time.Pontos }).ToList();
```

```json
[
  {
    "Nome": "Onda Verde",
    "Pontos": 24
  },
  {
    "Nome": "Pedra Branca",
    "Pontos": 24
  },
  {
    "Nome": "Raio Azul",
    "Pontos": 21
  }
]
```

**Quem usou dois `OrderByDescending`** em seguida arrumou a tabela só pelo saldo: o segundo desfaz o primeiro. O `ThenByDescending` só decide os empates.

**Acento no arquivo.** Se alguém gravar a tabela inteira, aparece `Trov\u00E3o`. O arquivo está certo: é o "ã" em código. Para sair com acento, veja o `Encoder` no Material Teórico, seção 12.

## 7. AT07 — O que vai em cada lacuna

| Passo | Lacunas, na ordem |
|---|---|
| 1 | `Select`; `FazerFicha`; `Serialize`; `WriteAllText`; `texto` |
| 2 | `Gravar`; `Count` |
| 3 | `ReadAllText`; `Deserialize`; `formato`; `RefazerOrdem`; `ToList` |
| 4 | `Carregar`; `equipamentos` |
| 5 | `ReadLine`; `0`; `Numero`; `Concluir`; `Message` |
| 6 | `arquivo`; `JsonException`; `1`; `GuardarCopia` |

<div style="break-before: page"></div>

## 8. Os erros testados e as perguntas que podem surgir

| Situação | O que aparece |
|---|---|
| Faltou `using System.Text.Json;` | CS0103, com `JsonSerializer`; no `catch`, CS0246, com `JsonException` |
| Faltou `using SA1_CadastroDaOficina.Arquivos;` | CS0246, com `ArquivoDeOrdens`, duas vezes |
| Criou a lista `saves` duas vezes (AT03) | CS0128; dentro do `try`, CS0136 |
| Sobrou um `new JogoSalvo` com três dados (AT04) | CS7036: falta o argumento `moedas` |
| Criou o `arquivo` depois de usar | CS0841: não é possível usar a variável antes de declará-la |
| Sem o `?? new List<JogoSalvo>()` | Compila, com os avisos CS8600 e CS8602 |
| Só dois `../` | `FileNotFoundException`, com o caminho terminando em `\bin\saves.json` |
| `Deserialize<JogoSalvo>`, e o arquivo é uma lista | `JsonException`: `could not be converted to`… |
| `"Fase": "4"`, com aspas | `JsonException`, com `Path: $[0].Fase` |
| `"fase": 4`, com minúscula | **Nenhum erro.** A fase volta como 0 e aparece `fase 1` |
| O arquivo ficou vazio | `JsonException`: `does not contain any JSON tokens` |
| Parâmetro `nome` para a propriedade `Jogador` | `InvalidOperationException`: `Each parameter in the deserialization constructor`… |
| `Serialize(ordens, formato)`, no lugar das fichas | Compila e grava um arquivo com as máquinas inteiras dentro. A volta não funciona |
| `Carregar` sem o `formato` | `JsonException`, com `Path: $[0].Status`: ele não conhece `"Concluida"` |
| `Gravar` sem o `formato` | Tudo numa linha, `"Status":2` e `\u00F3` |
| Só Enter, na pergunta do fim do turno | `FormatException`: `was not in a correct format`. As mudanças daquela vez não são gravadas |
| `"Minutos": 0` no arquivo | `ArgumentException`: `Tempo inválido no serviço Trocar a correia do motor: 0 min. Use 1 ou mais.` |
| Máquina que não está no cadastro | `InvalidOperationException`: `Sequence contains no matching element` |

**Se alguém perguntar:**

- **Por que não gravar em texto simples, como em Lógica?** Dá. Só que alguém teria que escrever o código que separa cada pedaço na volta. O JSON é uma regra que todo mundo já conhece, e o C\# já sabe ler.
- **E o Excel ou o CSV?** São bons para uma tabela. A ordem tem uma lista **dentro** dela, a dos serviços. Uma tabela não comporta isso sem repetir linhas.
- **O arquivo aparece no Gerenciador de Soluções sozinho?** Aparece, porque está na pasta do projeto. Se demorar, clique em **Atualizar** na barra dessa janela.
- **O `catch (JsonException)` pega tudo?** Não, e é bom que não pegue. Máquina que não existe e serviço com 0 minuto param o programa com outra exceção. A dupla que terminou cedo pode tratar também.
- **Por que `private set` e mesmo assim volta?** Quem entrega o valor é o construtor, que está dentro da classe.
- **E se duas pessoas abrirem o programa ao mesmo tempo?** A última que fechar grava por cima da outra. Arquivo não resolve isso. É um dos motivos do banco de dados, na SA4.
- **Precisa instalar alguma coisa?** Não. O `System.Text.Json` vem com o .NET. Na internet aparece muito o Newtonsoft.Json, que é um pacote à parte.
- **JSON é do JavaScript?** Nasceu de lá: a sigla é *JavaScript Object Notation*. Hoje é de todas as linguagens.

## 9. Material Teórico, seção 18 — Verifique o que aprendeu

1. A tela. O mapa aparece como `False`:

```text
corda: 2 kg, raro: False
mapa: 1 kg, raro: False
Não deu para ler: linha 1
```

2. O **construtor** não recebe `raro`. Conserte: `public Item(string nome, int peso, bool raro)`, com `Raro = raro;`.
3. Que é uma **lista**: `List<Item>`.
4. Falta a **vírgula** entre `"bússola"` e `"Peso"`.
5. `{ "Nome": "lanterna", "Peso": 3, "Raro": false }`
6. O computador conta as linhas a partir do **zero**, e o editor, do 1.
7. O erro some da tela, mas não do mundo. Ninguém sabe que deu errado, e o programa pode gravar por cima dos dados.
8. A ordem guarda um `Equipamento`, que é abstrato: não dá para refazer na leitura. A ficha só tem dados simples, e o nome da máquina basta para achar no cadastro.
9. Qualquer pessoa entende `"Concluida"`. O `2` depende da posição no `enum`: se a lista mudar, o arquivo antigo passa a dizer outra coisa.
10. **Não.** O arquivo é texto aberto e vai para o GitHub com o código. Senha tem outro lugar, que vamos ver na SA4.
