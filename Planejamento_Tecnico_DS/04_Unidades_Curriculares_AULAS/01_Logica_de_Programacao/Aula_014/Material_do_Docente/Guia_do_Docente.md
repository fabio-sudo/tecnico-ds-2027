# Guia do docente — tutorial para aplicar a Aula 14 (LOG-A014) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_014.md`;
> - lista V1 a V6, portfólio e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_014.md`;
> - guias das ferramentas: Visual Studio, seções 10, 18, 20 e 21; Git, seção 20;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (54 slides).
>
> **Sobre as telas.** A tela da exceção da AT04 é uma captura real de 24/12/2026. As saídas do console e do Git aparecem como **texto**, copiado das execuções reais. As janelas do Visual Studio das seções 20 e 21 do Guia não têm captura: confira no laboratório (PEN-05).

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-7 | E se a supervisão quiser guardar?; o quadro | A tela some; o arquivo fica | Quadro do grupo | Ter o Monitor da Aula 13 lendo o arquivo |
| E2 | 25 | 8-16 | **Atividade 1** — A súmula do jogo; demonstração | Gravar um vetor; o texto que cresce | Papel; **Visual Studio** | "Na tela, nada aparece" |
| E3 | 25 | 17-23 | **Atividade 2** — A caixa misteriosa | O método: entra, faz, sai; o bom nome | **Cartas** | Um nome com verbo para cada caixa |
| E4 | 40 | 24-32 | **Atividade 3** — O placar sujo fica limpo | Três regras do código limpo; escrever e chamar um método | **Visual Studio** | A mesma tela, com uma conta só |
| — | 15 | 33 | Intervalo | — | — | — |
| E5 | 30 | 34-40 | **Atividade 4** — A largada queimada | Perguntar antes de converter; a média que mente | **Visual Studio** | 13,6 s, com a linha 3 avisada |
| E6 | 75 | 41-50 | **Atividade 5** — O relatório do turno | Juntar tudo no Monitor; revisar o código de um colega | **Visual Studio**; **Terminal** | A Etapa 3 entregue, com o 6º commit |
| E7 | 15 | 51-54 | Fechamento | Dizer a verdade no relatório | Quadro; semáforo | Explicar por que a última linha fica |

Soma: 15 + 25 + 25 + 40 + 30 + 75 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Uma frase para repetir o dia todo:** "monte no vetor; depois mostre e grave".

**O caminho da aula.** Cada etapa acrescenta **uma** coisa, e o desafio só junta:

| Etapa | O que entra de novo | Onde volta no desafio |
|---|---|---|
| AT01 e demonstração | O vetor vira arquivo; o texto que cresce | Parte D |
| AT02 | O método, sem código | Parte C |
| AT03 | Escrever o método; a constante; renomear | Partes C e D |
| AT04 | `TryParse`; a média certa; a letra no menu | Partes B e C |

---

## 2. Antes da aula

### Uma semana antes

- [ ] Contar o semáforo da Aula 13 e separar a frase com mais vermelhos.
- [ ] Ver no registro da Aula 13 quem não terminou a Parte D (o arquivo que falta). Esses alunos terminam na E1 ou usam o `PontoDePartida_Aula13`.
- [ ] Combinar com cada aluno que precisa de adequação o que vai ser usado (Plano de Aula, seção B, "Adequações").
- [ ] Pensar nas duplas da revisão em pares: junte alunos em pontos parecidos do projeto.

### Um dia antes

- [ ] Fazer a AT03, a AT04 e a AT05 num computador do laboratório, do começo ao fim (PEN-05).
- [ ] **Conferir as janelas que não foram fotografadas para este material:** o botão **Mostrar Todos os Arquivos**, no Gerenciador de Soluções, e o **Renomear**, com **Ctrl + R** duas vezes.
- [ ] Imprimir as cartas da AT02: `../Atividades/Cartas_Caixa_Misteriosa_AT02.pdf`, 2 páginas A4. Um jogo para cada **quatro** alunos. **Página 1: Dupla 1** (cartas A, C, E e G). **Página 2: Dupla 2** (B, D, F e H). Não misture as páginas.
- [ ] Imprimir, por aluno: a AT01, a AT03, a AT04, a AT05 e o semáforo do caderno. Por dupla: a AT02.
- [ ] Compactar `Codigo_Fonte` e `Atividades/drawio` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`. **Não** mande as cartas no `.zip`.
- [ ] Conferir as anotações dos slides: as **respostas das atividades** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`.

<img src="../Atividades/img/cartas_caixa.png" alt="As cartas da caixa misteriosa: cada uma tem um método com nome Caixa e o que responder" width="320">

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: copiar `Demonstracao_Sumula` e `Demonstracao_LetraNoMenu` para `LOG\Demonstracao`, abrir o primeiro no Visual Studio e aumentar a fonte (**Ctrl** e a roda do mouse).
- [ ] Deixar o `Exemplo_RelatorioDePassos` e o `AT03_PlacarDaFinal` copiados para a mesma pasta.
- [ ] Deixar o Monitor da Aula 13 aberto e já executado, com a tabela na tela, para o começo da aula.
- [ ] Deixar `Gabaritos/Codigo/SA3_MonitorDeTurno_aula14` e `PontoDePartida_Aula13` numa pasta sua, **fechados**.
- [ ] Prender os quadros dos grupos na parede ou deixar nas mesas. Separar as folhas `Portfolio_SA3`.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT03, a AT04 e a AT05 | 2h | 40 min |
| Imprimir e cortar as cartas; imprimir o caderno | 20 min | 5 min |
| Depois da aula: devolutiva da Etapa 3, semáforo e registro | cerca de 4 min por aluno | o mesmo |

---

## 3. Passo a passo da aula

### E1 — E se a supervisão quiser guardar? (15 min · slides 1 a 7)

1. **O semáforo (5 min · slides 1 a 4).** Retome a frase com mais vermelhos da Aula 13. Se for a do ponto, escreva `"61.0"` no quadro e pergunte: "o que o Windows em português faz com isso?". Se for a do `File.Exists`, desenhe a porta fechada: primeiro se pergunta, depois se abre.
2. **A tabela que some (3 min · slide 5).** A tabela da Aula 13 está no projetor. **Feche o programa.** "Onde está a tabela agora?" Sumiu. "E amanhã, como a supervisão mostra o que aconteceu hoje?" Deixe surgir: foto da tela, copiar à mão, gravar num arquivo.
3. **O quadro (4 min · slide 6).** Hoje a Etapa 3 é entregue. Cada grupo confere o que falta. Exemplos, se o grupo travar:

    | Tarefa | Pronto quando... |
    |---|---|
    | Avisar quando o arquivo falta | o programa mostra o aviso e volta ao menu (Aula 13) |
    | Avisar a linha com defeito | o programa chega ao fim com o arquivo com defeito |
    | Organizar as contas em métodos | um colega entende a opção 4 sozinho |
    | Gravar o relatório | o arquivo tem as mesmas linhas da tela |

4. **A pasta (3 min · slide 7).** `LOG\Aula14`, com os arquivos do `.zip`. Todos abrem o próprio Monitor e digitam 4: precisa aparecer o total 5. Quem não chegou lá copia o `Program.cs` e o `leituras_turno.csv` do `PontoDePartida_Aula13`, confere o **Copiar sempre** e grava um commit.

### E2 — Do vetor para o arquivo (25 min · slides 8 a 16)

#### Gravar e fazer crescer (5 min · slides 8 a 10)

1. **Cada lugar vira uma linha (3 min · slides 8 e 9).** `File.WriteAllLines("sumula.txt", sumula);`. São dois valores: o nome do arquivo e o vetor. É o contrário do `ReadAllLines` da Aula 13. Diga já: "se o arquivo existe, ele grava **por cima**".

<img src="../img/vetor_vira_arquivo.png" alt="Cada lugar do vetor vira uma linha do arquivo" width="430">

2. **O texto que cresce (2 min · slide 10).** A turma já conhece `soma = soma + ...`. Agora é `linha = linha + ...`. A diferença: o de número começa em 0; o de texto começa com o começo da linha.

#### Atividade 1 — A súmula do jogo (AT01 · 10 min · slides 11 a 13)

| | |
|---|---|
| **O que vai ser ensinado** | O que fica gravado, linha por linha, e o que acontece ao gravar duas vezes |
| **Ferramenta** | Papel |
| **O que esperar do aluno** | O arquivo escrito, e a resposta "na tela, nada" |

1. **Parte A (4 min · slide 12).** Individual. A segunda pergunta é a mais importante: **não aparece nada na tela**. O programa não tem nenhum `Console.WriteLine`. Muita gente vai escrever a súmula de novo.
2. **Parte B (3 min · slide 13).** `Azul: 1`, depois `Azul: 1 0`, depois `Azul: 1 0 2`. A pergunta que ajuda: "o que já estava na linha?".
3. **Parte C (3 min · slide 13).** Duas linhas: `Azul 2` e `Verde 0`. O `Azul 1` **sumiu**. Pergunte: "isso é bom ou ruim para o relatório?". As duas coisas: sempre há o mais recente, e o anterior se perde.

#### Demonstração — Da tela para o arquivo (10 min · slides 14 a 16)

O projeto `Demonstracao_Sumula` mostra a súmula na tela, com `Write` e `WriteLine`.

1. **Antes (1 min · slide 14).** Execute. São três linhas. "O que precisa mudar para isto ir para um arquivo?"
2. **O vetor (2 min).** Conte as linhas com a turma: três. Escreva `string[] sumula = new string[3];` e troque o título por `sumula[0] = "SÚMULA DO JOGO";`.
3. **A linha que cresce (3 min · slide 15).** Troque o `Console.Write` do nome por `string linha = ...`. O `Console.Write` de dentro vira `linha = linha + ...`. O `Console.WriteLine()` do fim vira `sumula[time + 1] = linha;`. Pergunte: "por que `+ 1`?". O lugar 0 é o título.
4. **Mostrar e gravar (2 min).** Um `for` que mostra o vetor, o `File.WriteAllLines` e a mensagem. Execute: a mesma tela, com uma linha a mais.
5. **Achar o arquivo (2 min · slide 16).** **Mostrar Todos os Arquivos** → `bin` → `Debug` → `net10.0`. Abra. Está igual à tela.

<img src="../img/onde_fica_o_relatorio.png" alt="O arquivo gravado fica em bin, Debug, net10.0" width="400">

> **A troca é sempre a mesma.** O que ia para a tela vai para o vetor. Escreva as três trocas no quadro e deixe lá: elas voltam na Parte D do desafio.

### E3 — O método e a caixa misteriosa (25 min · slides 17 a 23)

#### Uma tarefa com nome (7 min · slides 17 a 19)

1. **A mesma conta três vezes (2 min · slide 17).** Vitória vale 3, empate vale 1. "E se o regulamento mudar e a vitória valer 2?" Três lugares para trocar. "E com 20 times?"
2. **A máquina (3 min · slide 18).** Entram 5 vitórias e 2 empates; sai 17. "Quem usa a máquina de suco precisa abrir a máquina?" A turma já usa métodos desde a Aula 3: `Console.WriteLine` é um.
3. **Por dentro (2 min · slide 19).** Nome, parênteses, `return`. Fale em português: "calcule os pontos, com 5 vitórias e 2 empates, e me devolva o total". Não aprofunde. O código vem na AT03.

#### Atividade 2 — A caixa misteriosa (AT02 · 18 min · slides 20 a 23)

| | |
|---|---|
| **O que vai ser ensinado** | O método recebe valores e devolve uma resposta; quem usa só vê o nome |
| **Ferramenta** | As cartas, uma página por dupla. Sem computador |
| **O que esperar do aluno** | Testar valores diferentes e propor um nome com verbo |

1. **Regras e treino (3 min · slides 20 a 22).** Grupos de quatro, dupla contra dupla. Faça o treino do slide 22 com a sala: 4 vira 14, 0 vira 10, 50 vira 60. "O que a caixa faz?" Soma 10. "Que nome ela merece?" `SomarDez`. "E o `x`, que nome você daria?" `numero`.
2. **O jogo (12 min).** Seis rodadas de 2 minutos. Marque o tempo em voz alta e mande trocar de lado. A dupla dona calcula **no papel**, seguindo o código da carta: é assim que ela aprende a ler um método.
3. **Passe pelas mesas.** Olhe duas coisas: os valores testados (o 0 entrou?) e o nome (tem verbo?).

| Caixa | O que faz | Um bom nome | O valor que entrega |
|---|---|---|---|
| A | Dobra o número | `CalcularDobro` | 0 dá 0; 25 dá 50 |
| B | Devolve o maior dos dois | `EscolherMaior` | Dois iguais: 5 e 5 dá 5 |
| C | Vitória vale 3, empate vale 1 | `CalcularPontos` | 0 e 1 dá 1 |
| D | Conta quantas leituras chegaram a 70 | `ContarAlertas` | 70, 69 e 71 dá 2: o 70 conta |
| E | O contorno da quadra | `CalcularPerimetro` | 1 e 1 dá 4 |
| F | Gols feitos menos gols sofridos | `CalcularSaldo` | 2 e 5 dá −3 |
| G | Um nível a cada 100 pontos. O que sobra não conta | `CalcularNivel` | 99 dá 0; 350 dá 3 |
| H | Monta uma saudação com o nome | `MontarSaudacao` | "Bia" dá "Olá, Bia!" |

4. **Fechamento (3 min · slide 23).** Três perguntas. Não foi preciso saber como a caixa faz a conta. Por isso o nome é tão importante. A palavra que devolve é o `return`.

**Se a turma for de 3 em 3 ou sobrar gente:** um grupo de cinco funciona, com três numa dupla. Quem sobrar sozinho joga com o docente.

**Se a caixa D parecer estranha,** é de propósito: ela volta no Monitor, na Parte C do desafio.

### E4 — O placar sujo fica limpo (40 min · slides 24 a 32)

#### Atividade 3 — O placar sujo fica limpo (AT03 · 40 min)

| | |
|---|---|
| **O que vai ser ensinado** | As três regras do código limpo, uma de cada vez, sem mudar a tela |
| **Ferramenta** | Visual Studio, com o projeto `AT03_PlacarDaFinal` |
| **O que esperar do aluno** | O mesmo placar do começo ao fim: 950, 1150 e 1100 |

**A regra da atividade:** uma mudança, executar, conferir. Repita em voz alta a cada passo.

1. **Ler o código sujo (5 min · slides 24 a 26).** Mostre as três regras (1 min). Execute: Bia, 950, fora; Leo, 1150, passou; Nina, 1100, passou. Agora pergunte o que é `n`, o que é `p` e por que 1000. A turma descobre olhando os valores. "Quem escreveu isto sabia. Quem chega depois precisa adivinhar."
2. **Os nomes (7 min · slide 27).** **Ctrl + R** duas vezes em `n`, digitar `nomes`, **Enter**. Depois, `p` vira `pontos`. Se o atalho não funcionar, botão direito, **Renomear**. Não mexa em `a`, `b` e `c`: eles somem no passo 4.
3. **A constante (5 min · slide 27).** `const int PontosParaPassar = 1000;`. Os alunos já usaram constante na Aula 4. O nome começa com letra maiúscula, como o dos métodos.
4. **O método (13 min · slides 28 e 29).** É o centro da aula. Faça em duas metades:
    - **escrever** (6 min): o método vai no fim do arquivo, depois da última chave. Leia a primeira linha com a turma: "devolve um `int`, chama-se `SomarPontos`, recebe a matriz e o número do jogador". Execute: a tela não muda, porque ninguém chamou o método;
    - **chamar** (7 min): apagar os três blocos e escrever o laço. Pergunte: "se entrar mais um jogador, o que muda no laço?". Nada: ele usa `nomes.Length`.
5. **O arquivo (10 min · slides 30 a 32).** Três trocas, iguais às da demonstração, e o `MostrarLinhas`, que é `void`: só faz, não devolve. Todos acham o `placar.txt`, com **4** linhas. Por fim, a regra nova: 900. **Um** lugar para mudar, e a Bia passa também. Voltem para 1000.

#### Erros que vão aparecer

| O que aparece | Causa | Pergunta |
|---|---|---|
| `CS0103`, no nome do método | Letra diferente: `Somarpontos`. Ou o método ficou dentro do laço | "Compare a chamada com o método, letra por letra." |
| `CS0161` | Falta o `return` | "O método calculou. Ele devolveu?" |
| `CS1503` | `SomarPontos(jogador, pontos)` | "Qual é a ordem dos parênteses?" |
| Os totais dão 0 | Chamou sem guardar: `SomarPontos(pontos, jogador);` | "Onde ficou a resposta?" |
| `CS1513` ou `CS1022` | Falta uma chave (`CS1513`) ou sobrou uma (`CS1022`): é fácil acontecer ao apagar os três blocos | "**Ctrl + K, Ctrl + D**. Qual é o par desta chave?" |
| O arquivo tem só a última linha | A gravação ficou dentro do laço, uma linha por vez | "Quantas vezes o programa grava? E o que cada gravação faz com a anterior?" |

> **Por que o método recebe `pontos`, se ele já enxerga a variável?** É uma boa pergunta, e alguém pode fazer. Com o método no fim do `Program.cs`, o C\# deixa usar as variáveis do programa principal. Mas, recebendo pelos parênteses, o método serve para **qualquer** tabela, e quem lê a chamada sabe do que ele precisa. A regra da aula: **valor fixo fica no começo; dado que muda entra pelos parênteses.**

### Intervalo (15 min · slide 33)

### E5 — A largada queimada (30 min · slides 34 a 40)

#### Atividade 4 — A largada queimada (AT04 · 30 min)

| | |
|---|---|
| **O que vai ser ensinado** | Perguntar se o texto vira número; avisar e seguir; dividir só pelo que chegou |
| **Ferramenta** | Visual Studio, com o projeto `AT04_LargadaQueimada` |
| **O que esperar do aluno** | O programa até o fim, com a linha 3 avisada e a média de 13,6 s |

1. **O programa parou (5 min · slide 35).** Todos abrem o `tempos.csv` e acham a palavra `queimou`, na linha **3**. Executam pelo **botão verde**. A exceção é a `FormatException` da Aula 13. Só a Nina aparece: Iris e Davi correram certo e ficaram sem resultado. Mostre no projetor a janela **Variáveis Locais**: `campos` tem a palavra, e a soma parou em 13,4.

![A exceção no Visual Studio: a mensagem com a palavra queimou, a soma em 13.4 e a linha 11 na pilha de chamadas](Gabaritos/img/vs_queimou.png)

2. **Perguntar antes (9 min · slides 36 e 37).** "Na Aula 13, o que fizemos antes de abrir o arquivo?" Perguntamos se ele existe. Agora, a pergunta é: "este texto vira número?". Leia a linha em português: "**tente** converter `campos[1]`, com a regra do ponto; se der certo, o número fica em `segundos`". Não explique mais que isso do `out`.
3. **A média que mente (8 min · slides 38 e 39).** O programa chegou ao fim. Muita gente vai achar que acabou. A média é **10,2 s**, e o mais rápido fez 13,1. "Dá para a média ser menor que todos?" Somou 3 e dividiu por 4. O contador `validos` cresce dentro do `if`. A média certa é **13,6 s**.
4. **A letra no menu (5 min · slide 40).** Só o docente faz, com o `Demonstracao_LetraNoMenu`:
    - execute e digite `a`: `FormatException`;
    - troque a linha por `int.TryParse(Console.ReadLine(), out opcao);` e digite `a`: aparece **"Até logo!"**, e o programa sai. Deixe a turma explicar: o `TryParse` colocou **0**, e 0 é Sair;
    - coloque o `if` com o `!` e o `opcao = -1;`. Agora aparece "Opção inválida.".
5. **Fechamento (3 min).** Três frases no quadro: "pergunte antes", "avise e siga", "divida só pelo que chegou".

**Erro que vai aparecer:** 134,0 s. O `TryParse` ficou sem o `CultureInfo.InvariantCulture`. A mesma regra da Aula 13.

### E6 — O relatório do turno (75 min · slides 41 a 50)

#### O que a supervisão quer (3 min · slide 41)

Leia a tela esperada de cima para baixo e pergunte: "quais linhas são novas?". O aviso da linha 9, a última linha da tabela e a mensagem da gravação. "Por que a P-07 tem 0,0?"

#### Exemplo — O relatório dos passos (7 min · slides 42 a 44)

1. Execute o `Exemplo_RelatorioDePassos`. O relógio do Leo ficou sem bateria no dia 3.
2. **O fluxograma** (slide 43): siga com o dedo uma linha boa e uma linha com defeito. Os dois caminhos se encontram na próxima linha do arquivo.
3. **A correspondência** (slide 44): cada pergunta da tabela é uma decisão que o aluno vai tomar. **Não escreva o código do Monitor.**

#### Atividade 5 — O relatório do turno (AT05 · 65 min)

| | |
|---|---|
| **O que vai ser ensinado** | Tratar o defeito num projeto real, organizar as contas em métodos, gravar e revisar |
| **Ferramenta** | Visual Studio e Terminal |
| **O que esperar do aluno** | Os cinco testes certos, a ficha da revisão, o sexto commit e a folha do portfólio |

| Quando | Parte | O que fazer |
|---|---|---|
| 0 a 7 min | A — o arquivo com defeito (slide 46) | Todos precisam ver o programa **parar**. Se alguém vê o total 5, copiou o arquivo errado ou copiou para outra pasta. |
| 7 a 19 min | B — avisar e seguir (slide 46) | No fim, a linha 9 avisada e a média **51,2**, errada. Pergunte: "essa média é possível?". Não deixe ninguém consertar no laço: o conserto é o método. |
| 19 a 32 min | C — as contas viram métodos (slide 47) | Indique a AT07 a quem não terminou a Parte B. Quatro `>= 70` viram a constante. |
| 32 a 44 min | D — o relatório (slide 47) | As três trocas do quadro. O vetor tem 7 lugares: 3 prensas e mais 4 linhas. |
| 44 a 50 min | E — os cinco testes (slide 48) | Lembre de voltar o nome e o arquivo com defeito no fim. |
| 50 a 58 min | F — a revisão em pares (slide 49) | Avise 2 minutos antes. Todos trocam de lugar **ao mesmo tempo**, com o programa do jeito que estiver. |
| 58 a 65 min | F — commit e portfólio (slide 50) | V1 a V6 com cada aluno. Comece a conferir já durante a revisão. |

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Ainda para na linha do ERRO" | "Ficou algum `Convert` da temperatura antes da pergunta?" |
| "A temperatura deu 610,0" | "O que a pergunta do exemplo tem entre os parênteses, no meio?" |
| "`temperatura` não existe" | "Você está usando a variável dentro do `if` ou depois dele?" |
| "A média deu 51,2" | "Quantas leituras a P-07 tem? Por quantas você dividiu?" |
| "Deu `CS0161` no método" | "O que o método entrega no fim?" |
| "Deu `CS0128` ou `CS8321`" | "Quantos métodos com esse nome existem? Alguém chama esse método?" |
| "Fora dos limites, no relatório" | "Conte as linhas da tela esperada. Quantos lugares tem o seu vetor?" |
| "O arquivo tem linhas vazias no fim" | "Todos os lugares do vetor receberam um texto?" |
| "O arquivo só tem a última linha" | "Dentro de qual laço está a gravação?" |
| "Digitei `a`, e o programa saiu" | "Que valor o `TryParse` coloca quando não dá certo? O que esse valor faz no menu?" |
| "Não acho o relatório" | "Em que pasta o programa roda? Guia do Visual Studio, seção 20." |
| "Sobrou uma chave" | "**Ctrl + K, Ctrl + D**. Clique ao lado de cada chave: qual é o par dela?" |

A lista completa, com as 26 situações de erro testadas, está no Gabarito, seção 8.

**A revisão em pares.** Antes de trocar, leia o slide 49 com a turma: comenta-se o **código**, e não a pessoa. Mostre a diferença: "está ruim" não ajuda; "não entendi o nome `x`; que tal `temperatura`?" ajuda. A ficha começa por um ponto forte. Quem recebe a sugestão **decide** se muda. Passe pelas duplas e ouça: é também um bom momento para conferir V1 a V4 de quem terminou.

**Quem não vai terminar.** Com a Parte B, o programa já não para: grave o commit com o que está pronto. As Partes C e D são a primeira coisa da Aula 15. A folha do portfólio registra o que falta.

**Autonomia (LOG-CS04).** Quando alguém chamar, pergunte primeiro: "**o que a mensagem diz? Onde você já procurou?**". Hoje há um exemplo com a mesma forma do desafio. Anote quem foi até ele sozinho. Não há nível.

**Se alguém perguntar "e se digitar letra na temperatura?"**, elogie e anote no quadro. A opção 1 ainda para com letras. Com um método `LerTemperatura`, fica fácil consertar: é uma ideia para a Etapa 4.

#### A resposta esperada do Git

```text
> git add .
> git commit -m "Etapa 3: relatório do turno e linha com defeito"
[master d50cdd3] Etapa 3: relatório do turno e linha com defeito
 2 files changed, 83 insertions(+), 29 deletions(-)
> git log --oneline
d50cdd3 Etapa 3: relatório do turno e linha com defeito
86ff1ea Leitura do arquivo do coletor
88cb85a Etapa 2: tabela das prensas com média e alertas
a5abae7 Leituras do turno em vetor, com lista e alertas
d7b1e98 Etapa 1: leituras com recusa e resumo do turno
9cb80c7 Menu do Monitor de Turno com while
> git status
On branch master
nothing to commit, working tree clean
```

Os códigos e os números de linhas mudam em cada computador. O `relatorio_turno.txt` **não** aparece: ele está na pasta `bin`, que o Git ignora.

**Quem terminar antes** faz a AT06, a inspeção da linha (slide 50), em `LOG\Aula14`, fora da pasta da SA3.

### E7 — Fechamento (15 min · slides 51 a 54)

1. **"Tira essa linha do relatório?" (4 min · slide 51).** Compare os dois turnos: com o defeito, o total caiu de 5 para 4. A leitura perdida era a **maior** do turno, 91,0 °C. Leia o pedido: "tira a linha das ignoradas, vai dar pergunta". Um minuto em dupla, duas ou três respostas. O ponto de chegada: a pergunta **precisa** acontecer. Sem a linha, quem lê acha que o turno foi mais tranquilo do que foi.
2. **O quadro (4 min · slide 52).** Os cartões da Etapa 3 vão para Feito, só com o "Pronto quando..." cumprido.
3. **Semáforo (4 min · slide 53).** Individual, no papel. Recolha, com as folhas do portfólio.
4. **Próxima aula (3 min · slide 54).** Pergunte: "se este computador quebrar hoje, onde está o projeto de vocês?". Na Aula 15, o repositório vai para o GitHub e ganha uma página de apresentação. Avise: cada aluno vai precisar de uma conta no GitHub, criada por ele mesmo (Plano de Ensino), e de um e-mail que consiga abrir na aula.

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| **Ctrl + R** duas vezes não faz nada | O perfil de teclado do Visual Studio é outro | Botão direito no nome, **Renomear** |
| O botão **Mostrar Todos os Arquivos** não aparece | O projeto não está selecionado | Clicar uma vez no nome do projeto. Ou abrir a pasta pelo Explorador de Arquivos |
| A pasta `net10.0` tem o CSV, mas não o relatório | O programa não chegou à gravação | Executar a opção 4 até a mensagem final |
| O relatório aberto não muda | O Bloco de Notas mostra o texto de quando foi aberto | Fechar e abrir de novo |
| Troquei o CSV e apareceu o turno anterior | O arquivo foi copiado para a pasta errada, ou não está em **Copiar sempre** | Copiar ao lado do `Program.cs`. Conferir as Propriedades |
| O programa para com `IOException` | O CSV está aberto no Excel | Fechar o Excel |
| Os acentos aparecem trocados no relatório | O arquivo foi aberto num programa antigo, que não reconhece UTF-8 | Abrir no Bloco de Notas ou no Visual Studio |
| O projeto do aluno ficou em casa ou em outro computador | A pasta não foi copiada | Usar o `PontoDePartida_Aula13` e criar o repositório (Guia do Git, seção 19) |

---

## 5. Registro depois da aula

- Escreva a devolutiva da Etapa 3 em cada folha: um ponto forte e **um** ajuste. Ela volta na Aula 15.
- Marque o CR03 na folha e no registro (Critérios, seção 9), com o que falta para a Aula 15.
- Conte os vermelhos de cada frase do semáforo: a Aula 15 começa pela frase com mais vermelhos.
- Anote o que viu do código limpo e da autonomia. Sem nível.
- Anote os tempos reais do passo 4 da AT03 e das Partes C e D da AT05: são os que mais podem variar.
- Anote se os atalhos e o botão das seções 20 e 21 do Guia funcionaram no laboratório.
