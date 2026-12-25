# Aula 2 — Material teórico: a ficha que sabe fazer

**Programação Back-End (BE) · SA1 — Da planilha ao objeto: o cadastro da oficina**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. As telas do console são as reais.

## 1. Onde paramos: o método longe da ficha

Na Aula 1, a ficha guardava os dados. Em Lógica, o método fazia uma tarefa. Este programa usa os dois, cada um no seu canto:

```csharp
ana.Gols = SomarGol(ana.Gols);
bia.Gols = SomarGol(ana.Gols);   // copiou a linha e se enganou

int SomarGol(int gols)
{
    return gols + 1;
}
```

A segunda linha pega os gols da **Ana** e guarda na **Bia**. O programa não avisa: para ele, está tudo certo.

O método só recebe um número. **Ele não sabe de quem é o gol.** Hoje isso muda: o método vai morar dentro da ficha.

## 2. A ficha ganha uma segunda parte

<img src="img/ficha_que_sabe_fazer.png" alt="À esquerda, a ficha da Aula 1, só com Nome, Camisa e Gols. À direita, a mesma ficha com a parte Sabe fazer: MarcarGol, TrocarCamisa e Apresentar" width="560">

| A parte da ficha | No código | Como se escreve |
|---|---|---|
| Os **dados** | Atributos | Um nome de coisa: `Nome`, `Camisa`, `Gols` |
| O que ela **sabe fazer** | Métodos | Um verbo: `MarcarGol()`, `Apresentar()` |

É o que faltava para o objeto ficar completo: **dados e ações juntos**.

> No jogo, o personagem não é só nome e vida. Ele também ataca, pula e recebe dano. Os dados e as ações estão no mesmo lugar.

## 3. Escrever um método dentro da classe

<img src="img/partes_do_metodo.png" alt="A classe Jogador com o atributo Gols e o método MarcarGol, com uma nota ao lado de cada parte" width="600">

- O método fica **dentro da classe**: depois dos atributos e antes da última chave.
- `public` deixa o resto do programa chamar o método, como nos atributos.
- `void` quer dizer que ele faz e não devolve nada. Você já conhece de Lógica.
- Dentro do método, `Gols` aparece **sem o ponto**. É o gol **desta ficha**, a que foi chamada.

Para usar, o ponto de sempre:

```csharp
ana.MarcarGol();
```

Lê-se: "ficha **ana**, marque um gol".

## 4. Quem está antes do ponto trabalha

<img src="img/quem_esta_antes_do_ponto.png" alt="bia.MarcarGol: a ficha da Bia muda de 3 para 4 gols, e a ficha da Ana continua com 7" width="620">

O método foi escrito **uma vez**, no modelo. Cada ficha usa o método com os **próprios** dados.

#### Exemplo resolvido (projeto `Codigo_Fonte/Exemplo_MarcarGol`)

A Ana começa com 7 gols, e a Bia, com 3:

```csharp
ana.MarcarGol();
ana.MarcarGol();
bia.MarcarGol();
```

```text
10 - Ana: 9 gols
4 - Bia: 4 gols
```

O engano da seção 1 ficou difícil de cometer: não há mais dois nomes na mesma linha.

## 5. Faz ou responde?

<img src="img/faz_ou_responde.png" alt="Faz: ana.MarcarGol muda os gols de 7 para 8 e é void. Responde: ana.Apresentar devolve um texto e não muda a ficha" width="620">

```csharp
public string Apresentar()
{
    return $"{Camisa} - {Nome}: {Gols} gols";
}
```

| | Faz | Responde |
|---|---|---|
| Tipo | `void` | O tipo da resposta: `string`, `int`... |
| Tem `return` com valor? | Não | Sim |
| Muda a ficha? | Sim | Não |
| Como se usa | `ana.MarcarGol();` | `Console.WriteLine(ana.Apresentar());` |

**A ficha responde; quem mostra na tela é o programa.** Se você escrever só `ana.Apresentar();`, a resposta se perde, e nada aparece.

Por que não escrever o `Console.WriteLine` dentro do método? Porque a resposta pode ir para outro lugar: um arquivo, um site, um aplicativo. No nosso curso, daqui a algumas aulas, ela vai para uma API.

## 6. O que entra pelos parênteses

A regra de Lógica continua valendo: **o dado que o método não conhece entra pelos parênteses**.

```csharp
public void TrocarCamisa(int nova)
{
    Camisa = nova;
}
```

A ficha não tem como adivinhar o número novo. Por isso ele entra: `bia.TrocarCamisa(7);`.

E o `MarcarGol()`? Não recebe nada: os gols já estão na ficha. **O que a ficha já sabe não entra pelos parênteses.**

#### Exemplo resolvido (projeto `Codigo_Fonte/Exemplo_FazOuResponde`)

```csharp
ana.MarcarGol();
bia.TrocarCamisa(7);

Console.WriteLine(ana.Apresentar());
Console.WriteLine(bia.Apresentar());
```

```text
10 - Ana: 8 gols
7 - Bia: 3 gols
```

## 7. A ficha que nasce em branco

Na Aula 1 ficou uma pergunta: "o 0 é de verdade ou alguém esqueceu de preencher?". O programa não sabia responder.

Resolvemos de outro jeito: **a ficha não pode mais nascer em branco**. Quem cria precisa entregar os dados na hora.

<img src="img/construtor_preenche.png" alt="new Jogador com Ana, 10 e 7: cada valor entra num parâmetro do construtor e vai para um campo da ficha" width="600">

A parte da classe que recebe esses dados se chama **construtor**. Ele roda **uma vez**, quando a ficha nasce.

## 8. Escrever o construtor

<img src="img/partes_do_construtor.png" alt="O construtor da classe Jogador: tem o mesmo nome da classe, não tem void e guarda cada valor recebido no campo da ficha" width="620">

- Tem o **mesmo nome da classe**.
- Não tem `void` nem tipo.
- `Nome`, com maiúscula, é o campo da ficha. `nome`, com minúscula, é o valor que chegou.
- `Nome = nome;` se lê: "o campo Nome **recebe** o nome que chegou". O campo fica sempre à esquerda.

#### Exemplo resolvido (projeto `Codigo_Fonte/Exemplo_Construtor`)

```csharp
Jogador ana = new Jogador("Ana", 10, 7);
Jogador bia = new Jogador("Bia", 4, 3);

Console.WriteLine(ana.Apresentar());
Console.WriteLine(bia.Apresentar());
```

```text
10 - Ana: 7 gols
4 - Bia: 3 gols
```

Oito linhas viraram duas. E o `new Jogador()`, com os parênteses vazios, **deixa de funcionar**: é a ideia.

O vetor e o `for` da Aula 1 não mudam. O projeto `Codigo_Fonte/Exemplo_TimeQueSabeFazer` junta tudo e é um bom modelo para o desafio:

```csharp
for (int i = 0; i < time.Length; i++)
{
    Console.WriteLine(time[i].Apresentar());
    total = total + time[i].Gols;
}
```

## 9. Faltou um dado?

Agora, quem esquece é avisado **antes** de executar:

<img src="img/vs_faltou_um_dado.png" alt="Visual Studio: a linha new Personagem com Kai e 9, sem a vida, e a lista de erros com o CS7036" width="600">

1. A linha com um dado a menos.
2. O erro diz o nome do que faltou: o parâmetro `vida`.

**O que ele não percebe:** dois números trocados. Em `new Jogador("Bia", 3, 4)`, os dois são `int`, e o programa executa: a Bia fica com a camisa 3 e 4 gols. Confira a ordem.

## 10. A regra mora na ficha

O personagem tem 60 de vida e recebe 80 de dano. A vida fica em −20? No jogo, não: para em 0.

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

Quem chama só diz `theo.ReceberDano(80);`. A regra está escrita **num lugar só**. Se o jogo mudar, você mexe num método, e não em cem linhas.

## 11. Guardar ou calcular?

Uma mochila aguenta 20 kg. O aviso "pesada demais" é um **dado para guardar** ou uma **conta para fazer**?

<img src="img/guardar_ou_calcular.png" alt="À esquerda, a mochila com 27 kg e o aviso guardado, ainda dizendo tudo certo. À direita, a mochila com 27 kg calcula o aviso: pesada demais" width="600">

Se o aviso for guardado, alguém precisa lembrar de mudar o aviso **toda vez** que o peso muda. Um dia, alguém esquece.

> **O que dá para calcular não se guarda.** Pergunte à ficha na hora, e a resposta nunca fica velha.

#### Exemplo resolvido (projeto `Codigo_Fonte/Exemplo_GuardarOuCalcular`)

```csharp
public string CalcularAviso()
{
    if (Peso > PesoMaximo)
    {
        return "pesada demais";
    }
    else
    {
        return "tudo certo";
    }
}
```

```text
12 de 20 kg: tudo certo
27 de 20 kg: pesada demais
```

Repare: cada caminho do `if` tem o seu `return`. O método que responde **sempre** precisa responder.

## 12. A oficina

Os mesmos passos do treino servem para as prensas:

| No treino | Na oficina |
|---|---|
| `new Jogador("Ana", 10, 7)` | `new Maquina(...)`, com nome, limite e ano |
| `TrocarCamisa(nova)`: guarda o que chegou | `RegistrarLeitura(temperatura)` |
| `CalcularAviso()`: compara e responde | `CalcularSituacao()` |
| A vida nunca é negativa: a regra mora na ficha | O status só muda dentro da máquina |

**Situação e status são coisas diferentes:**

- a **situação** sai de uma conta: a última leitura passou do limite? Então ela é **calculada**;
- o **status** é uma decisão de alguém: mandar para a oficina ou devolver ao trabalho. Nenhuma conta diz isso. Então ele é **guardado**.

## 13. Ver quem está trabalhando

Dentro do método não está escrito `ana` nem `bia`. Como saber **de quem** é a vez? O depurador mostra.

O docente vai abrir um projeto que calcula a média de pontos de três jogadoras e para no meio:

<img src="img/vs_quem_trabalha.png" alt="Visual Studio parado na linha 29, dentro do método CalcularMedia. Na janela Locais, this está aberto: Jogos 0, Nome Eva, Pontos 0" width="600">

1. O programa parou **dentro** do método `CalcularMedia`.
2. Na janela **Locais** aparece `this`. Quer dizer "**esta ficha**": a que estava antes do ponto.
3. É a vez da Eva. Ela tem 0 jogos, e não existe divisão por zero.

Você não precisa escrever `this` no código. Basta saber ler.

**Para entrar num método linha por linha:** com o programa parado na linha da chamada, a tecla **F11** entra no método. A tecla **F10**, que você já conhece, executa a linha inteira sem entrar.

## 14. Código limpo na classe

As três regras de Lógica, agora com o objeto:

| Regra | Na classe |
|---|---|
| O nome diz o que é | Atributo é coisa: `UltimaLeitura`. Método é ação: `RegistrarLeitura` |
| Sem número mágico | O limite mora na ficha: `UltimaLeitura > LimiteDeTemperatura`, e não um `80` solto no `if` |
| Método curto, com uma tarefa só, sem repetição | O formato da linha mora no `Apresentar()`. Mudou ali, mudou em todas. `ReceberDano` tira a vida; `CalcularSituacao` responde |

Melhorar o código sem mudar o resultado se chama **refatorar**. A prova é a tela: antes e depois, ela precisa ser igual.

## 15. Erros comuns

Todos foram testados. A mensagem é a que aparece no Visual Studio.

| O que você fez | O que aparece | Como resolver |
|---|---|---|
| `ana.MarcarGol;` | CS0201: `Somente as expressões de atribuição, chamada...` | Faltaram os parênteses: `ana.MarcarGol();` |
| `MarcarGol();`, sem dizer de quem | CS0103: `O nome "MarcarGol" não existe no contexto atual` | Diga de quem: `ana.MarcarGol();` |
| `Jogador.MarcarGol();` | CS0120: `Uma referência de objeto é necessária...` | O modelo não joga. Use uma ficha: `ana` |
| Método sem `public` | CS0122: `"Jogador.MarcarGol()" é inacessível devido ao seu nível de proteção` | Escreva `public` antes do `void` |
| Método depois da última chave da classe | CS0106: `O modificador "public" não é válido para este item` | Leve o método para dentro da classe |
| `void` num método com `return` de valor | CS0127: `Como "Jogador.Apresentar()" retorna void...` | Troque `void` pelo tipo da resposta |
| Um caminho sem `return` | CS0161: `nem todos os caminhos de código retornam um valor` | Coloque o `return` que falta, no `else` |
| `bia.TrocarCamisa();` ou `new Jogador("Bia", 4)` | CS7036: `Não há nenhum argumento fornecido que corresponda ao parâmetro necessário...` | A mensagem diz o nome do que faltou |
| `new Jogador(4, "Bia", 3)` | CS1503: `não é possível converter de "int" para "string"` | Siga a ordem do construtor |
| Construtor com `void` | CS0542: `"Jogador": nomes de membro não podem ser os mesmos do seu tipo delimitador` | Apague o `void` |
| Construtor com outro nome | CS1520: `O método deve ter um tipo de retorno` | Use o nome da classe, letra por letra |

#### Compila, mas o resultado está errado

| O que você fez | O que aparece | Como resolver |
|---|---|---|
| `ana.Apresentar();`, sem mostrar | Nada na tela | `Console.WriteLine(ana.Apresentar());` |
| `nome = Nome;`, ao contrário | A ficha fica vazia: `0 - : 0 gols` | O campo fica à esquerda: `Nome = nome;` |
| `Camisa = Camisa;` | Camisa 0 e o aviso CS1717 | À direita vai o que chegou, com minúscula |
| Esqueceu uma linha do construtor | O campo fica com 0 e aparece o aviso CS0649 | Cada parâmetro precisa ser guardado |

## 16. Onde isso aparece na indústria

- **Sensores e máquinas:** cada equipamento registra as próprias leituras e responde se está dentro do limite. O painel só pergunta.
- **Alarme que não atrasa:** a situação é calculada na hora. Um alarme guardado e esquecido é pior que nenhum.
- **Menos lugares para errar:** quando o fabricante muda uma regra, a equipe altera um método e testa uma vez.

## 17. Resumo e palavras novas

- O objeto tem dados e ações.
- Quem está antes do ponto trabalha.
- O método que faz é `void`. O que responde tem `return`.
- O construtor recebe o que a ficha precisa para nascer.
- O que a ficha já sabe não entra pelos parênteses.
- O que dá para calcular não se guarda.

| Palavra | O que é |
|---|---|
| Método | Uma ação que o objeto sabe fazer: `MarcarGol()` |
| Construtor | A parte da classe que recebe os dados quando o objeto nasce |
| `void` | O método faz e não devolve resposta |
| `return` | Devolve a resposta a quem perguntou |
| Parâmetro | O nome do dado que entra pelos parênteses |
| `this` | "Esta ficha": o objeto que está trabalhando agora |
| Refatorar | Melhorar o código sem mudar o resultado |

## 18. Verifique o que aprendeu

```csharp
Cofrinho viagem = new Cofrinho("Viagem", 50);
Cofrinho jogo = new Cofrinho("Jogo novo", 20);

viagem.Guardar(10);
jogo.Guardar(15);
jogo.Guardar(15);

Console.WriteLine(viagem.Mostrar());
Console.WriteLine(jogo.Mostrar());

class Cofrinho
{
    public string Nome = "";
    public int Valor;   // em reais

    public Cofrinho(string nome, int valor)
    {
        Nome = nome;
        Valor = valor;
    }

    public void Guardar(int quanto)
    {
        Valor = Valor + quanto;
    }

    public string Mostrar()
    {
        return $"{Nome}: {Valor} reais";
    }
}
```

1. O que aparece na tela?
2. Quais são os atributos? Quais são os métodos?
3. Qual método faz? Qual responde? Como você sabe?
4. Em `jogo.Guardar(15);`, quem trabalha? O que muda na ficha `viagem`?
5. Onde está o construtor? O que ele tem de diferente dos métodos?
6. O que acontece se alguém escrever `new Cofrinho("Presente")`?
7. O que aparece na tela com a linha `viagem.Mostrar();`, sozinha?
8. Escreva o método `Gastar`, que recebe um valor e tira do cofrinho.
9. Alguém quer um atributo `EstaVazio`. É para guardar ou para calcular? Por quê?
10. Por que `Guardar` recebe um número, e `Mostrar` não recebe nada?
