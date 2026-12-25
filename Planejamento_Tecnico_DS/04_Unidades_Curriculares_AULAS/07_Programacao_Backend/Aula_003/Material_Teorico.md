# Aula 3 — Material teórico: a ficha que se protege

**Programação Back-End (BE) · SA1 — Da planilha ao objeto: o cadastro da oficina**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. As telas do console são as reais.

## 1. Onde paramos: a ficha que aceita tudo

Na Aula 2, a máquina ganhou métodos. Mas ficou uma porta aberta. Qualquer linha do programa pode escrever nos dados dela:

```csharp
prensa02.LimiteDeTemperatura = -300;
prensa02.Status = "Batata";
```

O programa executa sem reclamar. A linha da PRENSA-02 fica assim:

```text
PRENSA-02   -300 °C   2015     76 °C   ACIMA DO LIMITE    Batata
```

Um limite de 300 graus negativos não existe. Um status "Batata" também não. **Se o cadastro aceita qualquer coisa, ninguém pode confiar nele.**

Hoje a ficha aprende a dizer **não**.

## 2. Ler é uma coisa, gravar é outra

Existem duas coisas que se pode fazer com um dado:

| | O que é | Exemplo |
|---|---|---|
| **Ler** | Olhar o valor. Nada muda | `Console.WriteLine(ana.Gols);` |
| **Gravar** | Trocar o valor | `ana.Gols = -5;` |

No jogo, todo mundo **vê** a sua pontuação. Mas ninguém pode **escrever** a pontuação que quiser: ela só muda quando você joga.

<img src="img/ficha_aberta_e_trancada.png" alt="À esquerda, a ficha da Aula 2: ana.Gols = -5 entra direto. À direita, a ficha de hoje, com cadeado: a mesma linha é barrada, e ana.MarcarGol passa" width="620">

- **Ler:** todo mundo pode.
- **Gravar:** só a própria ficha, por dentro dos métodos dela.

Guardar os dados dentro do objeto e controlar por onde eles mudam se chama **encapsulamento**.

## 3. Trancar o dado

Até a Aula 2, o dado era assim:

```csharp
public int Gols;
```

Hoje ele fica assim:

<img src="img/partes_da_propriedade.png" alt="public int Gols, abre chave, get, private set, fecha chave. public: a linha é pública, todo mundo enxerga. get: ler, todo mundo pode. private set: gravar, só a própria ficha" width="600">

- `get` é **ler**. `set` é **gravar**.
- `private` quer dizer **só a própria ficha**. Ele está na frente do `set`: só gravar está trancado.
- O atributo escrito com `get` e `set` se chama **propriedade**. O nome e o uso não mudam: continua sendo `ana.Gols`.
- O `= ""` do texto sai. Quem preenche é o construtor.

#### Exemplo resolvido (projeto `Codigo_Fonte/Exemplo_FichaTrancada`)

```csharp
ana.MarcarGol();
bia.MarcarGol();

Console.WriteLine(ana.Gols);
Console.WriteLine(ana.Apresentar());
Console.WriteLine(bia.Apresentar());
```

```text
8
10 - Ana: 8 gols
4 - Bia: 4 gols
```

Os gols mudaram porque o `MarcarGol` está **dentro** da ficha. E `ana.Gols` ainda pode ser lido de fora.

## 4. A porta não existe

E se alguém insistir em gravar direto? O programa **nem executa**:

<img src="img/vs_porta_nao_existe.png" alt="Visual Studio: a linha ana.Gols = -5 sublinhada em vermelho e a Lista de Erros com o CS0272, que diz que o acessador set é inacessível" width="600">

1. A linha que tentou gravar direto.
2. O motivo: `o acessador set é inacessível`. Em português do dia a dia: "**gravar está trancado**".

Esse é o melhor tipo de erro: aparece **antes** de o programa chegar a quem usa.

> Digite `ana.` e olhe a lista: `Gols` continua lá, porque ler é permitido.

## 5. A porta que confere

Trancar resolveu os gols. Mas a camisa 0 ainda entra, porque existe uma porta certa para ela, e ninguém confere quem passa:

```csharp
bia.TrocarCamisa(0);
```

O método precisa de um **porteiro**. Ele confere o que chegou **antes** de guardar:

<img src="img/partes_da_recusa.png" alt="O método TrocarCamisa em três partes: 1, confere o que chegou; 2, recusa, diz o motivo e para aqui; 3, só guarda o que passou" width="640">

- `if (nova < 1 || nova > 99)`: a pergunta é **"está fora?"**. Basta uma das duas ser verdade. É o `||` de Lógica.
- `throw` quer dizer **recuse e pare**. O que vem depois dele, dentro do método, não executa.
- `new ArgumentException("...")` cria o aviso, com o motivo que você escreveu. O nome diz: *o valor que chegou não serve*.
- `Camisa = nova;` fica **por último**. Se guardar antes de conferir, o valor errado já entrou.

**Por que não usar `Console.WriteLine` para avisar?** Porque ele mostra o recado e **continua**: a camisa 0 seria guardada do mesmo jeito. E a ficha não sabe se existe uma tela. Quem mostra é o programa.

#### Exemplo resolvido (projeto `Codigo_Fonte/Exemplo_PortaQueConfere`)

Com um pedido que serve, nada de diferente acontece:

```csharp
bia.TrocarCamisa(7);

Console.WriteLine(ana.Apresentar());
Console.WriteLine(bia.Apresentar());
```

```text
10 - Ana: 7 gols
7 - Bia: 3 gols
```

## 6. O porteiro recusou

Quando o valor não serve, o programa começa, chega naquela linha e **para**:

<img src="img/vs_porteiro_recusou.png" alt="Visual Studio parado na linha do throw, com a janela Exceção Sem Tratamento e o motivo A camisa vai de 1 a 99. Na janela Locais, nova vale 0" width="600">

1. A linha onde o porteiro recusou.
2. O motivo, com as palavras que você escreveu.
3. Na janela **Locais**, o valor que chegou: `nova` é 0.

É uma **exceção**, como a da posição que não existe no vetor, de Lógica. A diferença é que esta foi **você** quem escreveu, de propósito.

São, então, dois jeitos de dizer não:

<img src="img/dois_jeitos_de_dizer_nao.png" alt="A porta não existe: bia.Gols = 900, o Visual Studio não deixa executar. O porteiro recusou: bia.TrocarCamisa(0), o programa executa, para ali e mostra o motivo" width="600">

Por que o Visual Studio não avisa da camisa 0 antes? Porque o número pode vir do teclado, de um arquivo ou de um sensor. Só dá para conferir **quando ele chega**.

## 7. O número da regra ganha nome

O 99 aparece na pergunta e na mensagem. Se a regra mudar, alguém troca um e esquece o outro. Em Lógica, você aprendeu: **sem número mágico**.

```csharp
const int CamisaMaxima = 99;
```

A constante fica **dentro da classe**, na primeira linha: a regra mora na ficha. Na mensagem, com o cifrão, o número sai da própria constante:

```csharp
throw new ArgumentException($"A camisa vai de 1 a {CamisaMaxima}.");
```

**Uma boa mensagem diz duas coisas:** o que chegou e o que serve. Compare:

| A mensagem | Ajuda quem lê? |
|---|---|
| `Erro` | Não. Erro de quê? |
| `Valor inválido` | Um pouco. Qual valor? O que serve? |
| `Nível inválido: 999. Use de 1 a 50.` | Sim |

## 8. O construtor também é uma porta

O método confere. Mas olhe esta linha:

```csharp
Jogador bia = new Jogador("Bia", 0, 3);
```

A camisa 0 entrou **no nascimento**. Quem escreve nos campos nessa hora é o construtor, e ele está dentro da ficha. Então ele também precisa conferir.

<img src="img/duas_portas_uma_regra.png" alt="Duas portas, o construtor e o método TrocarCamisa, passam pela mesma regra, de 1 a 99, antes de chegar à ficha trancada" width="620">

Quando a regra é a mesma, não copie. **Chame o método** que já confere:

```csharp
public Jogador(string nome, int camisa, int gols)
{
    Nome = nome;
    TrocarCamisa(camisa);   // a mesma porta, a mesma regra
    Gols = gols;
}
```

Quando o dado só entra pelo construtor, a regra fica nele, **antes** de guardar. É o caso do limite da máquina.

O projeto `Codigo_Fonte/Exemplo_TimeProtegido` junta tudo: dados trancados, duas portas e uma regra só. É um bom modelo para o desafio.

> **Para achar as portas de um dado,** procure dentro da classe as linhas em que ele aparece à esquerda do `=`. Cada uma é uma porta.

## 9. Recusar sem parar o programa

Um programa que fecha a cada valor errado não serve para a oficina. Quem **chama** pode ouvir a recusa e decidir o que fazer. O docente vai mostrar este programa, com quatro pedidos de camisa:

```csharp
try
{
    bia.TrocarCamisa(pedidos[i]);
    Console.WriteLine($"Pedido {pedidos[i]}: aceito");
}
catch (ArgumentException recusa)
{
    Console.WriteLine($"Pedido {pedidos[i]}: RECUSADO. {recusa.Message}");
}
```

```text
Pedido 7: aceito
Pedido 0: RECUSADO. A camisa vai de 1 a 99.
Pedido 99: aceito
Pedido 100: RECUSADO. A camisa vai de 1 a 99.
99 - Bia: 3 gols
```

- `try` é **tente**.
- `catch` é **se recusarem, faça isto**. O motivo está em `recusa.Message`.

| Quem | Faz o quê |
|---|---|
| **A ficha** | Recusa e diz o motivo |
| **O programa** | Decide o que fazer: avisar, pedir de novo ou parar |

Hoje basta **ler** o `try` e o `catch`. Você só escreve um se chegar à AT06.

## 10. A oficina

O sensor mede de **0 a 150 °C**. É a mesma faixa fictícia do Monitor de Turno. A partir dela saem as regras da máquina:

| O dado | Por onde ele muda | O que o porteiro confere |
|---|---|---|
| Uma camisa | O construtor e `TrocarCamisa` | De 1 a 99 |
| Uma leitura | Só `RegistrarLeitura` | A faixa do sensor |
| Um limite | Só o construtor | Um limite que o sensor consiga medir |

**Leitura inválida não é leitura alta.** São perguntas diferentes:

- 900 °C **não existe** para este sensor. A máquina **recusa**: deve ser defeito do sensor ou erro de digitação;
- 90 °C na PRENSA-08 **existe** e passou do limite dela. A máquina **aceita** e avisa: `ACIMA DO LIMITE`.

Se a máquina recusasse a leitura alta, ninguém ficaria sabendo do problema.

## 11. A tabela que prova

Dizer "a minha classe está protegida" não basta. Uma **tabela de testes** mostra: o que você tentou, o que esperava e o que aconteceu. Esta é a da camisa:

| O que tentei | Esperava | Aconteceu |
|---|---|---|
| `bia.Camisa = 10;` | Não compila | CS0272 |
| `bia.TrocarCamisa(0);` | Recusa | `A camisa vai de 1 a 99.` |
| `bia.TrocarCamisa(1);` | Aceita | Camisa 1 |
| `bia.TrocarCamisa(99);` | Aceita | Camisa 99 |
| `bia.TrocarCamisa(100);` | Recusa | `A camisa vai de 1 a 99.` |

**Teste os dois lados da linha:** o último que serve e o primeiro que não serve. É lá que moram os enganos, como `>=` no lugar de `>`.

Teste também o que deve ser **aceito**. Um porteiro que recusa todo mundo não serve para nada.

## 12. Aberto, trancado ou secreto

As duas palavras que controlam o acesso se chamam **modificadores de acesso**: `public` e `private`. Com elas, um dado pode ficar de três jeitos:

| Como se escreve | Quem lê | Quem grava | Quando usar |
|---|---|---|---|
| `public int Gols;` | Todo mundo | Todo mundo | Deixe de usar nos dados do objeto |
| `public int Gols { get; private set; }` | Todo mundo | Só a ficha | **O jeito de hoje** |
| `private int _segredo;` | Só a ficha | Só a ficha | Quando nem ler é permitido |

#### Exemplo resolvido (projeto `Codigo_Fonte/Exemplo_BauComSegredo`)

O baú do jogo abre com um número. Ninguém pode perguntar qual é. Só dá para tentar:

```csharp
Bau bau = new Bau(472);

Console.WriteLine(bau.TentarAbrir(100));
Console.WriteLine(bau.TentarAbrir(472));
```

```text
Continua fechado.
Abriu!
```

Dentro da classe, o segredo é `private int _segredo;`. O traço no começo do nome é um costume: avisa que o dado é só da ficha.

## 13. O que a ficha não consegue saber

A PRENSA-08 mediu 90 °C. Alguém digita 60, para não parar a produção.

A máquina aceita: 60 está entre 0 e 150. O valor é **possível**, mas é **falso**. Nenhum `if` descobre isso.

> O programa protege contra o **impossível**. Contra o **falso**, quem protege são as pessoas: quem mede, quem registra e quem confere.

## 14. Código limpo na classe protegida

| Regra | Hoje |
|---|---|
| O nome diz o que é | `TemperaturaMaxima`, e não `max` ou `t` |
| Sem número mágico | O número da regra é uma constante, usada na pergunta e na mensagem |
| Método curto, sem repetição | Primeiro confere, depois guarda. A mesma regra não é copiada em duas portas: uma chama a outra |

## 15. Erros comuns

Todos foram testados. A mensagem é a que aparece no Visual Studio.

| O que você fez | O que aparece | Como resolver |
|---|---|---|
| `ana.Gols = -5;`, com o dado trancado | CS0272: `...o acessador set é inacessível` | É a proteção funcionando. Use um método |
| `public int Gols; { get; private set; }` | CS1514: `{ esperado` | Apague o ponto e vírgula depois de `Gols` |
| `{ get; private set }` | CS8180: `{ ou ; ou => esperado` | Falta o ponto e vírgula depois do `set` |
| `... { get; private set; } = ""` | CS1002: `; esperado` | Apague o `= ""`: o construtor preenche |
| `{ get; }`, sem o `set` | CS0200: `...não pode ser atribuído, pois é somente leitura` | O `MarcarGol` precisa gravar: escreva `private set;` |
| `private int Gols { get; set; }` | CS0122: `é inacessível devido ao seu nível de proteção` | O `private` foi para o lugar errado: ele fica antes do `set` |
| `throw ArgumentException(...)` | CS1955: `O membro não invocável "ArgumentException"...` | Falta o `new` |
| `const` dentro de um método e usada em outro | CS0103: `O nome "CamisaMaxima" não existe no contexto atual` | Leve a constante para a primeira linha da classe |
| `CamisaMaxima = 100;` | CS0131: `O lado esquerdo de uma atribuição deve ser uma variável...` | Constante não muda. Mude onde ela foi criada |

#### Compila, mas o resultado está errado

| O que você fez | O que aparece | Como resolver |
|---|---|---|
| `{ get; set; }`, sem `private` | O −5 entra de novo | Escreva `private` antes do `set` |
| `new ArgumentException(...)`, sem `throw` | Nada: a camisa 0 é guardada | Criou o aviso, mas não recusou. Escreva `throw` |
| `Console.WriteLine` no lugar do `throw` | O recado aparece, e a camisa 0 é guardada | Avisar não é recusar |
| `&&` no lugar de `\|\|` | A camisa 0 é aceita | Nenhum número é menor que 1 **e** maior que 99 |
| Guardou antes de conferir | A recusa aparece, mas a camisa já é 100 | Primeiro confere, depois guarda |
| `>=` no lugar de `>` | A camisa 99 é recusada | Teste no limite |

## 16. Onde isso aparece na indústria

- **Sensor com defeito:** um fio solto pode mandar um valor que não existe. O sistema recusa e registra, em vez de tratar como medida.
- **Receita de máquina:** o operador escolhe a temperatura do forno, mas o sistema só aceita valores dentro da faixa do equipamento.
- **Vários programas, um cadastro:** um site, um aplicativo e um relatório usam a mesma classe. A regra está nela, e não em cada tela.

## 17. Resumo e palavras novas

- Ler, todo mundo pode. Gravar, só a própria ficha.
- Quem quer mudar um dado pede a um método.
- Primeiro confere, depois guarda.
- `throw` recusa e diz o motivo.
- O construtor também é uma porta.
- A tabela de testes prova que a ficha está protegida.

| Palavra | O que é |
|---|---|
| Encapsulamento | Guardar os dados no objeto e controlar por onde eles mudam |
| Modificador de acesso | A palavra que diz quem pode usar: `public` ou `private` |
| Propriedade | O dado com `get` e `set`: `Gols { get; private set; }` |
| `get` e `set` | Ler e gravar |
| Validar | Conferir se o valor faz sentido antes de guardar |
| `throw` | Recusar e parar ali, com o motivo |
| `ArgumentException` | O aviso de que o valor que chegou não serve |
| `try` e `catch` | Tentar; se recusarem, fazer outra coisa |

## 18. Verifique o que aprendeu

```csharp
Elevador social = new Elevador(10);

social.Entrar(4);
social.Entrar(3);
social.Sair(2);

Console.WriteLine(social.Apresentar());

class Elevador
{
    const int MaximoDePessoas = 8;

    public int UltimoAndar { get; private set; }
    public int Pessoas { get; private set; }

    public Elevador(int andar)
    {
        if (andar < 1)
        {
            throw new ArgumentException($"Andar inválido: {andar}. Use 1 ou mais.");
        }

        UltimoAndar = andar;
    }

    public void Entrar(int quantas)
    {
        if (Pessoas + quantas > MaximoDePessoas)
        {
            throw new ArgumentException($"Não cabem mais {quantas}. O máximo é {MaximoDePessoas}.");
        }

        Pessoas = Pessoas + quantas;
    }

    public void Sair(int quantas)
    {
        Pessoas = Pessoas - quantas;
    }

    public string Apresentar()
    {
        return $"{Pessoas} de {MaximoDePessoas} pessoas";
    }
}
```

1. O que aparece na tela?
2. Quais são os dados trancados? Quem pode ler? Quem pode gravar?
3. O que acontece com a linha `social.Pessoas = 0;`? Antes ou depois de executar?
4. E com `social.Entrar(4);`, escrita no fim do programa? Qual é a mensagem?
5. E com `social.Entrar(3);` no lugar dela?
6. O que acontece com `new Elevador(0)`? Que porta conferiu?
7. Por que o 8 está numa constante?
8. O que daria errado se `Pessoas = Pessoas + quantas;` viesse antes do `if`?
9. `Sair(20)` é aceito. Que absurdo aparece na tela? Escreva a regra que falta.
10. A ficha recusou. Quem decide o que fazer depois: a ficha ou o programa?
