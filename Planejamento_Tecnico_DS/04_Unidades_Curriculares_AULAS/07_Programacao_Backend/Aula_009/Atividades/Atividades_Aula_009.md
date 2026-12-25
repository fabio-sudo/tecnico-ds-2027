# Aula 9 — Caderno de atividades

**Programação Back-End (BE) · SA2 — Uma oficina, muitos equipamentos**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `BE\Aula09` e salve nela os treinos de hoje. A oficina continua no repositório da **dupla**.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Retomada: a fila de if | Individual, no papel e no Visual Studio | 15 min | E1 |
| AT02 | Dinâmica: o mesmo pedido | Em grupos de quatro, com cartas | 14 min | E2 |
| AT03 | Prática guiada: todos atacam | Individual, no Visual Studio, junto com o docente | 40 min | E3 |
| AT04 | Prática guiada: a sala do barril | Em dupla com as placas; depois individual, no Visual Studio | 28 min | E4 |
| AT05 | **Desafio da SA2:** façam a sua inspeção | **Em dupla**, no Visual Studio, no draw.io e no GitHub | 76 min | E5 |
| AT06 | Complementar: a playlist misturada | Individual, no Visual Studio | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com o código para completar | Em dupla, com o docente | 76 min | No lugar do enunciado da AT05, por indicação do docente |

Na última página está o **fechamento**: o semáforo da aula e da dupla (E6). A atividade para fazer fora da aula tem um roteiro separado: `Roteiro_BE-NP1b`.

**Arquivos prontos** (entregues pelo docente):

- na pasta `Codigo_Fonte`: `AT01_AFilaDeIf`, `AT03_TodosAtacam` e `AT06_PlaylistMisturada`, os pontos de partida; `Exemplo_TreinoDoTime` e `Exemplo_NaTomada`, os exemplos da aula; e `AT05_BlocosParaCopiar.txt`;
- na pasta `Atividades/drawio`: `AT05_Oficina_v4.drawio` e `Pecas_Interface.drawio`;
- as cartas da AT02 e as placas da AT04, em papel.

Guias das ferramentas (os mesmos de Lógica, na pasta `01_Logica_de_Programacao/Ferramentas`):

- Visual Studio: seções 9 (erros), 10 (abrir um projeto), 21 (renomear) e 23 (procurar no projeto);
- Git: seções 23 (o ciclo de todo dia) e 38 (`git pull`);
- draw.io: seções 7 (salvar), 8 (abrir) e 9 (exportar PNG).

---

## AT01 — Retomada: a fila de if

- **Contextualização:** o jogo tem uma classe só, com um dado `Tipo`. Cada ação pergunta o tipo antes de responder. **Não vale nota:** serve para ver como você lê um `if`.
- **Objetivo:** prever a tela e descobrir por que esse jeito dá problema quando o jogo cresce.
- **Tempo estimado:** 15 min (papel 7, tela 4, conversa 4).
- **Recursos:** este caderno; o projeto `AT01_AFilaDeIf`; Material Teórico, seção 1.
- **Conhecimentos envolvidos:** retomada de classe, `if` e `foreach`; preparação do 4.6 Polimorfismo (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** Aulas 1 a 8 de Back-End.
- **Entregáveis:** as respostas abaixo.
- **Critérios de avaliação:** diagnóstica, sem nota (MSEP p. 125).
- **Evidências esperadas:** a tabela preenchida e as cinco respostas.

Leia **sem executar**. São os dois métodos da classe `Personagem`:

```csharp
public string Atacar()
{
    if (Tipo == "guerreiro")
    {
        return "golpe de espada";
    }
    else if (Tipo == "mago")
    {
        return "bola de fogo";
    }
    else
    {
        return "flecha certeira";
    }
}

public string Defender()
{
    if (Tipo == "guerreiro")
    {
        return "levanta o escudo";
    }
    else
    {
        return "cria uma barreira de magia";
    }
}
```

<div style="break-before: page"></div>

1. A Bruna é `"guerreiro"`, o Milo é `"mago"` e a Nina é `"arqueiro"`. O que cada um responde?

| | `Atacar()` | `Defender()` |
|---|---|---|
| Bruna | | |
| Milo | | |
| Nina | | |

2. Abra o projeto e execute. Você acertou? \_\_\_\_\_\_\_\_\_\_ O que está estranho? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. O programa avisou alguém desse problema? \_\_\_\_\_\_\_\_\_\_
4. Vai chegar a curandeira. Em quantos métodos alguém precisa mexer? \_\_\_\_\_\_\_\_\_\_ E se o jogo tiver **dez** ações? \_\_\_\_\_\_\_\_\_\_
5. Quem deveria saber como o arqueiro se defende? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

> **Não conserte agora.** Na AT03, a fila some inteira.

<div style="break-before: page"></div>

## AT02 — Dinâmica: o mesmo pedido

- **Contextualização:** uma pessoa faz um pedido só para o grupo todo. Cada um responde do seu jeito.
- **Objetivo:** perceber que quem pede não precisa saber quem vai responder.
- **Tempo estimado:** 14 min (cartas 2, três rodadas 8, fechamento 4).
- **Recursos:** as oito cartas do grupo; Material Teórico, seção 2.
- **Conhecimentos envolvidos:** 4.6 Polimorfismo (PC p. 50). **Capacidades desenvolvidas:** BE-CT01 (PC p. 48).
- **Requisitos:** nenhum. **Entregáveis:** a tabela abaixo. **Evidências esperadas:** as respostas do grupo.
- **Critérios de avaliação:** formativa, sem nota. O grupo explica por que o pedido não mudou.

**Regras**

1. Cada pessoa pega uma carta e **não mostra**. As outras ficam no monte.
2. O docente faz o pedido. Cada um escreve a sua resposta em **uma frase**, sem dizer quem é.
3. Uma pessoa por vez lê a frase. O grupo adivinha quem é.
4. Nova rodada, cartas novas. Na terceira, **a carta em branco tem que entrar**: quem pegar inventa um papel.

| Rodada | O pedido | Eu era | Eu respondi |
|---|---|---|---|
| 1 | Comece o trabalho! | | |
| 2 | Se proteja! | | |
| 3 | Comemore! | | |

**Para fechar**

- Quem fez o pedido precisou saber quem era quem? \_\_\_\_\_\_\_\_\_\_
- Quando entrou a carta inventada, o pedido mudou? \_\_\_\_\_\_\_\_\_\_ O que mudou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- Volte à AT01. O que está diferente no jeito de pedir? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT03 — Prática guiada: todos atacam, cada um do seu jeito

- **Contextualização:** o grupo da Aula 8 está de volta, com as classes `Guerreiro`, `Mago` e `Arqueiro`. Hoje, um pedido só tem que servir para todos.
- **Objetivo:** prometer um método na base e responder em cada derivada, sem `if` por tipo.
- **Tempo estimado:** 40 min.
- **Recursos:** o projeto `AT03_TodosAtacam`; Material Teórico, seções 3 a 7.
- **Conhecimentos envolvidos:** 4.6 Polimorfismo (PC p. 50); retomada de 4.8.1 Herança.
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Utilizar técnicas de código limpo (clean code) (PC p. 48).
- **Requisitos:** AT01.
- **Entregáveis:** o projeto em `BE\Aula09`, com os quatro personagens na tela.
- **Critérios de avaliação:** formativa, sem nota. O programa se comporta como esperado em cada passo.
- **Evidências esperadas:** a tela do passo 6.

Copie o projeto para `BE\Aula09`, abra e execute. Aparecem só os três nomes.

#### A promessa (10 min)

**Passo 1 — Peça.** No `foreach`, peça o ataque de cada um e execute:

```csharp
Console.WriteLine($"- {personagem.Nome}: {personagem.Atacar()}");
```

Não compila. Quem não sabe atacar, segundo a mensagem? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Passo 2 — Prometa.** No fim da classe `Personagem`, escreva a promessa. Repare: ponto e vírgula, **sem chaves**.

```csharp
public abstract string Atacar();
```

Execute e olhe a Lista de Erros. Quantos `CS0534` apareceram? \_\_\_\_\_\_\_\_\_\_ Quem está devendo? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### As respostas (14 min)

**Passo 3 — O guerreiro.** No fim da classe `Guerreiro`:

```csharp
public override string Atacar()
{
    return "golpe de espada, 30 de dano";
}
```

Execute. Quantos erros sobraram? \_\_\_\_\_\_\_\_\_\_

**Passo 4 — O mago, com você.** O ataque dele gasta mana. Antes do `return`, chame um método que o mago já tem. Resposta: `bola de fogo, 45 de dano`.

**Passo 5 — O arqueiro, sozinho.** Ele também gasta alguma coisa. Resposta: `flecha certeira, 20 de dano`. Execute:

```text
O GRUPO ATACA
- Bruna: golpe de espada, 30 de dano
- Milo: bola de fogo, 45 de dano
- Nina: flecha certeira, 20 de dano
```

Quantos `if` perguntam o tipo do personagem? \_\_\_\_\_\_\_\_\_\_

#### Chegou um tipo novo (8 min)

**Passo 6 — A curandeira.** Escreva a classe `Curandeiro`. A Lia não tem dado novo. Quando pedem o ataque, ela responde: `não ataca: cura o grupo, 25 de vida`. Crie a Lia no programa e ponha no grupo.

```text
- Lia: não ataca: cura o grupo, 25 de vida
```

Que linhas do `foreach` você mudou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ E da classe `Personagem`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Quebre de propósito (5 min)

**Passo 7.** No `Guerreiro`, apague **só** a palavra `override` e execute. Aparecem um erro e um aviso. O que o aviso manda fazer? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Ponha de volta e execute.

**Passo 8.** Olhe o passo 2 de novo. Na AT01, alguém esqueceu o arqueiro, e ninguém soube. Aqui, dá para esquecer? \_\_\_\_\_\_\_\_\_\_ Quem avisa? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

> **Os últimos 3 minutos são do docente:** ele mostra o `virtual`, a resposta padrão. Só observe.

<div style="break-before: page"></div>

## AT04 — Prática guiada: a sala do barril

- **Contextualização:** a bola de fogo explode numa sala. Acerta quem está lá, e também um barril e uma porta.
- **Objetivo:** decidir entre classe base e interface e escrever a primeira interface.
- **Tempo estimado:** 28 min (Parte A 6, Parte B 22).
- **Recursos:** as duas placas; o **seu** projeto da AT03; Material Teórico, seções 8 a 11.
- **Conhecimentos envolvidos:** 4.5 Interface; 4.6 Polimorfismo (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** AT03.
- **Entregáveis:** o projeto com a tela da sala.
- **Critérios de avaliação:** formativa, sem nota. Quem não é da família entra pelo contrato.
- **Evidências esperadas:** a tela e a tabela da Parte A.

#### Parte A — Família ou habilidade? (6 min, em dupla)

O docente mostra dois. **O que junta os dois?** No "já", levantem a placa: **É UM**, se são da mesma família; **SABE**, se só têm a mesma habilidade.

| | Os dois | É um… | Sabe… |
|---|---|---|---|
| 1 | O guerreiro e o mago | | |
| 2 | O celular e o violão | | |
| 3 | O gato e o cachorro | | |
| 4 | O pato e o avião | | |
| 5 | A prensa e o torno | | |
| 6 | A prensa e o quadro de ferramentas | | |

#### Parte B — O contrato (22 min, individual)

1. **Pense.** Se o `Barril` herdasse de `Personagem`, o que o C\# ia cobrar dele? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. **Escreva o contrato.** Crie a pasta `Cenario`. Nela, use **Adicionar > Classe**, com o nome `IAtingivel.cs`, e troque `class` por `interface`:

```csharp
public interface IAtingivel
{
    string Nome { get; }
    void ReceberDano(int pontos);
}
```

3. **O personagem assina.** Ponha o contrato na classe `Personagem` e o `using` no alto do arquivo. Execute.

```csharp
using AT03_TodosAtacam.Cenario;          // no alto
public abstract class Personagem : IAtingivel
```

A tela mudou? \_\_\_\_\_\_\_\_\_\_ Por que o C\# não reclamou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

4. **O barril assina, mas não cumpre.** Na pasta `Cenario`, crie `Barril : IAtingivel`, vazia. Execute. O que falta? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

5. **O barril cumpre.** Ele tem `Nome` e `Estado`, um texto. Nasce `"inteiro"`. Quando recebe dano, fica `"em pedaços"`. Escreva os dados, o construtor e o método. Não use `override`: não há resposta da base para trocar.

6. **A explosão.** No fim do programa. O `using` da pasta `Cenario` vai no alto:

```csharp
Barril barril = new Barril("Barril de óleo");

List<IAtingivel> sala = new List<IAtingivel>();
sala.Add(bruna);
sala.Add(milo);
sala.Add(barril);

Console.WriteLine();
Console.WriteLine("A BOLA DE FOGO EXPLODE NA SALA");

foreach (IAtingivel alvo in sala)
{
    alvo.ReceberDano(45);
    Console.WriteLine($"- {alvo.Nome} levou 45 de dano");
}

Console.WriteLine($"{bruna.Nome}: {bruna.Vida} de vida");
Console.WriteLine($"{barril.Nome}: {barril.Estado}");
```

7. **A porta, sozinho.** Escreva a `Porta`: nasce `"trancada"` e, com dano, fica `"arrombada"`. Ponha na sala.

```text
A BOLA DE FOGO EXPLODE NA SALA
- Bruna levou 45 de dano
- Milo levou 45 de dano
- Barril de óleo levou 45 de dano
- Porta do castelo levou 45 de dano
Bruna: 55 de vida
Barril de óleo: em pedaços
Porta do castelo: arrombada
```

8. Dentro do `foreach` da sala, dá para mostrar `alvo.Vida`? \_\_\_\_\_\_\_\_\_\_ Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT05 — Desafio da SA2: façam a sua inspeção

- **Contextualização:** o supervisor da Horizonte pediu: "quero **um relatório só**, com tudo o que passa por inspeção de manhã". Tem prensa, tem torno e tem um quadro de ferramentas, que nem é equipamento. Cada um se confere de um jeito.
- **Objetivo:** fazer cada tipo responder à inspeção do seu jeito, com um `foreach` só.
- **Tempo estimado:** 76 min (preparação 6, Parte A 24, Parte B 22, Parte C 10, Parte D 14).
- **Recursos:** o repositório da dupla; Visual Studio; draw.io; Terminal; `AT05_BlocosParaCopiar.txt`; `AT05_Oficina_v4.drawio`; as suas AT03 e AT04, abertas ao lado; Material Teórico, seções 3 a 16.
- **Conhecimentos envolvidos:** 4.6 Polimorfismo e 4.5 Interface (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Utilizar técnicas de código limpo (clean code) (PC p. 48); BE-CS03 — Demonstrar inteligência emocional (PC p. 49).
- **Requisitos:** AT03 e AT04; a oficina da Aula 8.
- **Entregáveis:** o repositório da dupla com quatro commits novos e o diagrama versão 4.
- **Critérios de avaliação:** formativa, sem nota. Lista V1 a V8, no fim da atividade.
- **Evidências esperadas:** a tabela INSPEÇÃO DO DIA com oito linhas; os testes T1 a T4; os commits das duas pessoas.

> **Hoje os papéis invertem de novo.** A **Pessoa 1** digita as Partes A e D. A **Pessoa 2** digita as Partes B e C. Quem não digita lê, confere e pergunta. Executem a cada passo e só avancem quando funcionar.

#### Preparação (6 min)

1. **As duas pessoas**, cada uma no seu computador: `git pull`. Abram o projeto e executem. É a tela do fim da Aula 8? \_\_\_\_\_\_\_\_\_\_
2. O diagrama versão 3 ficou pronto? Se não, combinem quem termina na Parte D.
3. Quantas linhas tem o `Program.cs` agora? Olhem o último número, à esquerda do código: \_\_\_\_\_\_\_\_\_\_

#### Parte A — Um pedido só (24 min · digita a Pessoa 1)

1. **O nome.** Na `Prensa`, cliquem em `CalcularSituacao` e renomeiem para `Inspecionar` (**Ctrl + R, Ctrl + R**). Façam o mesmo na `Torno`. Executem: a tela não muda.
2. **A promessa.** Todo equipamento passa por inspeção. Escrevam a promessa no fim da classe `Equipamento`. Executem e leiam os erros **e os avisos**. O que falta na `Prensa` e na `Torno`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Consertem.
3. **O relatório.** No programa, logo depois da linha que mostra `Em manutenção`, escrevam a tabela nova: uma linha em branco, o título `INSPEÇÃO DO DIA` e um `foreach` na lista `equipamentos`, com esta linha:

```csharp
Console.WriteLine($"{equipamento.Nome,-12}{equipamento.Inspecionar()}");
```

4. **Cada um conta a sua medida.** O supervisor quer ver o número. Mudem o `Inspecionar` da `Prensa`:

```csharp
public override string Inspecionar()
{
    string medida = $"{UltimaLeitura} °C (até {LimiteDeTemperatura})";

    if (UltimaLeitura > LimiteDeTemperatura)
    {
        return $"ACIMA DO LIMITE: {medida}";
    }
    else
    {
        return $"Dentro do limite: {medida}";
    }
}
```

Agora a `Torno`, sem olhar para baixo. A unidade é `rpm`.

5. **O que sobrou?** O relatório já mostra tudo. Apaguem as tabelas `PRENSAS` e `TORNOS` inteiras.
6. **Uma lista só.** Para que servem agora as listas `prensas` e `tornos`? Só para encher a `equipamentos`. Então:
    - a lista `prensas` passa a ser `List<Equipamento> equipamentos = new List<Equipamento>();`
    - os `prensas.Add` e os `tornos.Add` viram `equipamentos.Add`;
    - apaguem a lista `tornos` e o trecho que copiava as duas listas para a `equipamentos`.
7. Executem. No cadastro de quem fez o cartão X:

```text
INSPEÇÃO DO DIA
PRENSA-02   Dentro do limite: 76 °C (até 80)
PRENSA-05   Dentro do limite: 31 °C (até 95)
PRENSA-08   ACIMA DO LIMITE: 90 °C (até 70)
PRENSA-11   Dentro do limite: 85 °C (até 85)
PRENSA-12   Dentro do limite: 75 °C (até 75)
TORNO-01    Dentro do limite: 1800 rpm (até 2000)
TORNO-02    ACIMA DO LIMITE: 1650 rpm (até 1500)
```

No cartão Y, a PRENSA-12 vem antes da PRENSA-11. Com quantas linhas ficou o `Program.cs`? \_\_\_\_\_\_\_\_\_\_

8. **Pessoa 1** grava e envia. Depois, avisa: "enviei".

```powershell
git add .
git commit -m "Cada equipamento faz a sua inspeção"
git push
```

<div style="break-before: page"></div>

#### Parte B — O quadro de ferramentas (22 min · digita a Pessoa 2)

1. **Pessoa 2**, no seu computador: `git pull`. Executem.
2. O quadro de ferramentas também passa por inspeção: alguém conta se está tudo pendurado. Ele tem ano, status e vai para a manutenção? Então: "todo quadro **é um** equipamento" é verdade? \_\_\_\_\_\_\_\_\_\_ O que ele **sabe** fazer? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. **O contrato.** Criem a pasta `Inspecoes`. Nela, a interface `IInspecionavel`, com o `Nome`, só para ler, e o `Inspecionar`, que responde um texto.
4. **O equipamento assina.** Na classe `Equipamento`, ponham o contrato e o `using` da pasta. Executem: a tela é a mesma. O que mais foi preciso escrever na `Equipamento`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. **O quadro.** Na pasta `Inspecoes`, criem a classe `QuadroDeFerramentas`, que assina o contrato:

| Dado ou método | O que é | O que recusa |
|---|---|---|
| `Nome` | texto | |
| `Ganchos` | número inteiro: um gancho para cada ferramenta | |
| `Penduradas` | número inteiro: as que estavam no lugar | |
| Construtor | recebe nome e ganchos | Menos de 1 gancho: `ArgumentException` |
| `RegistrarContagem(int penduradas)` | guarda a contagem | Menos de 0, ou mais do que os ganchos: `ArgumentException` |
| `Inspecionar()` | `INCOMPLETO: 22 de 24 ferramentas` ou `Completo: 24 de 24 ferramentas` | |

6. **No programa**, antes da linha em branco da `INSPEÇÃO DO DIA`: criem o `quadro01`, chamado `QUADRO-01`, com **24** ganchos. Registrem a contagem de hoje: **22**.
7. **A lista do contrato.** Embaixo do quadro, criem a lista `inspecoes`, de `IInspecionavel`. Ponham nela todos os equipamentos, com um `foreach`, e o quadro, com um `Add`.
8. No `foreach` da tabela, troquem o tipo e a lista: `foreach (IInspecionavel item in inspecoes)`. Acertem a linha de dentro. Executem. Entrou a oitava linha:

```text
QUADRO-01   INCOMPLETO: 22 de 24 ferramentas
```

<div style="break-before: page"></div>

9. Testem, uma linha por vez, logo depois de `inspecoes.Add(quadro01);`. Escrevam o que esperam, executem e apaguem a linha:

| Teste | Linha | Esperado&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Apareceu&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|
| T1 | `quadro01.RegistrarContagem(30);` | | |
| T2 | `equipamentos.Add(quadro01);` | | |
| T3 | `quadro01.EnviarParaManutencao();` | | |

10. **Pessoa 2** grava e envia, com a mensagem `O quadro de ferramentas entra na inspeção`.

#### Parte C — A segunda medida (10 min · digita a Pessoa 2)

O supervisor voltou: "a prensa também **vibra**, e a ferramenta do torno **gasta**". Só essas duas classes sabem disso.

1. Abram `AT05_BlocosParaCopiar.txt`. O **Bloco 1** vai na `Prensa`, o **Bloco 2**, na `Torno`, e o **Bloco 3**, no programa. O arquivo diz o lugar de cada um.
2. Mudem o `Inspecionar` da `Prensa`. A `medida` ganha a vibração, e o `if` ganha uma segunda pergunta, com **ou** (`||`). O texto fica assim: `76 °C (até 80), 4 mm/s (até 7)`.
3. Na `Torno`, é o desgaste: `1800 rpm (até 2000), ferramenta 35% gasta (até 80)`.
4. **Antes de executar:** a PRENSA-11 estava dentro do limite, com 85 °C. A vibração dela é 9 mm/s. O que vai aparecer? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Executem.
5. Quantas linhas mudaram no `foreach` da inspeção? \_\_\_\_\_\_\_\_\_\_ E na `Equipamento`? \_\_\_\_\_\_\_\_\_\_ E na `IInspecionavel`? \_\_\_\_\_\_\_\_\_\_
6. **T4:** depois de `inspecoes.Add(quadro01);`, ponham `torno01.RegistrarDesgaste(90);`. O que muda na linha do TORNO-01? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Apaguem a linha.
7. **Pessoa 2** grava e envia, com a mensagem `A inspeção confere duas medidas`.

<div style="break-before: page"></div>

#### Parte D — O diagrama, versão 4 (14 min · digita a Pessoa 1)

1. **Pessoa 1**, no seu computador: `git pull`. Abram `AT05_Oficina_v4.drawio` no draw.io. A `Prensa` e a `Torno` já estão com as medidas novas.

<img src="img/at05_inicio.png" alt="O arquivo de início da oficina, versão 4: as classes da versão 3, uma caixa verde NomeDaInterface, uma caixa azul NomeDaClasse e duas linhas tracejadas soltas" width="640">

2. Na `Equipamento`, falta o método novo. Cliquem **uma vez** em `+ DescreverStatus(): string` e teclem **Ctrl + D**: a cópia entra embaixo. Teclem **Ctrl + I**, porque o método é abstrato. Depois, corrijam o texto da cópia. Duplicou a caixa inteira? **Ctrl + Z**, cliquem fora e tentem com um clique só.
3. Preencham a caixa verde e a caixa azul vazia, iguais ao código de vocês.
4. Prendam as duas linhas tracejadas: primeiro o triângulo, na \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_; depois a outra ponta. Quem assinou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. Salvem em `Diagramas`, no projeto, com o nome `Diagrama_de_Classes.drawio`, por cima do antigo. Exportem o PNG com o mesmo nome.
6. **Pessoa 1** grava e envia, com a mensagem `Diagrama de classes, versão 4`. **Pessoa 2**: `git pull`.

> Não deu tempo de terminar o diagrama? Combinem quem termina e tragam pronto na Aula 10.

#### Confiram antes de chamar o docente

| | A gente conferiu | Sim |
|---|---|---|
| V1 | `Equipamento` promete `Inspecionar` com `abstract`, e `Prensa` e `Torno` respondem com `override` | |
| V2 | A inspeção tem **um** `foreach` só. Não há `if` que pergunte o tipo, nem tabelas separadas de prensas e de tornos | |
| V3 | `Equipamento` e `QuadroDeFerramentas` assinam `IInspecionavel` | |
| V4 | A inspeção mostra oito linhas: cinco prensas, dois tornos e o quadro | |
| V5 | T1: a contagem 30 é recusada. T2 e T3 não compilam | |
| V6 | A PRENSA-11 aparece acima do limite, por causa da vibração, e o `foreach` não mudou | |
| V7 | No diagrama, os dois triângulos das linhas tracejadas encostam na `IInspecionavel` | |
| V8 | O `git log --oneline` mostra os quatro commits de hoje, e as **duas** pessoas digitaram | |

**Terminou?** Saiam da conta do GitHub (Guia do Git, seção 27). Depois, a AT06.

<div style="break-before: page"></div>

## AT06 — Complementar: a playlist misturada

- **Contextualização:** a sua playlist tem música, podcast e áudio de amiga. O programa funciona, mas a classe `Faixa` tem uma fila de `if`.
- **Objetivo:** trocar a fila por classes que respondem do seu jeito, sem mudar o que aparece na tela.
- **Tempo estimado:** 15 min.
- **Recursos:** o projeto `AT06_PlaylistMisturada`; Material Teórico, seções 3 a 7 e 15.
- **Conhecimentos envolvidos:** 4.6 Polimorfismo (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Utilizar técnicas de código limpo (clean code) (PC p. 48).
- **Requisitos:** AT05.
- **Entregáveis:** o projeto com quatro classes e a mesma tela.
- **Critérios de avaliação:** formativa, sem nota. A tela não muda, e não sobra `if` que pergunte o tipo.
- **Evidências esperadas:** a tela do programa e a classe base.

1. Abra o projeto e execute. Guarde a tela: ela não pode mudar.

```text
Chuva no telhado: toca do começo ao fim
Histórias do vestiário: continua de onde parou
Recado da Nina: toca acelerado
```

2. Quantas classes vão nascer? \_\_\_\_\_\_\_\_\_\_ O que cada uma responde? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Troque a fila. O dado `Tipo` ainda é necessário? \_\_\_\_\_\_\_\_\_\_
4. No programa, só mudam as linhas do `new`. O `foreach` fica como está. Execute.
5. **Quer mais um?** Toda faixa pode ser baixada, menos o áudio. Escreva `Baixar()` na base com uma **resposta padrão**, `baixada`, e só o áudio responde `não dá para baixar`. Que palavra vai na base? \_\_\_\_\_\_\_\_\_\_\_\_
6. **E mais um?** Crie o tipo `Audiolivro`. O que ele responde, você decide.

<div style="break-before: page"></div>

## AT07 — Apoio: roteiro da AT05 com o código para completar

- **Contextualização:** se a dupla travou na AT05, siga este roteiro com o docente. As telas são as da AT05.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 76 min, no lugar do enunciado da AT05. A preparação, as tabelas, as telas e a lista de conferência são as mesmas.
- **Recursos:** a AT05, para as tabelas e as telas; as suas AT03 e AT04, abertas ao lado.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (V1 a V8).
- **Evidências esperadas:** as mesmas da AT05.

#### Passo 1 — A promessa (Parte A, itens 1 e 2)

Renomeiem `CalcularSituacao` para `Inspecionar` na `Prensa` e na `Torno`. No fim da classe `Equipamento`:

```csharp
public ____________ string Inspecionar();
```

Na `Prensa` e na `Torno`, falta uma palavra: `public ____________ string Inspecionar()`.

#### Passo 2 — O relatório (Parte A, item 3)

```csharp
Console.WriteLine();
Console.WriteLine("INSPEÇÃO DO DIA");

foreach (____________ equipamento in ____________)
{
    Console.WriteLine($"{equipamento.Nome,-12}{equipamento.____________()}");
}
```

#### Passo 3 — A medida do torno (Parte A, item 4)

```csharp
public override string Inspecionar()
{
    string medida = $"{____________} rpm (até {____________})";

    if (UltimaRotacao > LimiteDeRotacao)
    {
        return $"ACIMA DO LIMITE: {medida}";
    }
    else
    {
        return $"Dentro do limite: {____________}";
    }
}
```

Apaguem as duas tabelas antigas. Deixem uma lista só (Parte A, itens 5 e 6). Gravem e enviem.

#### Passo 4 — O contrato (Parte B, itens 3 e 4)

```csharp
public ____________ IInspecionavel
{
    string ____________ { get; }
    ____________ Inspecionar();
}
```

Na classe `Equipamento`, com `using SA1_CadastroDaOficina.Inspecoes;` no alto do arquivo:

```csharp
public abstract class Equipamento : ____________
```

#### Passo 5 — O quadro (Parte B, item 5)

```csharp
public class QuadroDeFerramentas : ____________
{
    public string Nome { get; private set; }
    public int Ganchos { get; private set; }
    public int Penduradas { get; private set; }

    public QuadroDeFerramentas(string nome, int ganchos)
    {
        if (ganchos < ________)
        {
            throw new ArgumentException($"Quadro inválido, {nome}: {ganchos} ganchos. Use 1 ou mais.");
        }

        Nome = nome;
        Ganchos = ____________;
    }

    public void RegistrarContagem(int penduradas)
    {
        if (penduradas < 0 || penduradas > ____________)
        {
            throw new ArgumentException($"Contagem inválida no {Nome}: {penduradas} ferramentas. Use de 0 a {Ganchos}.");
        }

        Penduradas = penduradas;
    }

    public string Inspecionar()
    {
        if (Penduradas < ____________)
        {
            return $"INCOMPLETO: {Penduradas} de {Ganchos} ferramentas";
        }
        else
        {
            return $"Completo: {Penduradas} de {Ganchos} ferramentas";
        }
    }
}
```

<div style="break-before: page"></div>

#### Passo 6 — A lista do contrato (Parte B, itens 6 a 8)

```csharp
QuadroDeFerramentas quadro01 = new QuadroDeFerramentas("QUADRO-01", ________);
quadro01.RegistrarContagem(________);

List<____________> inspecoes = new List<____________>();

foreach (Equipamento equipamento in equipamentos)
{
    inspecoes.Add(____________);
}

inspecoes.Add(____________);
```

No `foreach` da tabela: `foreach (IInspecionavel item in ____________)`. Façam os testes, gravem e enviem.

#### Passo 7 — A segunda medida (Parte C)

Colem os três blocos. No `Inspecionar` da `Prensa`, mudam duas linhas:

```csharp
string medida = $"{UltimaLeitura} °C (até {LimiteDeTemperatura}), {____________} mm/s (até {LimiteDeVibracao})";

if (UltimaLeitura > LimiteDeTemperatura || UltimaVibracao > ____________)
```

Na `Torno`:

```csharp
string medida = $"{UltimaRotacao} rpm (até {LimiteDeRotacao}), ferramenta {____________}% gasta (até {DesgasteMaximo})";

if (UltimaRotacao > LimiteDeRotacao || Desgaste > ____________)
```

#### Passo 8 — O diagrama (Parte D)

| Caixa | Dados | Métodos |
|---|---|---|
| `IInspecionavel` | `Nome` | `____________` |
| `QuadroDeFerramentas` | `Nome`, `____________` e `Penduradas` | o construtor, com dois valores, `____________` e `Inspecionar` |
| `Equipamento` | os que já estão | os que já estão, mais `____________`, em itálico |

<div style="break-before: page"></div>

## Fechamento — O semáforo da aula e da dupla

Nome: ______________________________    Trabalhei com: ______________________________

**Individual.** Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei fazer cada tipo responder do seu jeito, com `abstract` na base e `override` na derivada. | | | |
| 2. Sei decidir com as frases "é um" e "sabe" entre classe base e interface. | | | |
| 3. Sei escrever uma interface e fazer uma classe cumprir o contrato. | | | |

Agora, a dupla. São as mesmas frases das últimas aulas. Marque **sempre**, **às vezes** ou **ainda não**:

| Frase | Sempre | Às vezes | Ainda não |
|---|---|---|---|
| 4. Digitei a minha parte e expliquei o que fazia. | | | |
| 5. Li e perguntei enquanto a outra pessoa digitava, sem tomar o teclado. | | | |
| 6. Quando a gente discordou, os dois falaram antes de decidir. | | | |

- Uma coisa que a outra pessoa fez hoje e que ajudou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

- Na próxima aula, eu vou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
