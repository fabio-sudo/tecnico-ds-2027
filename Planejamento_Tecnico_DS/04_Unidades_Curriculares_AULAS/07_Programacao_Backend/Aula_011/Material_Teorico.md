# Aula 11 — Material teórico: o programa que não esquece

**Programação Back-End (BE) · SA2 — Uma oficina, muitos equipamentos**

> Empresa, pessoas, times e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 26/12/2026. As telas do console e do Visual Studio são as reais.

## 1. O programa esquece

Você jogou, passou de fase e desligou o videogame **sem salvar**. No dia seguinte, está na fase de antes. O nosso programa faz isso todo dia: as ordens que alguém concluiu na oficina somem quando a janela fecha.

<img src="img/esquece_e_lembra.png" alt="Em cima, sem arquivo: hoje a Bia passa para a fase 4, a memória some quando o programa fecha, e amanhã ela está na fase 3. Embaixo, com arquivo: o programa grava no saves.json e, amanhã, carrega. Ela está na fase 4" width="600">

As variáveis e as listas moram na **memória**, que se apaga. O **arquivo** fica no disco. Hoje, o programa faz duas coisas novas: **grava** antes de fechar e **carrega** quando abre.

Em Lógica você já gravou relatório em texto. A diferença: aquele texto era para uma **pessoa** ler. Hoje, o arquivo é para o **programa** ler de volta.

## 2. JSON: a ficha que pessoas e programas leem

**JSON** (lê-se "jeisson") é um jeito combinado de escrever dados em texto. Olhe um:

<img src="img/partes_do_json.png" alt="Um arquivo JSON com as partes marcadas. Colchetes: uma lista. Chaves: um objeto. Jogador, dois-pontos, Bia: texto, sempre entre aspas duplas. Fase, dois-pontos, 3: número, sem aspas. Zerado, dois-pontos, false: true ou false; no último, sem vírgula. Vírgula depois da chave: vem outro depois" width="600">

Só há dois desenhos para aprender:

- **`{ }` é um objeto.** Dentro, os dados dele: o nome, dois-pontos e o valor.
- **`[ ]` é uma lista.** Dentro, um item depois do outro.

Dá para misturar. Uma ordem de serviço é um objeto. Dentro dela, `"Servicos"` é uma lista de objetos.

Os valores têm poucos tipos:

| No JSON | Exemplo | No C\# |
|---|---|---|
| Texto | `"PRENSA-08"` | `string` |
| Número | `90` ou `7.5` | `int`, `double`, `decimal` |
| Verdadeiro ou falso | `true`, `false` | `bool` |
| Objeto | `{ "Minutos": 40 }` | um objeto de uma classe |
| Lista | `[ ... ]` | `List<...>` |
| Nada | `null` | `null` |

Repare que **não existe data** nessa tabela. No JSON, data vai como texto.

## 3. Cinco regras, e o computador não perdoa

1. O nome do dado vai entre **aspas duplas**: `"Fase"`.
2. Texto vai entre aspas duplas. Número e `true`/`false`, sem aspas.
3. Entre um dado e o próximo, **vírgula**.
4. Depois do **último**, não vai vírgula.
5. Número quebrado usa **ponto**: `7.5`. A vírgula já tem outro trabalho.

Os espaços e as linhas são só para nós. Tudo numa linha ou um dado por linha: para o programa, é o mesmo arquivo.

O Visual Studio ajuda. Abra o arquivo `.json` com dois cliques:

<img src="img/vs_virgula_esquecida.png" alt="O arquivo saves.json aberto no Visual Studio. 1: na linha 8, Jogador, Rafa, sem a vírgula, com um risquinho verde no fim. 2: no rodapé do editor, 0 erros e 1 aviso" width="520">

Em `1`, o risquinho verde mostra **onde falta** a vírgula. Em `2`, o rodapé conta: um aviso. É aviso, e não erro, porque um arquivo de dados não impede o programa de compilar. O problema só aparece quando o programa **lê**.

> **Dica para achar o defeito.** Muitas vezes, o programa só percebe na linha seguinte. Ele lê `"Jogador": "Rafa"`, espera uma vírgula, passa para a linha de baixo e encontra outro nome. Olhe a linha indicada **e a de cima**.

## 4. Onde o arquivo mora

O programa não executa na pasta onde você vê o `Program.cs`. Ele executa lá embaixo, em `bin\Debug\net10.0`:

<img src="img/tres_pastas.png" alt="As pastas, uma dentro da outra: AT03_JogoSalvo, a pasta do projeto; bin; Debug; net10.0, onde o programa executa. Ao lado, três setas para cima, cada uma com ponto, ponto, barra" width="560">

`../` quer dizer "suba uma pasta". Três vezes, e chegamos à pasta do projeto:

```csharp
string caminho = "../../../saves.json";
```

Por que não deixar o arquivo em `net10.0`? Porque a pasta `bin` é lixo de compilação: o Git ignora, e qualquer um pode apagar. Dado que importa mora no projeto. Lá ele aparece no **Gerenciador de Soluções** e vai para o GitHub:

<img src="img/vs_arquivo_no_projeto.png" alt="Visual Studio. À esquerda, o saves.json aberto, com três jogadores. À direita, no Gerenciador de Soluções, o saves.json marcado com 1, embaixo do Program.cs" width="600">

> Isto serve para **estudar e desenvolver**. Um programa instalado na fábrica não tem três pastas para subir. Na SA4, as ordens vão morar num banco de dados.

## 5. Gravar: dois passos

<img src="img/ida_e_volta.png" alt="Gravar: a lista de objetos vira um texto com Serialize, e o texto vai para o arquivo com WriteAllText. Carregar: o arquivo vira texto com ReadAllText, e o texto vira lista de objetos com Deserialize. Embaixo: JsonSerializer cuida do texto, File cuida do arquivo" width="600">

```csharp
using System.Text.Json;
```

```csharp
string texto = JsonSerializer.Serialize(saves);
File.WriteAllText(caminho, texto);
```

- **`Serialize`** transforma os objetos em texto JSON. Em português, dizemos **serializar**.
- **`WriteAllText`** põe o texto no arquivo. Se o arquivo não existe, cria. Se existe, **troca tudo** pelo texto novo.

Execute este programa inteiro. Ele nem usa arquivo, para você ver só o texto:

<!-- programa: so_o_texto -->
```csharp
using System.Text.Json;

Carta carta = new Carta("Bia", 7, true);
Console.WriteLine(JsonSerializer.Serialize(carta));

class Carta
{
    public string Nome { get; private set; }
    public int Gols { get; private set; }
    public bool Titular { get; private set; }

    public Carta(string nome, int gols, bool titular)
    {
        Nome = nome;
        Gols = gols;
        Titular = titular;
    }
}
```

```text
{"Nome":"Bia","Gols":7,"Titular":true}
```

Os nomes do JSON são os nomes das **propriedades** da classe. Vai para o texto o que é `public` para ler. O que é `private` fica de fora.

## 6. Um dado por linha

O texto saiu todo numa linha. Para uma pessoa ler, peça a formatação:

```csharp
JsonSerializerOptions formato = new JsonSerializerOptions();
formato.WriteIndented = true;

string texto = JsonSerializer.Serialize(saves, formato);
```

```json
[
  {
    "Jogador": "Bia",
    "Fase": 4,
    "Zerado": false
  },
```

`WriteIndented` quer dizer "escreva com recuo". Além de ajudar a ler, ajuda o **Git**: mudou uma fase, muda uma linha no `diff`.

## 7. Carregar: o caminho de volta

```csharp
string lido = File.ReadAllText(caminho);
List<JogoSalvo> saves = JsonSerializer.Deserialize<List<JogoSalvo>>(lido)
    ?? new List<JogoSalvo>();
```

- **`ReadAllText`** lê o arquivo inteiro e devolve um texto.
- **`Deserialize`** transforma o texto em objetos. Entre `<` e `>`, você diz **o que está escrito** ali: uma lista de `JogoSalvo`. O arquivo começa com `[`? Então é lista.
- **`??`** quer dizer "e, se não vier nada, use isto". Um arquivo pode ter só a palavra `null`. Sem as duas interrogações, o Visual Studio avisa (`CS8600`).

O programa completo fica assim: carrega, trabalha, grava. Na próxima vez, começa de onde parou.

## 8. Volta do arquivo o que o construtor recebe

O jogo ganhou moedas. A classe tem a propriedade `Moedas`, o arquivo tem `"Moedas": 10`, e, mesmo assim, o objeto volta com zero. Por quê?

<img src="img/o_que_volta.png" alt="À esquerda, o saves.json com Jogador, Fase, Zerado e Moedas 10. No meio, o construtor, que recebe string jogador, int fase e bool zerado: as moedas batem na porta e não têm lugar. À direita, o objeto: Bia, fase 5, False e 0 moedas" width="600">

Quem monta o objeto é o **construtor**. O `Deserialize` olha o que ele pede, procura no arquivo os dados com o mesmo nome e entrega. O construtor não pede moedas? Então ninguém entrega. As nossas propriedades têm `private set`, e o `Deserialize` respeita: ele não entra por outra porta.

O conserto é no construtor:

```csharp
public JogoSalvo(string jogador, int fase, bool zerado, int moedas)
```

> **Regra da aula:** volta do arquivo o que o construtor recebe.

Três detalhes que economizam tempo:

- O nome do **parâmetro** é o da **propriedade**, com a primeira letra minúscula: `Fase` e `int fase`. Se o parâmetro se chamar `nivel`, o programa para, com uma `InvalidOperationException`.
- O nome **no arquivo** é igual ao da propriedade, com a maiúscula. Escreveu `"fase"` à mão? O programa **não** reclama: a fase volta como zero.
- **O construtor continua mandando.** Se ele tem um `throw` para valor sem sentido, o arquivo com valor sem sentido também é recusado.

## 9. O arquivo com erro

Um arquivo fica fora do programa. Alguém abre, mexe, apaga uma vírgula. Aí:

<img src="img/vs_excecao_json.png" alt="Visual Studio parado na linha do Deserialize. Na janela Exceção Sem Tratamento, marcada com 1: System.Text.Json.JsonException, is invalid after a value, LineNumber 8" width="620">

A exceção tem nome, **`JsonException`**, e diz onde parou. Cuidado com a conta: o computador começa do **zero**. `LineNumber: 8` é a linha **9** do editor.

Um programa bom não cai por causa disso. Você já leu `try` e `catch` na Aula 3. Hoje, você escreve:

<img src="img/arquivo_com_erro.png" alt="O ordens.json entra no try, tente carregar. Se leu tudo, as dez ordens na tela. Se não leu, o catch: a linha do erro, uma cópia e a vida segue. Embaixo: o programa não cai, e ninguém perde o que estava no arquivo" width="580">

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
    File.Copy(caminho, "../../../saves_com_erro.json", true);   // guarda uma cópia
}
```

**Por que a cópia?** Sem ela, o programa segue com a lista vazia e, no fim, grava. O `WriteAllText` troca tudo. O arquivo, que só tinha uma vírgula faltando, vira `[]`. O programa não caiu e **apagou os dados**. Isso é pior do que cair.

> **Três coisas num bom `catch`:** avisa com uma frase que a pessoa entende, diz onde está o problema e não perde nada. Um `catch` vazio só esconde o erro.

E o arquivo que **não existe**? É outra exceção, a `FileNotFoundException`. Ela pode ter o `catch` dela, logo abaixo do primeiro.

## 10. Da ordem para a ficha

Na oficina, dá para gravar a lista `ordens` direto? Gravar, até dá. O problema é a volta:

- dentro da `OrdemDeServico` mora um **`Equipamento`**, que é uma classe **abstrata**. O `Deserialize` teria que fazer `new Equipamento(...)`, e isso não existe. Ele para, com uma `NotSupportedException`;
- a máquina já está no cadastro. Se o arquivo criasse outra PRENSA-08, haveria **duas**.

A saída é a mesma de qualquer oficina: para o arquivo não vai a máquina, vai o **nome dela**. A ordem vira uma **ficha**:

<img src="img/ordem_vira_ficha.png" alt="A OrdemDeServico, com o objeto PRENSA-08, os serviços e as regras Iniciar e Concluir, passa pelo FazerFicha e vira a OrdemGravada, só com dados, que vai para o ordens.json. Na volta, a ordem é refeita: nasce, recebe os serviços, Iniciar se não está Aberta, Concluir se está Concluída" width="600">

| | `OrdemDeServico` | `OrdemGravada` |
|---|---|---|
| Para quê | Trabalhar | Viajar para o arquivo |
| O equipamento | O objeto | Só o nome |
| Regras | Tem: `Iniciar`, `Concluir` | Não tem nenhuma |
| O construtor recebe | Número e equipamento | Os cinco dados |

**E a volta?** A ordem é refeita **pelos métodos dela**: nasce Aberta, recebe os serviços, é iniciada e, se for o caso, concluída. Ninguém muda o status por fora. As regras da SA1 continuam valendo.

Procurar a máquina pelo nome é uma pergunta para a lista:

```csharp
Equipamento maquina = equipamentos.First(equipamento => equipamento.Nome == ficha.Equipamento);
```

O **`First`** devolve o primeiro que responde sim. Se ninguém responde, ele para o programa.

> **No mercado**, uma classe como a `OrdemGravada` se chama **DTO**, do inglês *data transfer object*: objeto para levar dados. Você vai encontrar o nome de novo na SA4.

## 11. Uma classe para cuidar do arquivo

O `Program.cs` não precisa saber que existe JSON. Ele pede: "carregue", "grave". Quem sabe **como** é a `ArquivoDeOrdens`:

```csharp
ArquivoDeOrdens arquivo = new ArquivoDeOrdens("../../../ordens.json");
List<OrdemDeServico> ordens = arquivo.Carregar(equipamentos);
```

```csharp
arquivo.Gravar(ordens);
```

Três métodos públicos: `Gravar`, `Carregar` e `GuardarCopia`. Dois privados: `FazerFicha` e `RefazerOrdem`, que são o jeito de trabalhar dela.

**O ganho é para depois.** Quando as ordens forem para o banco de dados, troca-se essa classe. O `Program.cs` quase não muda.

## 12. Três ajustes no formato

O construtor da `ArquivoDeOrdens` prepara o `formato`. Já está pronto; você só precisa saber para que serve cada linha:

| Linha | Sem ela | Com ela |
|---|---|---|
| `formato.WriteIndented = true;` | Tudo numa linha | Um dado por linha |
| `formato.Encoder = JavaScriptEncoder.Create(UnicodeRanges.All);` | `"Trocar o \u00F3leo"` | `"Trocar o óleo"` |
| `formato.Converters.Add(new JsonStringEnumConverter());` | `"Status": 2` | `"Status": "Concluida"` |

O `\u00F3` é o "ó" escrito em código. O programa entende os dois jeitos; a pessoa, só um. E o `2` é a posição na lista do `enum`: se alguém puser um status novo no meio, os arquivos antigos passam a mentir. O nome não tem esse problema.

**Quem grava e quem lê usam o mesmo `formato`.** Se o `Gravar` usa e o `Carregar` esquece, o programa não reconhece o `"Concluida"` e para.

## 13. Dois programas, um arquivo

O JSON não serve só para o programa conversar com ele mesmo amanhã. O sensor da PRENSA-02 gravou as leituras da manhã. O programa do sensor é **outro**, talvez em outra linguagem. O nosso só recebe o arquivo:

```json
[
  { "Hora": "06:00", "Temperatura": 58 },
  { "Hora": "07:00", "Temperatura": 71 },
```

Criamos uma classe com os mesmos nomes, `Leitura`, carregamos e perguntamos com o `Where` da Aula 10:

```text
Leituras: 6
09:00  83 °C, acima de 80
11:00  86 °C, acima de 80
```

E respondemos com outro arquivo, feito com um tipo anônimo:

```csharp
var resumo = new { Maquina = "PRENSA-02", Leituras = leituras.Count, Acima = acima.Count };
```

```json
{
  "Maquina": "PRENSA-02",
  "Leituras": 6,
  "Acima": 2
}
```

O tipo anônimo é bom para **gravar**. Para **ler**, você precisa de uma classe com nome, para escrever entre `<` e `>`. O projeto está em `Codigo_Fonte/Exemplo_LeiturasDaPrensa`.

## 14. Um arquivo que não é seu

Recebeu um JSON pronto e vai criar a classe? Siga a ordem:

1. Começa com `[`? O tipo é `List<...>`. Começa com `{`? É um objeto só.
2. Cada nome vira uma **propriedade**, com a mesma escrita.
3. Olhe o valor para escolher o tipo: aspas, `string`; sem ponto, `int`; com ponto, `double`; `true` ou `false`, `bool`.
4. O **construtor** recebe todos.
5. Não precisa de algum dado? Deixe de fora: o `Deserialize` ignora o que a classe não tem.

E um cuidado: **não confie**. Qualquer pessoa abre um arquivo de texto e muda uma fase para 99. Nunca guarde senha nem dado pessoal de alguém num JSON do projeto: ele vai para o GitHub junto com o código.

## 15. Erros comuns

| O que aparece | Por quê | O que fazer |
|---|---|---|
| `CS0103`: o nome `JsonSerializer` não existe no contexto atual | Faltou o `using` | `using System.Text.Json;` no alto |
| `CS0246`: o nome do tipo `JsonException` não pode ser encontrado | O mesmo, no arquivo que tem o `catch` | O mesmo `using` |
| Avisos `CS8600` e `CS8602`: possível valor nulo | O `Deserialize` pode devolver `null` | `?? new List<...>()` |
| `JsonException`, com `is invalid after a value` | Falta uma vírgula | A linha é `LineNumber` + 1; olhe também a de cima |
| `JsonException`, com `trailing comma` | Vírgula sobrando no último | Apague |
| `JsonException`, com `could not be converted to`… | O tipo não combina: `"4"` entre aspas onde é número, ou um objeto onde o arquivo tem lista | O `Path` diz qual é o dado |
| `JsonException`, com `does not contain any JSON tokens` | O arquivo está vazio | Ponha pelo menos `[]` |
| `FileNotFoundException` | O caminho está errado, ou o arquivo ainda não existe | Conte os `../`; olhe no Gerenciador de Soluções |
| O dado volta como `0` ou `False`, sem erro | O construtor não recebe, ou o nome no arquivo está diferente | Compare os nomes, letra por letra |
| `InvalidOperationException`, com `deserialization constructor` | O parâmetro tem nome diferente da propriedade | `Jogador` e `string jogador` |
| `NotSupportedException`, com `abstract types` | Tentei carregar uma classe abstrata | Use uma ficha só com dados |
| O arquivo ficou só com `[]` | O `catch` não guardou cópia, e o programa gravou por cima | `File.Copy` **dentro** do `catch` |

## 16. Onde isso aparece na indústria

- **Aplicativos e sites.** Quando o aplicativo do ônibus mostra os horários, ele recebeu um JSON de um servidor. Na SA4, o servidor vai ser o seu.
- **Máquinas e sensores.** Muitos equipamentos mandam as leituras em JSON para o sistema da fábrica.
- **Configurações.** Vários programas guardam as preferências em arquivos `.json`. O Visual Studio Code é um deles.
- **Linguagens diferentes.** Quem grava em Python e quem lê em C\# se entendem, porque a regra do JSON é uma só.

## 17. Resumo e palavras novas

- `{ }` é um objeto. `[ ]` é uma lista. O último não leva vírgula.
- Gravar: `Serialize` e `WriteAllText`. Carregar: `ReadAllText` e `Deserialize`.
- Volta do arquivo o que o construtor recebe.
- Arquivo com erro: avise, diga a linha e guarde uma cópia.
- O que tem regra não viaja: viaja a ficha, só com dados.
- Uma classe cuida do arquivo. O resto do programa só pede.

| Palavra | O que quer dizer |
|---|---|
| JSON | Um jeito combinado de escrever dados em texto |
| Serializar | Transformar objetos em texto |
| Desserializar | Transformar o texto em objetos |
| Persistir | Guardar os dados onde eles não se apagam |
| `JsonException` | O erro de quem não conseguiu ler o JSON |
| Ficha (DTO) | Uma classe só com dados, feita para viajar |

## 18. Verifique o que aprendeu

Leia o programa: é a mochila de um jogo. O texto JSON está dentro dele, entre três aspas.

<!-- programa: mochila -->
```csharp
using System.Text.Json;

string texto = """
[ { "Nome": "corda", "Peso": 2, "Raro": false },
  { "Nome": "mapa", "Peso": 1, "Raro": true } ]
""";

List<Item> mochila = JsonSerializer.Deserialize<List<Item>>(texto) ?? new List<Item>();

foreach (Item item in mochila)
{
    Console.WriteLine($"{item.Nome}: {item.Peso} kg, raro: {item.Raro}");
}

try
{
    JsonSerializer.Deserialize<List<Item>>("[ { \"Nome\": \"bússola\" \"Peso\": 1 } ]");
}
catch (JsonException erro)
{
    Console.WriteLine($"Não deu para ler: linha {erro.LineNumber + 1}");
}

class Item
{
    public string Nome { get; private set; }
    public int Peso { get; private set; }
    public bool Raro { get; private set; }

    public Item(string nome, int peso)
    {
        Nome = nome;
        Peso = peso;
    }
}
```

1. O que aparece na tela? Cuidado com o mapa.
2. O mapa é raro no texto. Por que o objeto não sabe disso? Conserte.
3. O texto começa com `[`. O que isso diz sobre o tipo entre `<` e `>`?
4. No texto da bússola, qual é o defeito?
5. Escreva o JSON de **um** item só: uma lanterna, de 3 kg, que não é rara.
6. Por que se soma 1 ao `LineNumber`?
7. Um colega escreveu um `catch` vazio "para o programa não cair". Que problema isso traz?
8. Por que a oficina grava `OrdemGravada`, e não `OrdemDeServico`?
9. O arquivo tem `"Status": 2`. Por que `"Status": "Concluida"` é melhor?
10. Um colega quer guardar a senha do sistema no `config.json` do projeto. O que você diria?
