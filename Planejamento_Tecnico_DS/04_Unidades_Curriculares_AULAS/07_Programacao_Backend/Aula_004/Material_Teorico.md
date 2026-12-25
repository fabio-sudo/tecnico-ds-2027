# Aula 4 — Material teórico: a lista fechada e as gavetas do projeto

**Programação Back-End (BE) · SA1 — Da planilha ao objeto: o cadastro da oficina**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. As telas do console são as reais.

## 1. Onde paramos: a prensa que sumiu da conta

Na Aula 3, você trancou os dados da máquina. Ninguém de fora grava "Batata" no status. Mas o status ainda é um **texto**, e o texto é escrito dentro da classe. Olhe esta linha:

```csharp
Status = "Em manutencao";
```

Faltaram o til e o ç. O programa executa sem reclamar, e a tela fica assim:

```text
PRENSA-08     70 °C   2012     90 °C   ACIMA DO LIMITE    Em manutencao
Em manutenção: 0
```

A prensa está em manutenção, mas a conta diz **zero**. Para o computador, `"Em manutencao"` e `"Em manutenção"` são textos diferentes. **Dois sinais a menos, e a prensa sumiu da conta.**

Hoje o status deixa de ser um texto qualquer.

## 2. Texto aceita tudo. A lista fechada, não

Quantos status uma máquina pode ter? Dois: **Operando** e **Em manutenção**. Quantas posições existem no nosso time? Quatro. Quando as opções são poucas e conhecidas, dá para escrever a **lista fechada** delas.

<img src="img/lista_aberta_e_fechada.png" alt="À esquerda, o texto: Gol, gol, goleiro e Batata entram, sem aviso. À direita, a lista fechada PosicaoEmCampo, com Gol, Defesa, Meio e Ataque: Batata fica de fora" width="620">

É como a tela de escolher personagem: você **escolhe** um da lista. Não digita o nome.

Em C\#, a lista fechada se chama **enumeração**, e a palavra é `enum`.

## 3. Escrever a lista

<img src="img/partes_da_lista.png" alt="enum PosicaoEmCampo, com Gol, Defesa, Meio e Ataque entre chaves. Um valor por linha, com vírgula; o último vai sem vírgula" width="560">

- O nome da lista fica no singular: a **posição** em campo, o **status** da máquina.
- Os valores vão **sem aspas**, sem espaço e sem acento: `EmManutencao`.
- Entre um valor e outro vai **vírgula**, e não ponto e vírgula.
- A lista fica **depois** das linhas do programa, junto com as classes.

> A lista não guarda a posição de ninguém. Ela só diz **quais posições existem**. Quem guarda é a ficha.

## 4. Usar a lista

A lista vira um **tipo**, como `string` e `int`. Onde estava `string`, entra o nome dela:

```csharp
public PosicaoEmCampo Posicao { get; private set; }
```

Leia assim: "o dado se chama `Posicao`, e só aceita o que está na lista `PosicaoEmCampo`".

Para escolher um valor, escreva o nome da lista, um ponto e o valor:

```csharp
Jogador ana = new Jogador("Ana", 1, PosicaoEmCampo.Gol);
```

Para perguntar, a comparação é a mesma de sempre, sem aspas:

```csharp
if (time[i].Posicao == PosicaoEmCampo.Gol)
```

> Digite `PosicaoEmCampo` e o ponto. O Visual Studio **mostra as opções**. Você escolhe, e ninguém erra a letra.

## 5. Fora da lista, o programa nem começa

<img src="img/vs_fora_da_lista.png" alt="Visual Studio: a linha bia.MudarPosicao(PosicaoEmCampo.Batata) sublinhada em vermelho e a Lista de Erros com o CS0117, que diz que PosicaoEmCampo não contém uma definição para Batata" width="600">

1. Alguém escreveu uma posição que não existe.
2. O motivo: `"PosicaoEmCampo" não contém uma definição para "Batata"`. Em português do dia a dia: "**isso não está na lista**".

Com o texto, o engano aparecia na tela de quem usa, ou nem aparecia. Com a lista, ele aparece **na sua tela**, antes de executar.

E se o campeonato criar a posição Lateral? Você escreve **uma linha**, na lista. As fichas e o programa já podem usar.

## 6. O nome no código, o texto na tela

#### Exemplo resolvido (projeto `Codigo_Fonte/Exemplo_CopoDeAcai`)

O copo de açaí tem três tamanhos, e só três:

```csharp
enum TamanhoDoCopo
{
    Pequeno,
    Medio,
    Grande
}
```

```csharp
Console.WriteLine(rita.Tamanho);
Console.WriteLine(rita.Apresentar());
Console.WriteLine(ivo.Apresentar());
```

```text
Medio
Rita: açaí de 500 ml
Ivo: açaí de 700 ml
```

A primeira linha mostrou `Medio`, **sem acento**: é o nome que está no código. Para quem compra, a gente mostra outra coisa. Um método olha o valor da lista e **responde** o que interessa:

```csharp
public int CalcularMl()
{
    if (Tamanho == TamanhoDoCopo.Pequeno)
    {
        return 300;
    }
    else if (Tamanho == TamanhoDoCopo.Medio)
    {
        return 500;
    }
    else
    {
        return 700;
    }
}
```

Quando o que falta é só o acento ou o espaço, o método responde um texto. Nas aulas, ele se chama `DescreverStatus`:

| No código | Na tela |
|---|---|
| `StatusDaMissao.Disponivel` | Disponível |
| `StatusDaMissao.EmAndamento` | Em andamento |
| `StatusDaMissao.Concluida` | Concluída |

O texto com acento fica escrito **num lugar só**. Se ele estiver errado, você corrige uma vez.

## 7. Uma ficha dentro da outra

No quadro de missões, cada cartão diz **quem faz**. Quem faz também é uma ficha: tem nome e nível. Então a missão guarda a ficha inteira, e não só o nome:

```csharp
public Personagem Heroi { get; private set; }
```

<img src="img/ficha_dentro_da_ficha.png" alt="A ficha gato, uma Missao, tem no campo Heroi uma seta para a ficha lia, um Personagem com nível 5. gato.Heroi.Nome dá Lia" width="600">

- O tipo do dado é a **classe** `Personagem`.
- Ao criar a missão, passe a **variável**, sem aspas: `new Missao("Resgatar o gato", lia)`.
- Para chegar ao nome, use o ponto **duas vezes**: `gato.Heroi.Nome`.

A missão não tem uma cópia. Ela aponta para a **mesma** ficha. Se a Lia subir de nível, a missão já enxerga o nível novo.

## 8. O valor serve, mas a hora está errada

Na Aula 3, o porteiro recusava **valores**: a camisa 0, o limite de −300 °C. Agora existe outro motivo para recusar. Uma missão que ninguém começou pode ser concluída?

<img src="img/caminho_do_status.png" alt="O caminho da ordem de serviço: de Aberta, com Iniciar(tecnico), para Em andamento; com Concluir, para Concluída. Pular direto de Aberta para Concluída é recusado, fora de hora" width="600">

O caminho tem ordem. Antes de andar, o método confere **onde a ficha está**:

```csharp
public void Iniciar()
{
    if (Status != StatusDaMissao.Disponivel)
    {
        throw new InvalidOperationException($"{Nome} está {DescreverStatus()}. Só dá para iniciar uma missão Disponível.");
    }

    Status = StatusDaMissao.EmAndamento;
}
```

- `!=` é **diferente de**. A pergunta é: "está em outro lugar?".
- `InvalidOperationException` diz: *a operação não vale agora*.
- Primeiro confere, depois muda. Igual à Aula 3.

São dois avisos, para dois motivos:

| O motivo da recusa | O aviso | Exemplo |
|---|---|---|
| O **valor** não serve | `ArgumentException` | Técnico sem nome; camisa 0 |
| A **hora** está errada | `InvalidOperationException` | Concluir uma ordem que ninguém começou |

A mensagem diz **onde a ficha está** e **o que precisava**:

```text
Unhandled exception. System.InvalidOperationException: Abrir o portão está Disponível. Só dá para concluir uma missão Em andamento.
```

## 9. Um arquivo para cada classe

O `Program.cs` está crescendo. Na oficina, ele tem o programa, a máquina e, hoje, ainda chegam a ordem e duas listas. Procurar qualquer coisa vira uma caça ao tesouro.

A solução é a mesma da oficina de verdade: **gavetas**.

<img src="img/gavetas_do_projeto.png" alt="O projeto AT04_QuadroDeMissoes com a pasta Missoes, que tem Missao.cs e StatusDaMissao.cs, a pasta Personagens, com Personagem.cs, e o Program.cs fora das pastas. O programa abre as gavetas com using" width="620">

- Cada **pasta** é um assunto: `Missoes`, `Personagens`.
- Cada **arquivo** tem **uma** classe ou **uma** lista, com o mesmo nome: a classe `Missao` mora em `Missao.cs`.
- O `Program.cs` fica só com o programa.

A tela não muda. O que muda é o tempo para **achar** as coisas, e duas pessoas podem mexer em arquivos diferentes sem conflito.

## 10. O endereço, o using e o public

Quando a classe vai para uma gaveta, ela ganha um **endereço**. É o `namespace`:

<img src="img/partes_do_arquivo.png" alt="O arquivo Missao.cs: 1, using AT04_QuadroDeMissoes.Personagens abre a outra gaveta; 2, namespace AT04_QuadroDeMissoes.Missoes é o endereço, projeto ponto pasta; 3, public class, para as outras gavetas enxergarem" width="640">

1. `using` **abre outra gaveta**. Fica na primeira linha do arquivo. A missão usa a classe `Personagem`, que mora em `Personagens`.
2. `namespace` é o **endereço**: o nome do projeto, um ponto e o nome da pasta. O Visual Studio escreve sozinho.
3. `public`, na frente da classe e da lista: as outras gavetas podem usar.

A regra do dia: **toda classe e toda lista que tem arquivo próprio começa com `public`**.

Na ementa do curso, isso se chama **pacote**. Em C\#, a palavra é `namespace`.

Se faltar um `using`, a classe existe, mas o programa não acha:

<img src="img/vs_falta_o_using.png" alt="Visual Studio: o Program.cs tem só o using da pasta Missoes, as linhas com Personagem estão sublinhadas em vermelho e a Lista de Erros mostra o CS0246, que pergunta se falta uma diretiva using" width="620">

1. Só uma gaveta foi aberta: `Missoes`.
2. `Personagem` mora em outra.
3. A própria mensagem dá a dica: *está faltando uma diretiva using*. São seis erros e **um** motivo só.

## 11. Levar uma classe para a gaveta, no Visual Studio

Faça com **uma classe de cada vez** e execute no fim.

1. No **Gerenciador de Soluções**, clique com o botão direito no projeto: **Adicionar > Nova Pasta**. Dê o nome, no plural e sem acento: `Personagens`.
2. Clique com o botão direito na pasta: **Adicionar > Classe...**. O nome é o da classe: `Personagem.cs`. Clique em **Adicionar**.
3. O arquivo novo vem com o `namespace` pronto e uma classe **vazia**.
4. No `Program.cs`, **recorte** a classe inteira, da palavra `class` até a última chave dela.
5. No arquivo novo, **cole no lugar** da classe vazia. Escreva `public` antes de `class`.
6. Na primeira linha do `Program.cs`, escreva o `using`.
7. Execute. A tela tem que ser a mesma.

Para a lista, o caminho é igual. O Visual Studio cria uma classe, e você troca por `public enum`:

<img src="img/vs_gavetas.png" alt="Visual Studio: o arquivo StatusDaMissao.cs, com o namespace AT04_QuadroDeMissoes.Missoes e public enum StatusDaMissao, e o Gerenciador de Soluções com as pastas Missoes e Personagens" width="600">

#### Exemplo resolvido (projeto `Codigo_Fonte/Exemplo_ShowOrganizado`)

Um festival inteiro, já nas gavetas: a pasta `Bandas` e a pasta `Shows`. Cada show guarda a banda, e o status segue o caminho Marcado, No palco e Encerrado:

```text
19h - Nota Sete (samba): Encerrado
21h - Os Parafusos (rock): No palco
23h - Nota Sete (samba): Marcado
```

É um bom modelo para o desafio: deixe aberto ao lado.

## 12. A oficina

A **ordem de serviço** é o pedido de conserto de uma máquina. Ela segue o desenho do quadro de missões:

| No quadro de missões | Na oficina |
|---|---|
| A missão | A ordem de serviço |
| A missão guarda a pessoa | A ordem guarda a máquina |
| Disponível, Em andamento, Concluída | Aberta, Em andamento, Concluída |
| `Iniciar()` | `Iniciar(tecnico)`: diz **quem** vai fazer |
| `Concluir()` | `Concluir()` |

Há uma novidade: a ordem só sai do lugar com o **nome do técnico**. Na planilha antiga, a ordem 102 está Concluída, e ninguém sabe quem fez.

## 13. O nome que ficou registrado

A PRENSA-02 travou de novo. A ordem 101 diz: *Trocar o sensor de temperatura, Concluída, Carla Dias*. Dá para perguntar à Carla o que ela encontrou.

E a PRENSA-05? A ordem 102 estava Concluída, sem nome. Quem fez? O serviço foi feito mesmo? Alguém pode ligar a prensa com segurança?

Saber **quem fez, o quê e quando** se chama **rastreabilidade**.

> O programa garante que **existe um nome**. Ele não garante que o nome é **verdadeiro**. Isso continua sendo com as pessoas.

## 14. Código limpo nas listas e nas gavetas

| Regra | Hoje |
|---|---|
| O nome diz o que é | `StatusDaOrdem`, e não `Status2` ou `Tipo` |
| Sem repetição | O texto com acento fica só no `DescreverStatus` |
| Cada coisa no seu lugar | Um arquivo por classe, com o mesmo nome; uma pasta por assunto |

## 15. Erros comuns

Todos foram testados. A mensagem é a que aparece no Visual Studio.

| O que você fez | O que aparece | Como resolver |
|---|---|---|
| `PosicaoEmCampo.Batata` | CS0117: `...não contém uma definição para "Batata"` | Não está na lista. Escolha um que esteja |
| `PosicaoEmCampo.meio` | CS0117: `...não contém uma definição para "meio"` | Maiúscula conta: `Meio` |
| `bia.MudarPosicao(Meio);` | CS0103: `O nome "Meio" não existe no contexto atual` | Falta o nome da lista e o ponto |
| `bia.MudarPosicao("Meio");` | CS1503: `não é possível converter de "string" para "PosicaoEmCampo"` | Sem aspas: `PosicaoEmCampo.Meio` |
| `if (time[i].Posicao == "Gol")` | CS0019: `O operador "==" não pode ser aplicado...` | Compare com `PosicaoEmCampo.Gol` |
| `Gol;` dentro da lista | CS1003: `Erro de sintaxe, "," esperado` | Na lista é vírgula |
| `Em andamento` dentro da lista | CS1003: `Erro de sintaxe, "," esperado` | Sem espaço: `EmAndamento` |
| `"Gol"` dentro da lista | CS1001: `Identificador esperado` | Os valores vão sem aspas |
| A lista antes das linhas do programa | CS8803: `As instruções de nível superior precisam preceder...` | Leve a lista para baixo, junto com as classes |
| `new Missao("Abrir o portão", "Theo")` | CS1503: `não é possível converter de "string" para "Personagem"` | A missão quer a ficha: passe a variável `theo` |
| Faltou um `using` | CS0246: `O nome do tipo ou do namespace "Personagem" não pode ser encontrado...` | Abra a gaveta, na primeira linha do arquivo |
| `using` no meio do programa | CS1529: `Uma cláusula using deve preceder todos os outros elementos...` | Leve o `using` para a primeira linha |
| `using AT04_QuadroDeMissoes.Missao;` | CS0234: `O nome de tipo ou namespace "Missao" não existe no namespace...` | O `using` leva o nome da **pasta**: `Missoes` |
| A classe do arquivo próprio ficou sem `public` | CS0053: `Acessibilidade inconsistente...` | Escreva `public` antes de `class` ou de `enum` |
| Copiou a classe e não apagou do `Program.cs` | CS0053: `Acessibilidade inconsistente...` | Há duas classes com o mesmo nome. Apague a do `Program.cs` |
| Colou a classe **dentro** da classe vazia | CS0542: `nomes de membro não podem ser os mesmos do seu tipo...` | Cole **no lugar** dela |
| `public class StatusDaOrdem`, com a lista dentro | CS1519: `Invalid token ',' in a member declaration` | Troque `class` por `enum` |

#### Compila, mas o resultado está errado

| O que você fez | O que aparece | Como resolver |
|---|---|---|
| Mostrou `{Status}` no lugar de `{DescreverStatus()}` | `EmManutencao` na tela | Chame o método |
| Mostrou `{Heroi}` no lugar de `{Heroi.Nome}` | `Personagem` na tela | Falta dizer **o que** da ficha: `.Nome` |
| `==` no lugar de `!=` na conferência | A missão Em andamento é recusada | A pergunta é "está em **outro** lugar?" |
| Mudou o status antes de conferir | Toda missão é recusada | Primeiro confere, depois muda |
| Esqueceu a conferência no `Concluir` | A ordem 103 fica Concluída, sem técnico | É a falha da planilha. Escreva o `if` |

## 16. Onde isso aparece na indústria

- **Painel da linha:** cada máquina mostra Operando, Parada ou Em manutenção. O sistema conta por status. Com texto digitado, a conta não fecha.
- **Pedido e entrega:** em qualquer aplicativo de entrega, o pedido passa por Recebido, Em preparo, Saiu e Entregue. Ninguém pula de Recebido para Entregue.
- **Projeto com muita gente:** um sistema de verdade tem centenas de classes. Sem pastas e endereços, ninguém trabalha junto.

## 17. Resumo e palavras novas

- Poucas opções, sempre as mesmas: faça uma lista fechada.
- Fora da lista, o programa nem começa.
- O nome sem acento fica no código; o texto bonito, no `DescreverStatus`.
- Uma ficha pode guardar outra ficha.
- O valor pode servir e a hora estar errada.
- Uma gaveta por assunto, um arquivo por classe, `public` na frente e `using` para abrir.

| Palavra | O que é |
|---|---|
| Enumeração (`enum`) | A lista fechada de valores que um dado pode ter |
| `InvalidOperationException` | O aviso de que a operação não vale agora |
| Pacote (`namespace`) | O endereço da classe: projeto.pasta |
| `using` | Abre uma gaveta: deixa usar o que está em outro endereço |
| Ordem de serviço | O pedido de conserto de uma máquina |
| Rastreabilidade | Saber quem fez, o quê e quando |

## 18. Verifique o que aprendeu

```csharp
Porta sala = new Porta("Laboratório");

sala.Fechar();
sala.Trancar();

Console.WriteLine(sala.Apresentar());

enum StatusDaPorta
{
    Aberta,
    Fechada,
    Trancada
}

class Porta
{
    public string Lugar { get; private set; }
    public StatusDaPorta Status { get; private set; }

    public Porta(string lugar)
    {
        Lugar = lugar;
        Status = StatusDaPorta.Aberta;
    }

    public void Abrir()
    {
        if (Status == StatusDaPorta.Trancada)
        {
            throw new InvalidOperationException($"{Lugar} está {Status}. Destranque primeiro.");
        }

        Status = StatusDaPorta.Aberta;
    }

    public void Fechar()
    {
        Status = StatusDaPorta.Fechada;
    }

    public void Trancar()
    {
        if (Status != StatusDaPorta.Fechada)
        {
            throw new InvalidOperationException($"{Lugar} está {Status}. Só dá para trancar uma porta Fechada.");
        }

        Status = StatusDaPorta.Trancada;
    }

    public string Apresentar()
    {
        return $"{Lugar}: {Status}";
    }
}
```

1. O que aparece na tela?
2. Quais são os valores da lista? Em qual deles a porta nasce?
3. O que acontece com a linha `sala.Status = StatusDaPorta.Aberta;`? Antes ou depois de executar?
4. E com `sala.Abrir();`, escrita no fim do programa? Qual é a mensagem?
5. E se a linha `sala.Fechar();` for apagada?
6. O valor não servia ou a hora estava errada? Qual é o nome do aviso?
7. A porta está trancada, e alguém chama `Fechar()`. O que aparece na tela? Por que isso é um problema?
8. Falta um método nesta classe. Qual? O que ele precisa conferir?
9. Esta classe não tem `DescreverStatus`. Por que a tela ficou boa mesmo assim?
10. A classe vai para `Portas/Porta.cs`, num projeto chamado `Escola`. Qual é o `namespace`? Que linha o `Program.cs` ganha? Que palavra a classe precisa ter na frente?
