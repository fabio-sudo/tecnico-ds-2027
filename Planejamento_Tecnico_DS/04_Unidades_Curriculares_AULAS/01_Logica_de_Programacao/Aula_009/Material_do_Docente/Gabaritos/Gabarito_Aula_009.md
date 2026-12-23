# Gabarito — Aula 9 (LOG-A009) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 22/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_a009.py testar`).
>
> - Foram testados 29 programas (exemplos, pontos de partida, rodadas do jogo, soluções e versões com erro). 27 compilaram com 0 erros; 2 não compilam de propósito (seção 8).
> - Os programas que nunca param foram executados por alguns segundos e encerrados pelo teste.
> - **O código do commit (por exemplo, `4a7f7ac`) é diferente em cada computador.**
>
> Soluções prontas: pasta `Codigo` (projetos C#) e pasta `drawio` (fluxogramas, com as imagens em `img`).

---

## 1. AT01 — A senha da fase

**Parte A — a tabela** (digitados 1234, 2072 e 2027):

| Pergunta: `senha` é diferente de 2027? | `senha` na hora da pergunta | Sim ou Não? | O que o programa faz |
|---|---|---|---|
| 1ª | 0 | **Sim** | Lê 1234 |
| 2ª | 1234 | **Sim** | Lê 2072 |
| 3ª | 2072 | **Sim** | Lê 2027 |
| 4ª | 2027 | **Não** | Sai do laço e mostra `Fase liberada!` |

1. O programa leu a senha **3** vezes.
2. Ele fez a pergunta **4** vezes.
3. `Fase liberada!` apareceu **1** vez.

A pergunta 2 é a que mais confunde: muitos respondem 3 e esquecem a pergunta que dá Não. É ela que faz o laço parar.

**Parte B — o fluxograma** (`drawio/AT01_SenhaDaFase_solucao.drawio`):

![Fluxograma da senha da fase, com a seta que volta](img/at01_fluxograma.png)

Aceite a seta que volta **reta**, por cima das caixas, ou desenhada por outro lado, desde que saia de "Ler a senha" e chegue na pergunta. **Não aceite** a seta que volta para `senha = 0` ou para o Início: o programa voltaria a guardar 0. Também não aceite as saídas do losango sem rótulo.

**Parte C — saída real:**

```text
Digite a senha da fase: 1234
Digite a senha da fase: 2072
Digite a senha da fase: 2027
Fase liberada!
```

---

## 2. AT02 — Jogo: quantas vezes?

As rodadas estão nos slides 19 a 25, uma por slide; a pergunta bônus está no slide 26. **A resposta não está no slide**: ela fica nas anotações, porque o PDF da apresentação vai para os alunos. Todas as respostas foram conferidas executando os programas.

| Rodada | O que muda | Valores digitados | Resposta | Explicação, volta por volta |
|---|---|---|---|---|
| 1 | Programa A | 3, 1, 0 | **3** | 3 > 0 Sim; 3 > 0 Sim (o jogador passou a fase sem perder vida); 1 > 0 Sim; 0 > 0 Não |
| 2 | Programa A | 0 | **1** | 3 > 0 Sim: mostra uma vez e lê 0; 0 > 0 Não |
| 3 | `int vidas = 0;` | nada | **0** (punho fechado) | A primeira pergunta já dá Não: o laço não começa. A tela mostra só `FIM DE JOGO` |
| 4 | `while (vidas >= 0)` | 0, -1 | **2** | 3 ≥ 0 Sim; 0 ≥ 0 **Sim**; -1 ≥ 0 Não |
| 5 | Programa B | 1, 1, 1, 0 | **4** | `resposta` começa com 1: a primeira volta acontece antes de digitar qualquer coisa |
| 6 | Sem a pergunta e a leitura | nada | **nunca para** | `vidas` vale sempre 3: a resposta é sempre Sim |
| 7 | FIM DE JOGO dentro das chaves | 1, 0 | **2** | O que está dentro acontece em toda volta: duas voltas, dois FIM DE JOGO |

**Pergunta bônus** (2 pontos): cinco valores em que os **quatro primeiros são maiores que 0** e o **último é 0 ou menor**. Exemplo testado: 3, 2, 2, 1, 0. Aceite qualquer resposta com essa forma, como 1, 1, 1, 1, 0.

**Pergunta de desempate:** no Programa A, qual é o **menor** número de valores que o jogador precisa digitar para o programa terminar? Resposta: **1** (o 0, como na rodada 2).

**Erros mais prováveis:**

- rodada 1: responder 2 ou 4, contando os valores ou as perguntas de outro jeito;
- rodada 4: responder 1, porque "com 0 acabou". O `>=` inclui o 0;
- rodada 5: responder 3, contando só os números 1 digitados;
- rodada 7: responder 1, porque FIM DE JOGO "é só no fim".

---

## 3. AT03 — O narrador da partida

**Passo 1.** Saída real do ponto de partida, com 1:

```text
Lance (1 = nosso gol, 2 = gol deles, 0 = fim): 1
GOOOL do nosso time!
Fim da partida.
```

Resposta: falta repetir. O programa narra um lance só e termina.

**Passo 2 — solução** (`Codigo/AT03_NarradorDaPartida_solucao`):

```csharp
int lance = -1;   // ainda não houve nenhum lance

while (lance != 0)
{
    Console.Write("Lance (1 = nosso gol, 2 = gol deles, 0 = fim): ");
    lance = Convert.ToInt32(Console.ReadLine());

    if (lance == 1)
    {
        Console.WriteLine("GOOOL do nosso time!");
    }
    else if (lance == 2)
    {
        Console.WriteLine("Gol do adversário.");
    }
}

Console.WriteLine("Fim da partida.");
```

| Teste | Digite, em ordem | Gols narrados | "Fim da partida." |
|---|---|---|---|
| 1 | 1, 2, 1, 0 | **3** (dois nossos e um deles) | 1 vez |
| 2 | 0 | **0** | 1 vez |
| 3 | 7, 1, 0 | **1** | 1 vez |

No teste 3, depois do 7 o programa **só pergunta de novo**: 7 não é 1 nem 2, e não há `else`. Como 7 é diferente de 0, o laço continua. No Monitor de Turno, o `else` vai avisar que a opção é inválida.

![Fluxograma do narrador da partida](img/at03_fluxograma.png)

**Passo 3 — o programa que nunca para.** A tela enche de `Lance (1 = nosso gol, 2 = gol deles, 0 = fim):` sem parar e sem esperar a digitação (tela real no Guia do Visual Studio, seção 15). Resposta do item 4: a variável **lance** nunca muda; ela vale sempre **-1**; então a pergunta dá sempre **Sim**.

**Passo 4 — as três peças:**

| Peça | Linha |
|---|---|
| O valor de antes | `int lance = -1;` |
| A pergunta | `while (lance != 0)` |
| A mudança, dentro do laço | `lance = Convert.ToInt32(Console.ReadLine());` |

---

## 4. AT04 — O quadro do Monitor de Turno

**1. O que foi pedido.** Verbos: abrir, escolher, registrar, ver (o resumo), sair, ver (as médias), ler, gerar. Na Etapa 1 cabem: **escolher num menu**, **sair** e o começo do **registrar** (a entrada validada, na Aula 10).

**2. As quatro etapas** (um exemplo; aceite outras palavras que se possam testar):

| Etapa | Aula | Pronto quando... |
|---|---|---|
| 1. Menu e entrada validada | 10 | o menu volta até Sair e o programa recusa um valor impossível |
| 2. Estatísticas | 12 | o programa mostra a tabela máquina × hora com as contas certas |
| 3. Arquivo e relatório | 14 | o programa lê o arquivo do coletor e cria o relatório |
| 4. Código limpo, README, GitHub e apresentação | 16 | outra pessoa abre o projeto no GitHub e entende o que ele faz |

**3. As tarefas de hoje** (um exemplo):

| Ordem | Tarefa | Pronto quando... |
|---|---|---|
| 1 | Criar o projeto no Visual Studio | ele abre e executa |
| 2 | Mostrar o cabeçalho e as opções | a tela mostra o cabeçalho e as três opções |
| 3 | Ler a opção e responder | 1, 2, 0 e 7 dão a resposta certa |
| 4 | Repetir o menu até Sair | o menu volta depois do 1, do 2 e do 7, e para no 0 |
| 5 | Gravar o primeiro commit | o `git status` mostra `working tree clean` |

**Cartões para devolver com pergunta:** "Menu" (falta o verbo: fazer o quê?); "Fazer o programa" (grande demais: qual é a primeira parte?); "Pronto quando estiver bom" (como vocês testam isso?).

---

## 5. AT05 — O menu que volta até Sair

**Partes A e B — o menu uma vez.** Antes do `while`, com o valor 2, o programa mostra o cabeçalho, o menu e `Resumo do turno: em construção.`, e termina. É o mesmo código da solução, sem o `while` e as chaves dele.

**Parte C — o que se repete:**

| Linhas do programa | Uma vez, antes do laço | Em toda volta, dentro do laço |
|---|---|---|
| O cabeçalho | **X** | |
| `int opcao = -1;` | **X** | |
| Mostrar as opções do menu | | **X** |
| Ler a opção | | **X** |
| O `if / else if / else` | | **X** |

**Solução** (`Codigo/SA3_MonitorDeTurno_aula9`):

```csharp
Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA HORIZONTE");
Console.WriteLine("  Monitor de Turno - Linha de prensas");
Console.WriteLine("==============================================");

int opcao = -1;   // ainda não escolheu nenhuma opção

while (opcao != 0)
{
    Console.WriteLine();
    Console.WriteLine("1 - Registrar leitura");
    Console.WriteLine("2 - Ver resumo do turno");
    Console.WriteLine("0 - Sair");
    Console.Write("Opção: ");
    opcao = Convert.ToInt32(Console.ReadLine());

    if (opcao == 1)
    {
        Console.WriteLine("Registrar leitura: em construção.");
    }
    else if (opcao == 2)
    {
        Console.WriteLine("Resumo do turno: em construção.");
    }
    else if (opcao == 0)
    {
        Console.WriteLine("Turno encerrado. Até logo!");
    }
    else
    {
        Console.WriteLine("Opção inválida. Escolha 1, 2 ou 0.");
    }
}
```

![O menu do Monitor de Turno no editor do Visual Studio](img/vs_menu_codigo.png)

Fluxograma, para mostrar no projetor se for útil (o aluno não precisa entregar):

![Fluxograma do menu do Monitor de Turno](img/at05_fluxograma.png)

| Teste | Digite, em ordem | Resultado real |
|---|---|---|
| 1 | 0 | O menu uma vez e a despedida |
| 2 | 1, 0 | "Registrar leitura: em construção.", o menu de novo e a despedida |
| 3 | 1, 2, 0 | As duas respostas, o menu três vezes e a despedida |
| 4 | 7, 0 | O aviso de opção inválida, o menu de novo e a despedida |
| 5 | -1, 0 | O aviso de opção inválida, o menu de novo e a despedida |

O teste 5 é uma boa conversa: -1 é o valor de antes, mas, digitado, é uma opção inválida como outra qualquer.

**Parte D — o repositório.** Roteiro executado de verdade; as telas estão no Guia do Git, seção 19:

- o `git status` depois do `git add .` mostra 4 arquivos: `.gitignore`, `SA3_MonitorDeTurno.slnx`, `Program.cs` e `SA3_MonitorDeTurno.csproj`;
- o commit responde `4 files changed`. O número de linhas muda com o código do aluno;
- o `git log --oneline` mostra 1 commit, e o `git status`, `working tree clean`.

---

## 6. AT06 — Adivinhe a camisa do craque

Solução em `Codigo/AT06_CamisaDoCraque_solucao`. A parte principal:

```csharp
while (palpite != camisa)
{
    Console.Write("Seu palpite: ");
    palpite = Convert.ToInt32(Console.ReadLine());

    if (palpite < camisa)
    {
        Console.WriteLine("É um número maior.");
    }
    else if (palpite > camisa)
    {
        Console.WriteLine("É um número menor.");
    }
}

Console.WriteLine($"Acertou! É a camisa {camisa}.");
```

Saída real, com 50, 5, 12 e 10:

```text
Adivinhe a camisa do craque (de 1 a 99).
Seu palpite: 50
É um número menor.
Seu palpite: 5
É um número maior.
Seu palpite: 12
É um número menor.
Seu palpite: 10
Acertou! É a camisa 10.
```

**Perguntas:**

- Quando acerta, o palpite não é menor nem maior que a camisa: as duas perguntas dão Não, e nenhuma dica aparece.
- Se `palpite` começasse com 10, a pergunta do `while` já daria Não: o programa mostraria `Acertou! É a camisa 10.` sem ninguém jogar (teste real).

---

## 7. Verificação do Material Teórico (seção 14)

1. A pergunta é feita **3** vezes (com 3, com 1 e com 0); acontecem **2** voltas.
2. Só `FIM DE JOGO`: a primeira pergunta já dá Não.
3. Pela seta que sai do último passo do Sim: no `if`, ela segue para o fim; na repetição, volta para a pergunta.
4. Valor de antes: `int resposta = 1;`. Pergunta: `while (resposta == 1)`. Mudança: `resposta = Convert.ToInt32(Console.ReadLine());`.
5. A linha que muda a variável da pergunta: ela existe? Está dentro das chaves?
6. "Enquanto a opção for diferente de zero."
7. Porque 0 é Sair: a primeira pergunta daria Não, e o menu nunca apareceria (teste real).
8. O cabeçalho fica antes do `while`; o menu, dentro das chaves.
9. Por exemplo: "Gravar o primeiro commit. Pronto quando o `git status` mostra `working tree clean`."
10. Porque pronto quer dizer que funciona, e só o teste mostra isso.

---

## 8. Versões com erro testadas (para reconhecer o sintoma)

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| Leitura da opção fora do laço, antes ou depois das chaves | O menu e "Opção inválida. Escolha 1, 2 ou 0." sem parar | "Qual linha muda a `opcao`? Onde ela está?" |
| `int opcao = Convert...` de novo dentro do laço | Não compila: `CS0136: Um local ou um parâmetro denominado "opcao" não pode ser declarado neste escopo...` | "Quantas vezes a variável precisa nascer?" |
| `while (opcao = 0)` | Não compila: `CS0029: Não é possível converter implicitamente tipo "int" em "bool"` | "Isto pergunta ou guarda?" |
| `while (vidas > 0);` com ponto e vírgula | Nada aparece e o programa não termina. Aviso `CS0642: Instrução empty possivelmente incorreta` | "Onde termina a linha do `while`?" |
| `while (opcao == 0)` | Só o cabeçalho; o menu não aparece | "Com -1, a resposta desta pergunta é Sim ou Não?" |
| `int opcao = 0;` | Só o cabeçalho; o menu não aparece | A mesma pergunta, com 0 |
| Sem o `else if (opcao == 0)` | O 0 mostra "Opção inválida. Escolha 1, 2 ou 0." e termina | "O 0 é uma opção inválida?" |
| Sem as chaves do `while` | Só a primeira linha se repete, sem parar | "O que está dentro do laço?" |
| As opções do menu antes do `while` | O menu aparece uma vez; depois, só `Opção:` | "O usuário vê o menu na segunda volta?" |
| Digitou uma letra | O programa para: `FormatException: The input string 'a' was not in a correct format.` | Nenhuma: é o esperado hoje |

Sobre o primeiro caso: com a leitura **apagada** ou **depois** das chaves, aparece "Opção inválida" sem parar. Com a leitura **antes** do laço, o 0 termina o programa sem mostrar o menu, e o 1 repete "Registrar leitura: em construção." sem parar (testes reais).
