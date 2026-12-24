# Guia do docente — tutorial para aplicar a Aula 13 (LOG-A013) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_013.md`;
> - lista V1 a V6, portfólio e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_013.md`;
> - guias das ferramentas: Visual Studio, seções 10, 16, 18 e 19; Git, seção 20.
>
> Os números de slide são os de `../Apresentacao.pptx` (58 slides).
>
> **Sobre as telas.** As telas do Visual Studio, do Bloco de Notas e do Excel são capturas reais de 23 e 24/12/2026. A janela Propriedades aparece como **desenho**. As saídas do console e do Git aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-7 | E se o turno mudar?; o quadro | Os dados precisam sair do código | Quadro do grupo | Ler a devolutiva e saber o que ajustar |
| E2 | 30 | 8-19 | **Atividade 1** — A mochila do jogo; demonstração do elenco | Linha, campo, cabeçalho e texto que vira número | Papel; **Visual Studio** | `linhas.Length` é 5; `campos[1]` é 30 |
| E3 | 20 | 20-25 | **Atividade 2** — Bingo do CSV | Achar um valor pela linha e pelo campo | **Cartela** | 16 chamadas registradas |
| E4 | 40 | 26-34 | **Atividade 3** — O placar que vem do arquivo | Ler, cortar, converter e guardar na matriz | **Visual Studio** | Leo com 1450, sem mudar o programa |
| — | 15 | 35 | Intervalo | — | — | — |
| E5 | 35 | 36-44 | **Atividade 4** — O ponto, o arquivo que falta e o pacote | A regra do ponto; `File.Exists`; dependência | **Visual Studio** | 13,4 s; o aviso no lugar da exceção |
| E6 | 70 | 45-54 | **Atividade 5** — O Monitor lê o arquivo | Usar o arquivo num projeto real | **Visual Studio**; **Terminal** | Os dois turnos certos e o 5º commit |
| E7 | 15 | 55-58 | Fechamento | Cuidar dos dados | Quadro; semáforo | Dizer por que o registro não se altera |

Soma: 15 + 30 + 20 + 40 + 35 + 70 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Uma frase para repetir o dia todo:** "o programa é um; os dados são outros".

**O caminho da aula.** Cada etapa acrescenta **uma** coisa, e o desafio só junta:

| Etapa | O que entra de novo | Onde volta no desafio |
|---|---|---|
| AT01 e AT02 | Linha e campo, no papel | Parte B |
| Demonstração | `ReadAllLines` e `Split` | Parte B |
| AT03 | Do campo para a matriz | Parte C |
| AT04 | O ponto e o arquivo ausente | Partes C e D |

---

## 2. Antes da aula

### Uma semana antes

- [ ] Escrever a devolutiva da Etapa 2 em cada folha do portfólio: um ponto forte e **um** ajuste.
- [ ] Contar o semáforo da Aula 12 e separar a frase com mais vermelhos.
- [ ] Ver no registro da Aula 12 quem não terminou a Etapa 2. Esses alunos recebem o `PontoDePartida_Etapa2` na E1.
- [ ] Perguntar à TI se o laboratório acessa a internet pelo Visual Studio, para o NuGet (PEN-05). Se não acessar, preparar o plano B, no quadro abaixo.
- [ ] Combinar com cada aluno que precisa de adequação o que vai ser usado (Plano de Aula, seção B, "Adequações").

### Um dia antes

- [ ] Fazer a AT03, a AT04 e a AT05 num computador do laboratório, do começo ao fim (PEN-05).
- [ ] **Conferir duas janelas que não foram fotografadas para este material:** as Propriedades do CSV, com **Copiar para Diretório de Saída**, e a do NuGet, em **Projeto > Gerenciar Pacotes do NuGet...**
- [ ] Imprimir as cartelas da AT02: `../Atividades/Cartelas_Bingo_AT02.pdf`, 8 páginas A4, **duas cartelas por página**. Cortar na linha. Uma por dupla. Funciona em preto e branco.
- [ ] Imprimir, por aluno: a AT01, a AT03, a AT04, a AT05 e o semáforo do caderno. Por dupla: a AT02.
- [ ] Compactar `Codigo_Fonte` e `Atividades/drawio` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas das atividades** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`.

<img src="../Atividades/img/cartela_bingo.png" alt="Uma cartela do bingo: o arquivo jogadores.csv, nove valores e o registro das 16 chamadas" width="300">

#### Plano B do pacote, sem internet

1. Num computador com internet, faça a demonstração uma vez. O pacote fica guardado em `%USERPROFILE%\.nuget\packages\newtonsoft.json\13.0.4\`.
2. Copie o arquivo `newtonsoft.json.13.0.4.nupkg` dessa pasta para um pendrive e, no laboratório, para `C:\LOG\Pacotes`.
3. Instale pelo Terminal, na pasta do projeto (testado sem baixar nada):

```text
dotnet add package Newtonsoft.Json --version 13.0.4 --source C:\LOG\Pacotes
```

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: copiar `Demonstracao_Elenco` e `Demonstracao_Pacote` para `LOG\Demonstracao`, abrir o primeiro no Visual Studio e aumentar a fonte (**Ctrl** e a roda do mouse).
- [ ] Deixar o `Exemplo_PassosDoArquivo` copiado para a mesma pasta.
- [ ] Deixar o `leituras_turno.csv` do turno A aberto no Bloco de Notas. **Feche o Excel** antes de executar qualquer programa.
- [ ] Deixar `Gabaritos/Codigo/SA3_MonitorDeTurno_aula13` e `PontoDePartida_Etapa2` numa pasta sua, **fechados**.
- [ ] Prender os quadros dos grupos na parede ou deixar nas mesas.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT03, a AT04 e a AT05 | 2h | 40 min |
| Imprimir e cortar as cartelas; imprimir o caderno | 20 min | 5 min |
| Depois da aula: semáforo e registro | cerca de 1 min por aluno | o mesmo |

---

## 3. Passo a passo da aula

### E1 — E se o turno mudar? (15 min · slides 1 a 7)

1. **A devolutiva e o semáforo (5 min · slides 1 a 4).** Entregue as folhas do portfólio. Cada um lê a sua em silêncio. Diga: "o ajuste é a primeira coisa do desafio de hoje". Depois, retome a frase com mais vermelhos da Aula 12. Se for "sei percorrer a tabela", desenhe uma tabela de 2 × 2 no quadro e faça os dois laços com a turma ditando.
2. **A pergunta (3 min · slide 5).** "Para testar o turno B, o que vocês fizeram?" Trocaram 12 números no código. "E a supervisora, que não programa, faz como?" Deixe a turma chegar à ideia: o número tem de vir de fora.
3. **O quadro (4 min · slide 6).** Cada grupo escreve de 3 a 5 cartões para a Etapa 3, com verbo e "Pronto quando...". Exemplos, se o grupo travar:

    | Tarefa | Pronto quando... |
    |---|---|
    | Fazer os ajustes da Etapa 2 | cada um tem o ajuste gravado num commit |
    | Ler o arquivo do coletor | a opção 4 mostra "12 leituras" |
    | Mostrar a tabela a partir do arquivo | o turno B aparece sem mudar o código |
    | Avisar quando o arquivo falta | o programa mostra o aviso e volta ao menu |
    | Gravar o relatório | fica para a Aula 14 |

4. **A pasta (3 min · slide 7).** `LOG\Aula13`, com os arquivos do `.zip`. Quem não terminou a Etapa 2 copia o `Program.cs` do `PontoDePartida_Etapa2` para o próprio projeto e grava um commit.

### E2 — O arquivo por dentro (30 min · slides 8 a 19)

#### O jogo salvo (1 min · slide 8)

"O jogo muda quando você salva a partida?" Não. O que muda é o arquivo salvo. Guarde essa comparação: ela explica a aula inteira.

#### Linhas e campos (7 min · slides 9 a 11)

1. Abra o CSV do turno A no Bloco de Notas. Pergunte: "o que vocês acham que é cada pedaço?". A turma descobre a máquina, a hora e a temperatura. A vibração costuma passar batida: diga que ela está no arquivo e ainda não vai ser usada.
2. Abra o mesmo arquivo no Excel por alguns segundos, só para mostrar que é o mesmo arquivo. **Feche.**

<img src="../img/csv_excel.png" alt="O arquivo do coletor no Excel, com cada campo numa coluna" width="400">

> **Um detalhe para quem perguntar.** No Excel em português, o `61.0` aparece encostado à **esquerda**: ele ficou como texto. O Excel também estranhou o ponto. É a mesma situação que a turma vai resolver na AT04.

3. No slide 10, cada linha vira um lugar do vetor `linhas`. No slide 11, o `Split` corta uma linha e gera outro vetor, `campos`. Faça o gesto: a mão aberta de lado é a **linha**; a mão cortando o ar é o **Split**.

<img src="../img/split_campos.png" alt="A linha Ana;10;7 cortada em três campos" width="400">

#### Atividade 1 — A mochila do jogo (AT01 · 12 min · slides 12 a 15)

| | |
|---|---|
| **O que vai ser ensinado** | Achar uma linha e um campo; separar texto de número; acompanhar o laço que lê |
| **Ferramenta** | Papel |
| **O que esperar do aluno** | 5 linhas, contando o cabeçalho; `3030` e `60` |

1. **Parte A (6 min · slide 13).** Individual. Antes de responder, todos numeram as linhas a partir do 0. É esse gesto que evita o erro mais comum.
2. **Parte B (2 min · slide 14).** `campos[1] + campos[1]` mostra **3030**. Deixe a turma rir e pergunte: "por quê?". São dois textos, um colado no outro.
3. **Parte C (4 min · slide 15).** A tabela do laço, com o total 1, 3, 33 e 38. Pergunte: "o que aconteceria se o laço começasse na 0?". Ele tentaria transformar a palavra `quantidade` em número. Não responda mais que isso: a AT03 mostra o erro na tela.

**Erro que vai aparecer:** responder que `linhas[2]` é a espada. O aluno contou só os itens. Volte ao cabeçalho.

#### Demonstração — O elenco sai do código (10 min · slides 16 a 19)

O projeto `Demonstracao_Elenco` já tem o `elenco.csv` com **Copiar sempre**. O programa começa com os três vetores.

1. **Antes (1 min · slide 16).** Execute. São 4 jogadores e o total 24.
2. **Ler (3 min).** Apague os três vetores. No lugar, escreva `string[] linhas = File.ReadAllLines("elenco.csv");`. Fale em português: "abra o arquivo e me dê todas as linhas".
3. **O laço (3 min · slide 17).** Troque `int i = 0` por `int i = 1` e `nomes.Length` por `linhas.Length`. Pergunte antes: "por que 1?". Dentro do laço, escreva o `Split` e a conversão dos gols. Troque `nomes[i]` por `campos[0]` e `camisas[i]` por `campos[1]`.

![O programa pronto, no editor do Visual Studio](../img/vs_separar_campos.png)

4. **A mesma tela (1 min).** Execute. Nada mudou para quem usa.
5. **Outro elenco (2 min · slides 18 e 19).** Abra o `elenco.csv` no Visual Studio, apague tudo e deixe só o cabeçalho, `Eva;7;12` e `Rui;9;8`. Salve e execute: duas pessoas, total 20. "Quantas linhas do programa eu mudei?" Nenhuma.

> **Não deixe uma linha em branco no fim do arquivo.** Se o cursor estiver numa linha vazia, abaixo da última, está tudo bem. O problema é uma **segunda** linha vazia: o programa lê essa linha, não acha o campo e para.

### E3 — Jogo: bingo do CSV (20 min · slides 20 a 25)

#### Atividade 2 — Bingo do CSV (AT02 · 20 min)

| | |
|---|---|
| **O que vai ser ensinado** | Achar um valor pela linha e pelo campo, com as contagens a partir do 0 |
| **Ferramenta** | Uma cartela por dupla e os slides. Sem computador |
| **O que esperar do aluno** | O valor escrito no registro **antes** de procurar na cartela |

1. **As regras (3 min · slides 20 a 22).** O arquivo está impresso na cartela. São 9 valores. Fecha quem marcar três em linha: deitada, em pé ou na diagonal.
2. **Treino (2 min · slide 23).** Três chamadas com o arquivo da mochila: `escudo`, `5` e **PARE**, porque o campo 3 não existe.
3. **As 16 chamadas (12 min · slide 24).** Cada clique mostra uma chamada. Dê cerca de 40 segundos para cada uma. Leia em voz alta: "linha 4 cortada, campo 2".

| Nº | Chamada | Valor | Nº | Chamada | Valor |
|---|---|---|---|---|---|
| 1 | linha 1, campo 0 | Ana | 9 | linha 8, campo 3 | 1.74 |
| 2 | linha 4, campo 2 | 21 | 10 | linha 6, campo 2 | 3 |
| 3 | linha 2, campo 3 | 1.88 | 11 | linha 1, campo 4 | **PARE** |
| 4 | linha 7, campo 1 | 11 | 12 | linha 2, campo 1 | 1 |
| 5 | linha 0, campo 2 | **gols** | 13 | linha 5, campo 3 | 1.62 |
| 6 | linha 5, campo 0 | Elisa | 14 | linha 7, campo 0 | Gabi |
| 7 | linha 3, campo 1 | 4 | 15 | linha 3, campo 2 | 12 |
| 8 | linha 9, campo 0 | **PARE** | 16 | linha 8, campo 0 | Hugo |

4. **Quando alguém gritar "CSV!".** Confira as três chamadas no arquivo, com a turma. Depois, **continue até a chamada 16**: as outras duplas ainda podem fechar, e todas treinam. Com as 16 cartelas, a primeira a fechar é a **cartela 3**, na chamada 9. A tabela completa está no Gabarito, seção 2.
5. **Fechamento (3 min · slide 25).** As três perguntas do caderno. A última prepara a AT04: as alturas estão com **ponto**.

**Menos de 16 duplas:** entregue as primeiras cartelas. A 3 precisa estar entre elas.

**Se o slide mostrar todas as chamadas de uma vez** (em outro programa de apresentação ou no PDF), leia a tabela acima em voz alta e escreva uma por vez no quadro.

**Adequação.** Quem não ouve bem acompanha pelo slide. Espere todas as duplas levantarem a mão antes da próxima.

### E4 — O placar que vem do arquivo (40 min · slides 26 a 34)

#### Atividade 3 — O placar que vem do arquivo (AT03 · 40 min)

| | |
|---|---|
| **O que vai ser ensinado** | Pôr o arquivo no projeto, ler, cortar, converter e guardar cada valor no lugar certo da matriz |
| **Ferramenta** | Visual Studio, com o projeto `AT03_PlacarDoArquivo` |
| **O que esperar do aluno** | O placar igual ao da Aula 12 e, depois, o Leo com 1450 |

1. **Os pontos no código (4 min · slide 27).** Execute: 950 e 1150. É o placar da Aula 12.
2. **O arquivo dentro do projeto (10 min · slides 28 a 30).** É a parte mais mecânica e a que mais trava. Faça junto, sem pressa:
    - copiar o CSV para a pasta do projeto, ao lado do `Program.cs`;
    - clicar **uma vez** no arquivo, no Gerenciador de Soluções;
    - **F4**, **Copiar para Diretório de Saída**, **Copiar sempre**.

<img src="../../Ferramentas/img/desenho_vs_propriedades_copiar.png" alt="Desenho da janela Propriedades, com Copiar sempre" width="380">

3. **Por que copiar? (com o item anterior · slide 29).** O programa pronto mora em outra pasta. Ele procura o arquivo **onde ele mora**.

<img src="../img/onde_fica_o_arquivo.png" alt="A pasta do projeto e a pasta do programa pronto, com a cópia do arquivo" width="430">

4. **Cortar as linhas (8 min · slide 31).** Execute depois do `Split`: aparecem seis frases, como "Bia fez 300 na fase 1". Pare aqui. A turma viu o arquivo virar informação.
5. **Guardar na matriz (10 min · slides 32 e 33).** Duas perguntas para cada linha do arquivo: "de quem é?" e "qual fase?". Pegue a linha `Leo;2;500` e ande com o dedo pelo vetor `nomes`: Bia, não; Leo, sim. É a linha 1. A fase 2 vai para a coluna 1.
6. **Outro arquivo (3 min · slide 34).** Só o CSV muda, de 400 para 700. Leo passa a 1450.
7. **O erro de propósito (5 min · slide 34).** Todos trocam para `int i = 0;` e executam pelo **botão verde**. A exceção é a `FormatException`, e a mensagem mostra a palavra: `The input string 'fase' was not in a correct format.` Leia com a turma: "o texto 'fase' não está no formato certo". De onde veio? Do cabeçalho.

**Erros que vão aparecer:** o arquivo sem o **Copiar sempre** (`FileNotFoundException`, com o nome certo); `Split(",")` ou `Split(',')`; `campos[3]`; faltar o `- 1`; esquecer de apagar os números antigos da matriz. Neste último, o placar parece certo, porque os números são os mesmos. O passo 5 revela.

> **Por que não simplificar, guardando na ordem?** Daria certo com este arquivo. Mas, se duas linhas trocarem de lugar, os totais viram 900 e 1200, sem nenhum aviso (teste real). Quem procura o nome não depende da ordem.

### Intervalo (15 min · slide 35)

### E5 — O ponto, o arquivo que falta e o pacote (35 min · slides 36 a 44)

#### Atividade 4 — O ponto, o arquivo que falta e o pacote (AT04 · 35 min)

| | |
|---|---|
| **O que vai ser ensinado** | Converter o número com ponto; avisar que o arquivo falta; o que é uma dependência |
| **Ferramenta** | Visual Studio, com o projeto `AT04_TemposDaCorrida` |
| **O que esperar do aluno** | 13,4 s, e não 134,0 s; o aviso no lugar da exceção |

1. **O que há de errado? (5 min · slide 37).** Não conte. Execute e pergunte: "alguém corre 100 metros em 134 segundos?". É mais devagar que andar. O programa **não avisou**. Esse é o ponto da aula: erro que não para é o mais perigoso.
2. **As duas regras (com o item seguinte · slide 38).** Do teclado vem **vírgula**, porque quem digita é uma pessoa no Brasil. Do arquivo vem **ponto**, porque quem grava é uma máquina.
3. **Avisar que o número tem ponto (6 min · slide 39).** O `using` vai no começo. Quem escrever `using` no meio recebe o `CS1529`; quem esquecer, o `CS0103`.
4. **O arquivo que falta (5 min · slide 40).** Todos trocam o nome para `tempo.csv` e executam pelo **botão verde**. A tela é parecida com esta, do `Exemplo_NomeErrado`:

![A FileNotFoundException no Visual Studio: a linha, a mensagem e o arquivo no Gerenciador de Soluções](../../Ferramentas/img/vs_21_arquivo_nao_encontrado.png)

Leia na ordem dos números: **a linha (1), a mensagem (2) e o nome verdadeiro (3)**. A mensagem mostra a pasta `bin\Debug\net10.0`: é a figura do slide 29.

5. **Perguntar antes de ler (9 min · slide 41).** O `if` abre antes da leitura e fecha no fim do programa. O **Ctrl + K, Ctrl + D** arruma a margem e mostra se as chaves estão certas. Primeiro, o teste com o nome errado; depois, com o certo.

<img src="Gabaritos/img/vs_tempos_codigo.png" alt="O programa dos tempos pronto, no editor do Visual Studio" width="430">

#### Demonstração — O pacote (10 min · slides 42 a 44)

Só o docente faz. A turma preenche a tabela da Parte E.

1. **O problema (1 min · slide 42).** O site do campeonato pede o placar em JSON: `[[300,450,200],[250,500,400]]`. "Dá para escrever isso com `Write`?" Dá. "E se alguém já fez?"
2. **Instalar (4 min).** No `Demonstracao_Pacote`: **Projeto > Gerenciar Pacotes do NuGet...**, guia **Procurar**, `Newtonsoft.Json`, versão **13.0.4**. **Antes de clicar em Instalar**, mostre o autor, a versão e a licença. São as respostas da tabela.
3. **Usar (2 min · slide 43).** `using Newtonsoft.Json;` no começo e, no lugar da mensagem, as duas linhas:

```csharp
Console.WriteLine(JsonConvert.SerializeObject(nomes));
Console.WriteLine(JsonConvert.SerializeObject(pontos));
```

4. **Onde fica registrado (1 min · slide 43).** Abra o `.csproj` e mostre a linha `PackageReference`.
5. **Vale a pena? (2 min · slide 44).** A última pergunta da Parte E. Para três linhas, não. Para algo grande e bem testado, sim. **O Monitor de Turno não usa pacote.**

**Sem internet:** faça a instalação pelo Terminal, com o plano B. Se nada funcionar, abra o `Demonstracao_Pacote_pronta` num computador em que o pacote já foi baixado, ou mostre só os slides.

> **Para o docente.** O .NET tem o `System.Text.Json`, que não precisa de pacote. O `Newtonsoft.Json` foi escolhido porque mostra uma dependência de verdade com duas linhas. Se um aluno avançado perguntar, a resposta é essa.

### E6 — O Monitor lê o arquivo (70 min · slides 45 a 54)

#### A tela que a supervisão quer (3 min · slide 45)

São duas telas: com o arquivo e sem o arquivo. Pergunte: "o que muda para a supervisora em relação à Aula 12?". A tabela é a mesma. O que muda é que ela pode trocar o turno sem chamar ninguém.

#### Exemplo — Os passos do arquivo (7 min · slides 46 a 49)

1. Execute o `Exemplo_PassosDoArquivo`. A tabela é a da Aula 12.
2. **A linha 5 do arquivo** (slide 47): `Bia;2;7800`. "De quem é? Qual coluna?" Linha 1, coluna 1.

<img src="../img/de_quem_e_a_linha.png" alt="A linha 5 do arquivo encontra o lugar dela na matriz" width="430">

3. **O fluxograma** (slide 48): siga com o dedo uma volta do laço.
4. **A correspondência** (slide 49): pessoa vira prensa; dia vira hora; `int` vira `double`, com o ponto. **Não escreva o código do Monitor.**

#### Atividade 5 — O Monitor lê o arquivo do coletor (AT05 · 60 min)

| | |
|---|---|
| **O que vai ser ensinado** | Usar o arquivo num projeto real e deixar o programa preparado para a falta dele |
| **Ferramenta** | Visual Studio e Terminal |
| **O que esperar do aluno** | Os quatro testes certos e o quinto commit |

| Quando | Parte | O que fazer |
|---|---|---|
| 0 a 10 min | A — ponto de partida, ajuste e arquivo (slide 51) | Todos precisam ver o total 5 antes de mexer. O ajuste da Etapa 2 é pequeno: quem precisar de mais de 5 min faz no fim. Passe olhando o **Copiar sempre**. |
| 10 a 24 min | B — ler e mostrar (slide 51) | No fim, 12 mensagens provisórias, com a tabela antiga embaixo. |
| 24 a 40 min | C — do arquivo para a matriz (slide 52) | Indique a AT07 a quem não terminou a Parte B. Quem vê 610,0 esqueceu o `InvariantCulture`. |
| 40 a 50 min | D — se o arquivo faltar (slide 52) | O `if` abraça a opção 4 inteira. As chaves são a dificuldade: **Ctrl + K, Ctrl + D**. |
| 50 a 60 min | E — testes, commit e conferência (slides 53 e 54) | No teste 2, só o arquivo muda. Lembre de voltar o nome e o turno A antes do commit. V1 a V6 com cada aluno. |

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Diz que não achou o arquivo, mas ele está lá" | "Lá onde? Em que pasta a mensagem diz que procurou?" |
| "A temperatura deu 610,0" | "Quanto está no arquivo? O que há no arquivo que o teclado não tem?" |
| "Deu erro com a palavra 'hora'" | "Em que linha do arquivo está essa palavra?" |
| "Deu erro com '61.0'" | "Você converteu qual campo? Conte a partir do 0." |
| "`CultureInfo` está em vermelho" | "O que o exemplo do ponto tem na primeira linha?" |
| "A P-09 ficou toda com zero" | "Como o nome está escrito no arquivo? E no vetor?" |
| "Fora dos limites, na linha da tabela" | "Qual é a maior hora? Existe essa coluna?" |
| "`tabela` não existe, na parte de mostrar" | "Entre quais chaves a tabela nasceu?" |
| "Troquei o arquivo e apareceu o turno A" | "Você trocou o arquivo do projeto ou outro? Está em Copiar sempre?" |
| "Agora sobrou uma chave" | "Clique ao lado de cada chave: qual é o par dela?" |

A lista completa, com 23 situações de erro e 2 jeitos diferentes que também dão certo, está no Gabarito, seção 8. Todas foram testadas.

**Quem não vai terminar.** As partes A, B e C já formam um programa que lê o arquivo: grave o commit com o que está pronto. A parte D é a primeira coisa da Aula 14.

**Autonomia (LOG-CS04).** Quando alguém chamar, pergunte primeiro: "**o que a mensagem diz? Onde você já procurou?**". Hoje há muitas exceções, e todas estão na tabela de erros do Material Teórico, seção 14. Anote quem foi até ela sozinho. Não há nível.

**Se alguém perguntar "e se uma linha do arquivo vier com defeito?"**, elogie e anote no quadro. Hoje o programa para. É a abertura da Aula 14.

#### A resposta esperada do Git

```text
> git add .
> git commit -m "Leitura do arquivo do coletor"
[master 86ff1ea] Leitura do arquivo do coletor
 3 files changed, 77 insertions(+), 35 deletions(-)
 create mode 100644 SA3_MonitorDeTurno/leituras_turno.csv
> git log --oneline
86ff1ea Leitura do arquivo do coletor
88cb85a Etapa 2: tabela das prensas com média e alertas
a5abae7 Leituras do turno em vetor, com lista e alertas
d7b1e98 Etapa 1: leituras com recusa e resumo do turno
9cb80c7 Menu do Monitor de Turno com while
> git status
On branch master
nothing to commit, working tree clean
```

Os códigos e os números de linhas mudam em cada computador. O `.csproj` entra no commit porque guarda o **Copiar sempre**. Quem gravou o ajuste da Etapa 2 em separado tem mais de 5 commits.

**Quem terminar antes** faz a AT06, o placar em JSON (slide 54), em `LOG\Aula13`, fora da pasta da SA3. Precisa de internet ou do plano B.

### E7 — Fechamento (15 min · slides 55 a 58)

1. **"Apaga essa linha?" (4 min · slide 55).** Leia o pedido: "a leitura de 91,0 assustou. Apaga essa linha do arquivo, para o relatório ficar bonito". Dê um minuto em dupla e ouça duas ou três respostas. O ponto de chegada: o arquivo é o **registro** do turno. Se a leitura parece errada, avisa-se e investiga-se. Se for verdadeira, apagar esconde um risco para quem trabalha na prensa.
2. **O quadro (4 min · slide 56).** Cada grupo move os cartões da leitura para Feito. O cartão do relatório fica em A fazer.
3. **Semáforo (4 min · slide 57).** Individual, no papel. Recolha, com as folhas do portfólio.
4. **Próxima aula (3 min · slide 58).** Pergunte: "a supervisora viu a tabela na tela. **E se ela quiser guardar?**". Na Aula 14, o Monitor grava o relatório, aprende a lidar com uma linha com defeito, e o código é organizado em **métodos**.

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| A janela Propriedades não aparece | Está fechada ou atrás de outra | Menu **Exibir**, ou **F4** com o arquivo selecionado |
| As Propriedades mostram outra coisa | O arquivo não está selecionado | Clicar uma vez no CSV, no Gerenciador de Soluções |
| O CSV não aparece no Gerenciador de Soluções | Foi copiado para outra pasta | Conferir se está ao lado do `Program.cs`. Se estiver, **Projeto > Adicionar Item Existente...** |
| O arquivo se chama `pontos_fases.csv.txt` | O Windows escondeu o final do nome | Mudar o nome no Gerenciador de Soluções |
| O duplo clique no CSV abre o Excel, e o programa para | O Excel está com o arquivo aberto | Fechar o Excel. Abrir o CSV sempre pelo Visual Studio ou pelo Bloco de Notas |
| O aluno salvou o CSV pelo Excel | O Excel pode mudar o conteúdo do arquivo | Copiar de novo o arquivo de `Arquivos_CSV` |
| A janela da exceção aparece, e o aluno não consegue continuar | A depuração está parada no erro | **Parar Depuração** (**Shift + F5**), corrigir e executar de novo |
| 134,0 não aparece: o tempo já sai certo, 13,4, sem o `InvariantCulture` | O Windows do laboratório está em outro idioma | Mostrar no computador do projetor. Manter o `InvariantCulture`: ele funciona em qualquer idioma. Anotar para a TI (PEN-05) |
| O NuGet não mostra nenhum pacote | Sem internet, ou o endereço está bloqueado | Plano B, na seção 2 |
| `CS0246` depois de copiar o projeto pronto do pacote | O pacote não foi baixado neste computador | Conectar à internet e compilar, ou usar o plano B |
| O projeto do aluno ficou em casa ou em outro computador | A pasta não foi copiada | Usar o `PontoDePartida_Etapa2` e criar o repositório (Guia do Git, seção 19) |

---

## 5. Registro depois da aula

- Conte os vermelhos de cada frase do semáforo: a Aula 14 começa pela frase com mais vermelhos.
- Preencha o registro (Critérios, seção 8): quais itens de V1 a V6 estão em "sim" e o que falta para a Aula 14.
- Atualize o CR02 de quem fez o ajuste da Etapa 2.
- Anote as observações da autonomia. Sem nível.
- Anote os tempos reais do passo 2 da AT03 e das partes C e D da AT05: são os que mais podem variar.
- Anote se o NuGet funcionou no laboratório.

---

## 6. Referências

`../Referencias.md`.
