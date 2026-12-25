# Gabarito — Aula 2 (BE-A002) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 25/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_be_a002.py testar`).
>
> - Foram testados 64 programas (exemplos, pontos de partida, demonstração, passos das atividades, soluções e versões com erro). 44 compilaram com 0 erros, e 1 deles para no meio de propósito; 20 não compilam, também de propósito (seção 8).
> - **Os códigos dos commits (por exemplo, `4934ee1`) são diferentes em cada computador.**
>
> Soluções prontas: pasta `Codigo` (projetos C\#).

---

## 1. AT01 — O método longe da ficha

| Pergunta | Resposta |
|---|---|
| 1. Classe e objetos | A classe é `Jogador`. Os objetos são `ana` e `bia` |
| 2. Recebe e devolve | Recebe um número inteiro (os gols). Devolve o número mais 1 |
| 3. Gols no fim | Ana **9**, Bia **4** |
| 4. Com o engano | A Bia fica com **10**: são os 9 da Ana, mais 1 |
| 5. O programa avisa? | **Não.** Ele compila e executa |
| 6. O método sabe de quem é? | **Não.** Ele só recebe um número. Quem escolhe de quem pegar e onde guardar é a linha que chama |

```text
10 - Ana: 9 gols
4 - Bia: 4 gols
```

Com a linha da pergunta 4:

```text
10 - Ana: 9 gols
4 - Bia: 10 gols
```

**Se a resposta da 4 for 8:** o aluno usou os 7 gols do começo. A chamada da Bia vem **depois** das duas da Ana.

## 2. AT02 — A ficha que responde

| Nº | A chamada | Quem trabalha? | Faz ou responde? | O que acontece |
|---|---|---|---|---|
| 1 | `bia.MarcarGol();` | Bia | Faz | Gols: de 3 para 4 |
| 2 | `ana.Apresentar();` | Ana | Responde | "10, Ana, 7 gols" |
| 3 | `duda.MarcarGol();` | Duda | Faz | Gols: de 9 para 10 |
| 4 | `caio.TrocarCamisa(9);` | Caio | Faz | Camisa: de 8 para 9 |
| 5 | `ana.MarcarGol();` | Ana | Faz | Gols: de 7 para 8 |
| **6** | `MarcarGol();` | **Ninguém** | — | Falta dizer **de quem** (no Visual Studio, CS0103) |
| 7 | `bia.Apresentar();` | Bia | Responde | "4, Bia, 4 gols" |
| **8** | `Jogador.MarcarGol();` | **Ninguém** | — | `Jogador` é o modelo, e não uma pessoa. Falta a ficha (CS0120) |
| 9 | `caio.Apresentar();` | Caio | Responde | "9, Caio, 5 gols" |
| **10** | `duda.TrocarCamisa();` | **Ninguém** | — | Falta o número novo nos parênteses (CS7036) |

**As fichas no fim:**

| | ana | bia | caio | duda |
|---|---|---|---|---|
| Camisa | 10 | 4 | 9 | 11 |
| Gols | 8 | 4 | 5 | 10 |

**Para fechar.** Quem trabalha é quem está **antes** do ponto. `TrocarCamisa` precisa do número porque a ficha não sabe qual é a camisa nova. `MarcarGol` não precisa: os gols já estão na ficha, e a conta é sempre mais 1.

## 3. AT03 — A ficha que sabe fazer

Solução: `Codigo/AT03_FichaQueSabeFazer_solucao`.

| Passo | Resposta |
|---|---|
| 1 | A tela não muda: Ana 8, Bia 3 |
| 2 | Ana **9**, Bia **4**. O método foi escrito **1** vez e chamado **3** |
| 3 | Porque ele devolve um texto. O tipo da resposta fica no lugar do `void` |
| 4 | `bia.TrocarCamisa(7);` |
| 5 | **1** lugar. **2** linhas da tela mudaram |

A classe no fim do passo 5:

```csharp
class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;

    public void MarcarGol()
    {
        Gols = Gols + 1;
    }

    public string Apresentar()
    {
        return $"{Nome} (camisa {Camisa}): {Gols} gols";
    }

    public void TrocarCamisa(int nova)
    {
        Camisa = nova;
    }
}
```

```text
Ana (camisa 10): 9 gols
Bia (camisa 7): 4 gols
```

## 4. AT04 — A batalha do castelo

**Parte A.** O Kai aparece com vida **0**. Falta a linha `kai.Vida = 100;`. O Visual Studio **não** avisou.

```text
GRUPO DA MISSÃO
Lia: nível 5, vida 80
Theo: nível 12, vida 60
Kai: nível 9, vida 0
```

**Parte B, o erro de propósito.** A palavra é **`vida`**:

> CS7036: `Não há nenhum argumento fornecido que corresponda ao parâmetro necessário 'vida' de 'Personagem.Personagem(string, int, int)'`

**Parte C.** Solução: `Codigo/AT04_BatalhaDoCastelo_solucao`. No lugar de `void` fica **`string`**.

```csharp
Personagem lia = new Personagem("Lia", 5, 80);
Personagem theo = new Personagem("Theo", 12, 60);
Personagem kai = new Personagem("Kai", 9, 100);

lia.ReceberDano(30);
theo.ReceberDano(80);

Personagem[] grupo = { lia, theo, kai };

Console.WriteLine("GRUPO DA MISSÃO");

for (int i = 0; i < grupo.Length; i++)
{
    Console.WriteLine($"{grupo[i].Nome}: nível {grupo[i].Nivel}, vida {grupo[i].Vida}, {grupo[i].CalcularSituacao()}");
}

class Personagem
{
    public string Nome = "";
    public int Nivel;
    public int Vida;

    public Personagem(string nome, int nivel, int vida)
    {
        Nome = nome;
        Nivel = nivel;
        Vida = vida;
    }

    public void ReceberDano(int dano)
    {
        Vida = Vida - dano;

        if (Vida < 0)
        {
            Vida = 0;
        }
    }

    public string CalcularSituacao()
    {
        if (Vida > 0)
        {
            return "em combate";
        }
        else
        {
            return "fora de combate";
        }
    }
}
```

```text
GRUPO DA MISSÃO
Lia: nível 5, vida 50, em combate
Theo: nível 12, vida 0, fora de combate
Kai: nível 9, vida 100, em combate
```

**Demonstração "Quem está trabalhando?".** O projeto `Demonstracao_QuemTrabalha` para na linha 29, na vez da Eva: ela tem 0 jogos. Para corrigir, a jogadora sem jogos responde 0. Solução: `Codigo/Demonstracao_QuemTrabalha_pronta`.

```text
Ana: 20 pontos por jogo
Bia: 15 pontos por jogo
Eva: 0 pontos por jogo
```

## 5. AT05 — A máquina que sabe fazer

**Parte A:**

| O pedido | Método | Faz ou responde? | O que entra | Tipo |
|---|---|---|---|---|
| "O sensor mediu. Guarde a temperatura." | `RegistrarLeitura` | Faz | A temperatura | `void` |
| "Você está dentro do seu limite?" | `CalcularSituacao` | **Responde** | Nada | `string` |
| "Você vai para a oficina." | `EnviarParaManutencao` | Faz | Nada | `void` |
| "O conserto terminou. Pode trabalhar." | Livre, com verbo. No gabarito, `VoltarAOperar` | Faz | Nada | `void` |

`CalcularSituacao` não recebe o limite porque a máquina **já sabe** o próprio limite e a própria leitura. Um aluno pode propor `bool` no lugar de `string`, para responder sim ou não: é uma boa ideia. Para a tabela, peça o texto.

**Partes B a D.** Solução: `Codigo/SA1_CadastroDaOficina_aula02`.

```csharp
Maquina prensa02 = new Maquina("PRENSA-02", 80, 2015);
Maquina prensa05 = new Maquina("PRENSA-05", 95, 2019);
Maquina prensa08 = new Maquina("PRENSA-08", 70, 2012);
prensa05.EnviarParaManutencao();

prensa02.RegistrarLeitura(76);
prensa05.RegistrarLeitura(31);
prensa08.RegistrarLeitura(90);

// as notícias do dia
prensa08.EnviarParaManutencao();
prensa05.VoltarAOperar();

Maquina[] maquinas = { prensa02, prensa05, prensa08 };
int emManutencao = 0;   // contador

Console.WriteLine("CADASTRO DA OFICINA");
Console.WriteLine("Máquina      Limite    Ano   Leitura   Situação           Status");

for (int i = 0; i < maquinas.Length; i++)
{
    Console.WriteLine($"{maquinas[i].Nome,-10}{maquinas[i].LimiteDeTemperatura,6} °C{maquinas[i].Ano,7}{maquinas[i].UltimaLeitura,7} °C   {maquinas[i].CalcularSituacao(),-16}   {maquinas[i].Status}");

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
    public int UltimaLeitura;         // em °C

    public Maquina(string nome, int limite, int ano)
    {
        Nome = nome;
        LimiteDeTemperatura = limite;
        Ano = ano;
        Status = "Operando";
    }

    public void RegistrarLeitura(int temperatura)
    {
        UltimaLeitura = temperatura;
    }

    public string CalcularSituacao()
    {
        if (UltimaLeitura > LimiteDeTemperatura)
        {
            return "ACIMA DO LIMITE";
        }
        else
        {
            return "Dentro do limite";
        }
    }

    public void EnviarParaManutencao()
    {
        Status = "Em manutenção";
    }

    public void VoltarAOperar()
    {
        Status = "Operando";
    }
}
```

```text
CADASTRO DA OFICINA
Máquina      Limite    Ano   Leitura   Situação           Status
PRENSA-02     80 °C   2015     76 °C   Dentro do limite   Operando
PRENSA-05     95 °C   2019     31 °C   Dentro do limite   Operando
PRENSA-08     70 °C   2012     90 °C   ACIMA DO LIMITE    Em manutenção
Em manutenção: 1
```

- **A contagem continua 1**, mas a máquina mudou: na Parte C era a PRENSA-05; no fim, é a PRENSA-08. Pergunte: "alguém perceberia só pela contagem?".
- **A PRENSA-05 está a 31 °C** porque ficou parada na oficina.
- **O teste da fronteira:** 80 é o limite, e a máquina ainda está dentro. Só 81 passa. Por isso o sinal é `>`.

**Partes B e E, o Git** (execução real, com identidade fictícia):

```text
> git commit -m "Construtor da classe Maquina: nenhuma ficha nasce em branco"
[master 4934ee1] Construtor da classe Maquina: nenhuma ficha nasce em branco
 1 file changed, 12 insertions(+), 16 deletions(-)

> git commit -m "Maquina registra leitura, calcula a situação e muda o status"
[master e960864] Maquina registra leitura, calcula a situação e muda o status
 1 file changed, 39 insertions(+), 3 deletions(-)
> git log --oneline
e960864 Maquina registra leitura, calcula a situação e muda o status
4934ee1 Construtor da classe Maquina: nenhuma ficha nasce em branco
b11c7a0 Cadastro com a classe Maquina e três objetos
abb08ea Programa antigo da oficina: um vetor para cada coluna
> git status
On branch master
nothing to commit, working tree clean
```

Quem começou pelo ponto de partida do docente pode ter menos commits antigos. O que conta são os dois de hoje.

**V5, respostas que atendem.** "`RegistrarLeitura` faz: muda a leitura e é `void`. `CalcularSituacao` responde: tem `return` e não muda nada."

## 6. AT06 — A máquina que ninguém mediu

Solução: `Codigo/AT06_MaquinaQueNinguemMediu_solucao`.

1. Aparece `PRENSA-11: 0 °C, Dentro do limite`.
2. O programa afirma que está tudo bem sem ninguém ter medido. A máquina pode estar quente, e ninguém vai olhar.
3. No `RegistrarLeitura`: `QuantidadeDeLeituras = QuantidadeDeLeituras + 1;`
4. O método completo:

```csharp
    public string CalcularSituacao()
    {
        if (QuantidadeDeLeituras == 0)
        {
            return "Sem leitura";
        }
        else if (UltimaLeitura > LimiteDeTemperatura)
        {
            return "ACIMA DO LIMITE";
        }
        else
        {
            return "Dentro do limite";
        }
    }
```

```text
PRENSA-02: 76 °C, Dentro do limite
PRENSA-11: 0 °C, Sem leitura
```

5. **Nenhuma.** A regra mora na ficha: o programa continua fazendo a mesma pergunta.

**Se alguém comparar `UltimaLeitura == 0`:** funciona neste teste. Pergunte: "e uma câmara fria, a 0 °C de verdade?".

## 7. Verificação do Material Teórico (seção 18)

1. `Viagem: 60 reais` e `Jogo novo: 50 reais` (executado).
2. Atributos: `Nome` e `Valor`. Métodos: `Guardar` e `Mostrar`.
3. `Guardar` faz: é `void`. `Mostrar` responde: tem `string` e `return`.
4. O objeto `jogo`. Na ficha `viagem`, nada muda.
5. É `public Cofrinho(string nome, int valor)`. Tem o nome da classe e não tem `void` nem tipo.
6. Não compila: falta o `valor` (CS7036).
7. Nada. A resposta se perde, porque ninguém mandou mostrar.
8. Uma resposta:

```csharp
public void Gastar(int quanto)
{
    Valor = Valor - quanto;
}
```

9. Para calcular: basta ver se `Valor` é 0. Se for guardado, um dia alguém gasta e esquece de mudar.
10. `Guardar` precisa saber quanto. `Mostrar` usa só o que a ficha já sabe.

## 8. Versões com erro testadas (para reconhecer o sintoma)

### Não compilam

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| `ana.MarcarGol;`, sem parênteses | CS0201: `Somente as expressões de atribuição, chamada, incremento, diminuição, espera e novo objeto podem ser utilizadas como uma instrução` | "Como você chama um método em Lógica?" |
| `MarcarGol();`, sem o objeto | CS0103: `O nome "MarcarGol" não existe no contexto atual` | "Gol de quem?" |
| `Jogador.MarcarGol();` | CS0120: `Uma referência de objeto é necessária para o campo, o método ou a propriedade "Jogador.MarcarGol()" não estática` | "O modelo joga?" |
| Método sem `public` | CS0122: `"Jogador.MarcarGol()" é inacessível devido ao seu nível de proteção` | "Compare com a linha dos atributos. O que falta?" |
| Método depois da última chave da classe | CS0106: `O modificador "public" não é válido para este item`, junto com o CS8803 | "Que chave fecha a classe?" |
| Método escrito dentro de outro | CS1513: `} esperada`, junto com o CS1022 | "Onde termina o primeiro método?" |
| `void` no `Apresentar` | CS0127: `Como "Jogador.Apresentar()" retorna void, uma palavra-chave return não deve ser seguida por uma expressão de objeto` | "Ele faz ou responde?" |
| `int gols = ana.MarcarGol();` | CS0029: `Não é possível converter implicitamente tipo "void" em "int"` | "Este método responde alguma coisa?" |
| Esqueceu o `return` | CS0161: `"Jogador.Apresentar()": nem todos os caminhos de código retornam um valor` | "Qual linha entrega a resposta?" |
| `return` só dentro do `if` | CS0161, no `CalcularSituacao` | "E quando a vida é 0, o que ele responde?" |
| `bia.TrocarCamisa();` | CS7036: `Não há nenhum argumento fornecido que corresponda ao parâmetro necessário 'nova' de 'Jogador.TrocarCamisa(int)'` | "Que palavra a mensagem mostra entre aspas?" |
| `bia.TrocarCamisa("7");` | CS1503: `Argumento 1: não é possível converter de "string" para "int"` | "Número tem aspas?" |
| `new Jogador("Bia", 4)` | CS7036, com `'gols'` | "Quantos dados o construtor pede?" |
| `new Jogador();`, com o construtor já escrito | CS7036, com `'nome'` | "Esta ficha pode nascer em branco?" |
| `Jogador bia = Jogador("Bia", 4, 3);` | CS1955: `O membro não invocável "Jogador" não pode ser usado como um método.` | "Que palavra cria uma ficha?" |
| `new Jogador(4, "Bia", 3)` | CS1503, nos argumentos 1 e 2 | "Qual é a ordem no construtor?" |
| `public void Jogador(...)` | CS0542: `"Jogador": nomes de membro não podem ser os mesmos do seu tipo delimitador` | "O construtor tem tipo?" |
| `public Jogadora(...)` na classe `Jogador` | CS1520: `O método deve ter um tipo de retorno` | "O nome é igual ao da classe, letra por letra?" |
| Construtor sem `public` | CS0122, em todas as linhas com `new` | "Quem está tentando usar o construtor?" |
| Uma ficha antiga, com `new Maquina()`, esquecida no programa | CS7036, na linha da ficha antiga | "Em que linha? Essa prensa já tem a forma nova?" |

### Compilam, mas o resultado está errado

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| `SomarGol(bia.Gols);`, sem guardar (AT01) | A Bia continua com 3 | "Para onde foi a resposta?" |
| `ana.Apresentar();`, sem mostrar | Nada na tela | "A ficha respondeu. Quem mostrou?" |
| `Console.WriteLine(ana.Apresentar);` | `System.Func`, no lugar da linha, e o aviso CS8974 | "O que falta depois do nome do método?" |
| `nova = Camisa;`, no `TrocarCamisa` | A camisa não muda | "Quem recebe? O campo ou o que chegou?" |
| Construtor ao contrário: `nome = Nome;` | `0 - : 0 gols` nas duas linhas, com avisos CS0649 | "O campo está à esquerda ou à direita?" |
| Esqueceu `Gols = gols;` | 0 gols nas duas fichas, com o aviso CS0649 | "Os três dados foram guardados?" |
| `Camisa = Camisa;` | Camisa 0, com o aviso CS1717 | "Onde está o valor que chegou?" |
| Trocou dois números: `new Jogador("Bia", 3, 4)` | `3 - Bia: 4 gols`, sem nenhum aviso | "Leia a ordem do construtor em voz alta" |
| Vida sem a barreira do 0 | `Theo: nível 12, vida -20, fora de combate` | "No jogo, a vida fica abaixo de zero?" |
| `>=` no lugar de `>` | `80: ACIMA DO LIMITE` | "80 passou de 80?" |
| Limite e ano trocados na PRENSA-08 | Limite `2012 °C`, ano `70` e `Dentro do limite` a 90 °C | "Uma prensa aguenta 2012 graus?" |
| Registrou a leitura depois da tabela | `0 °C` e `Dentro do limite` na PRENSA-08 | "Quando a tabela foi mostrada, a leitura já existia?" |
| Esqueceu o `Status = "Operando";` no construtor | Status vazio na PRENSA-02 | "Quem preenche o status quando a máquina nasce?" |
| Só enviou a PRENSA-08 e não devolveu a PRENSA-05 | `Em manutenção: 2` | "Quais são as duas notícias do dia?" |

### Para a Aula 3 (não corrija hoje)

Os dados ainda são públicos. Com `prensa02.LimiteDeTemperatura = -300;` e `prensa02.Status = "Batata";`, o programa executa sem reclamar:

```text
PRENSA-02   -300 °C   2015     76 °C   ACIMA DO LIMITE    Batata
```

É o gancho da Aula 3: a ficha aprende a se proteger.
