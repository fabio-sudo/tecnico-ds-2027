# Aula 16 — Critérios e instrumentos de avaliação

**LOG-A016 · LOG-SA3 (entrega e apresentação) · Status de produção: Aprovado (v0.1, 24/12/2026) · Só para o docente**

Fundamentos:

- projeto, com acompanhamento das etapas (MSEP p. 118);
- seminário: roteiro com os pontos-chave e exposição preparada antes (MSEP p. 122-123);
- funções da avaliação (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127), prova prática e portfólio (MSEP p. 128) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- mediação (MSEP p. 152), menção (MSEP p. 153-157), feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA3 (`../../Situacoes_de_Aprendizagem/LOG-SA3.md`, seções 14 a 18).

> Esta é a aula da **avaliação somativa da SA3**, como prevê o plano de ensino aprovado ("Somativa da SA3 (portfólio e prova prática) e autoavaliação"). **A conversão dos critérios em menção ou nota depende do Regimento da unidade (PEN-04)**: este material não define nota mínima nem peso.

## 1. Onde cada critério da SA3 é avaliado

Quase tudo já foi visto nas etapas. Hoje o docente **confirma com dados novos** e registra.

| Critério | Tipo | Capacidades | Já visto | Hoje | Evidência |
|---|---|---|---|---|---|
| LOG-SA3-CR01 | Dicotômico | LOG-CB03 | Etapa 1 (Aula 10) | Prova, Parte B; leitura dos laços | O programa recusando letra e valor fora da faixa |
| LOG-SA3-CR02 | Dicotômico | LOG-CB10, LOG-CB06 | Etapa 2 (Aula 12) | Prova, Partes A e B: turno novo e resumo | A tabela e o resumo com os valores certos |
| LOG-SA3-CR03 | Dicotômico | LOG-CB12, LOG-CB09 | Etapa 3 (Aula 14) | Prova, Partes A e B: linha com defeito e arquivo ausente | `relatorio_turno.txt` do turno da prova |
| LOG-SA3-CR04 | Gradual | LOG-CB11 | Anotações das Aulas 14 e 15 | Leitura do código com a **rubrica** (seção 4) e Parte C | `Program.cs`; folha da Parte C |
| LOG-SA3-CR05 | Dicotômico | LOG-CB14 | Etapa 4 (Aula 15), a lápis | O repositório no site, depois do commit de entrega | Página do repositório; `git log` |
| LOG-SA3-CR06 | Gradual | LOG-CS04 | Sete observações (Aulas 9 a 15) | Oitava observação e **nível**, com a rubrica (seção 5) | Registros de decisões; fichas |

**A apresentação de 5 minutos** é evidência da SA3 (LOG-SA3, seção 16: "Registro da apresentação"). Ela mostra o produto e o que o aluno entende dele. **Não há critério de oratória**: falar baixo, ler o roteiro ou ficar nervoso não muda nenhum critério.

## 2. O turno da prova: os valores certos

Há duas versões do arquivo, para vizinhos não terem os mesmos números. Os arquivos estão em `Arquivos_da_Prova` e são entregues só na E4. As telas são de execuções reais do programa de referência (24/12/2026).

#### Turno X (`turno_X`)

```text
Arquivo leituras_turno.csv: 12 leituras.
Linha 8 ignorada: P-03;3;ERRO;3.2
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       68,0    70,0     0,0    66,0    68,0        1
P-07       69,5    72,0    75,5    77,0    73,5        3
P-09       64,0    65,0    68,5    70,5    67,0        1
Alertas       0       2       1       2   Total: 5
Linhas ignoradas: 1. O 0,0 quer dizer sem leitura.
Relatório gravado em relatorio_turno.txt.
```

#### Turno Y (`turno_Y`)

```text
Arquivo leituras_turno.csv: 12 leituras.
Linha 12 ignorada: P-07;4;SEM SINAL;5.5
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       64,5    66,0    67,0    70,5    67,0        1
P-07       66,0    70,0    68,0     0,0    68,0        1
P-09       71,0    72,5    74,0    78,5    74,0        4
Alertas       1       2       1       2   Total: 6
Linhas ignoradas: 1. O 0,0 quer dizer sem leitura.
Relatório gravado em relatorio_turno.txt.
```

Os dois turnos têm uma leitura **exatamente em 70,0 °C** e uma linha com defeito na mesma prensa. Se a média dessa prensa sair errada, o zero entrou na conta.

### A bateria B1 a B10

O conferidor (seção 3) usa um terceiro turno, com dois defeitos. À mão, use a tela da Parte A e refaça os testes da Parte B.

| Caso | Critério | O que testa | Resultado certo no turno da conferência |
|---|---|---|---|
| B1 | CR02 | Média só com as leituras que chegaram | 64,0, 73,0 e 67,0 |
| B2 | CR02 | Alertas por prensa e por hora, com o 70,0 | 1, 3 e 0; por hora 1 1 1 1; total 4 |
| B3 | CR03 | Duas linhas com defeito | Avisa as linhas 3 e 13 e conta 2 |
| B4 | CR03 | O relatório gravado | As mesmas linhas da tela |
| B5 | CR03 | Sem o arquivo do coletor | Avisa e volta ao menu |
| B6 | CR01 | Letra no menu | Avisa e mostra o menu de novo |
| B7 | CR01 | `oito`, 9, `quente` e 151 | Pergunta de novo |
| B8 | CR02 | 69,9, 70,0, 85,5 e 60,6 | Média 71,5; máxima 85,5; mínima 60,6 |
| B9 | CR02 | Alertas no resumo | 2 |
| B10 | CR02 | Alertas na lista | 2 leituras marcadas |

### O que cada erro típico faz na bateria

As doze versões abaixo foram compiladas, executadas e passaram pelo conferidor em 24/12/2026. Os casos que não aparecem na linha dão o resultado certo.

| Erro no programa | Casos que revelam | O que aparece |
|---|---|---|
| `> TemperaturaDeAlerta`, sem o igual | B2, B9 e B10 | O 70,0 não conta: P-03 com 0 alertas; resumo com 1 |
| Média dividida por `horas`, com o zero | **só B1** | P-07 com 54,8 e P-09 com 50,2 |
| Sem o `TryParse` na linha do arquivo | B1 a B4 | O programa para: `FormatException`, 'ERRO' |
| Sem a pergunta `File.Exists` | **só B5** | O programa para: `FileNotFoundException` |
| Sem o `CultureInfo.InvariantCulture` | B1 e B2 | 700,0 no lugar de 70,0; total 10 |
| Não grava o relatório | **só B4** | A tela está certa, mas não há arquivo |
| Letra no menu para o programa | **só B6** | `FormatException`, 'a' |
| Letra na leitura para o programa | B7 a B10 | `FormatException`, 'quente' |
| Recusa com `&&` no lugar de `\|\|` | B8 a B10 | Não pergunta nenhuma temperatura |
| Mínima começa em 0 | **só B8** | Mínima 0,0 |
| Contador da hora não volta a zero | **só B2** | Alertas por hora 1 2 3 4; total 10 |
| Número da linha sem o `+ 1` | **só B3** | Avisa as linhas 2 e 12 |

## 3. Prova prática (AT05, ou AT05 com a AT07)

| Item | Descrição |
|---|---|
| **O que será avaliado** | LOG-CB03 (laço), LOG-CB10 e CB06 (vetor, matriz e contas), LOG-CB12 e CB09 (tipos de dados e solução do problema), LOG-CB11 (código limpo), LOG-CB14 (repositório) e LOG-CS04 (autonomia). |
| **Como será avaliado** | Individual, durante 80 min da E4. O aluno consulta o próprio repositório, o caderno, o Material Teórico, os exemplos e os guias. Não consulta colegas nem pede o código a um assistente de inteligência artificial. O docente passa em cada computador: olha a execução, lê o código e conversa (cerca de 3 min por aluno). |
| **Instrumento** | Prova prática com bateria de casos e lista de verificação (MSEP p. 128-133); portfólio da SA3 (MSEP p. 128); duas rubricas de 4 níveis. |
| **Evidência esperada** | O repositório com o commit `Versão entregue da SA3`; o `relatorio_turno.txt` do turno da prova; as folhas da prova; a ficha da banca. |
| **Estratégia de feedback** | Na hora: diga só **qual teste falhou** e o que apareceu, sem dizer a causa. O aluno pode corrigir até o fim da prova. Coletivo na E5. Individual e escrito, por critério, na Aula 17. |
| **Recuperação** | Contínua: a AT02 e a própria prova, com correção até o fim do tempo. Paralela: a estufa de pintura (seção 7). |

### Lista de verificação

| Critério | Atende quando... | Atende | Não atende |
|---|---|---|---|
| CR01 | Letra e valor fora da faixa são recusados com laço, e as leituras são percorridas com laço, sem bloco repetido (B6 e B7). | | |
| CR02 | As leituras estão em vetor, a tabela está em matriz, e **todos** os números do turno da prova e do resumo estão certos (B1, B2, B8 a B10). | | |
| CR03 | Lê o CSV, avisa a linha com defeito, avisa o arquivo ausente e grava o relatório, sem o programa parar (B3 a B5). | | |
| CR05 | No site: README na primeira página e commits das quatro etapas, com a versão entregue. | | |

### O conferidor opcional (`Conferir_SA3.ps1`)

O script aplica a bateria em poucos segundos. Depois, mostra onde há `70` ou `150` fora de uma constante, a lista dos métodos, o README e o histórico. Ele trabalha numa **cópia temporária**: não muda o repositório do aluno. **Ele não decide o critério**: serve para sobrar tempo para a conversa. O uso está no Guia do Docente, seção 5.

**Casos de dúvida** (proposta da v0.1, aprovada em 24/12/2026):

- **O critério atendia na etapa e falhou hoje:** vale a versão entregue. Diga qual teste falhou e dê a chance de corrigir.
- **O critério não atendia na etapa e hoje atende:** atende. O portfólio mostra o caminho; o registro é o de hoje.
- **Só o limite está errado** (`>` no lugar de `>=`): CR02 "não atende". O critério pede os totais certos, e o 70,0 está nos dados.
- **O programa mostra a tabela certa com outro alinhamento ou outras palavras:** atende. O conferidor pode marcar "confira": olhe a tela.
- **O programa não tem o menu inteiro, mas a opção 4 funciona:** CR03 pode atender. Confira CR01 e CR02 pelo que existe.
- **Média e alertas certos, com as contas dentro do menu, sem métodos:** CR02 atende. A falta de métodos é assunto do CR04.
- **Programa certo, mas sem o commit de entrega:** CR01 a CR03 são conferidos no programa. O commit é feito na hora. O CR05 é visto no site.
- **O README e as quatro etapas estão no site, mas falta o commit de hoje:** CR05 atende. O texto do critério pede as etapas. Registre a observação.
- **O aluno usou o ponto de partida na Etapa 3:** os critérios das partes que vieram prontas dependem da **explicação** na Parte C e na conversa. Quem explica o que o trecho faz e o altera atende.
- **O aluno não tem conta no GitHub (PEN-10):** o CR05 fica pendente até a conta ser liberada. Não é "não atende" por um problema de acesso.
- **O aluno faltou à apresentação:** ele apresenta ao docente ou a uma banca na recuperação. Os critérios não dependem da plateia.

## 4. Código limpo: a rubrica (CR04)

**LOG-CB11 — Aplicar técnicas de código limpo (*clean code*)** (PC p. 30). Critério gradual LOG-SA3-CR04: "Código limpo: nomes significativos, métodos curtos com uma responsabilidade e sem números mágicos (rubrica de 4 níveis)."

A turma recebe a rubrica **antes** de ser avaliada: ela é o assunto da AT01.

| Nível | O que se vê no código |
|---|---|
| 4 — Plenamente desenvolvida | As três regras valem no programa inteiro, e a pessoa **explica por que** uma parte ficou assim. |
| 3 — Desenvolvida | As três regras valem, com um ou dois deslizes pequenos: um nome vago, um número solto. Outra pessoa lê e entende. |
| 2 — Em desenvolvimento | Uma das três regras falta no programa, ou os deslizes são muitos. Quem lê precisa perguntar. |
| 1 — Não desenvolvida | Faltam duas ou três regras. Só quem escreveu entende. |

As três regras: **o nome diz o que é**; **sem número mágico**; **método curto, com uma tarefa só, sem bloco repetido** (Aula 14).

#### Como dar o nível em um minuto

1. **Nomes:** leia os nomes do começo do programa e dos métodos. Há algum `x`, `a2`, `aux`?
2. **Números:** o conferidor mostra os `70` e `150` soltos. À mão: **Ctrl + F** no Visual Studio.
3. **Métodos:** conte quantos são do aluno e procure um bloco copiado.
4. **Pergunta que separa o 4 do 3:** "o supervisor quer o alerta a partir de 75 °C. O que você muda? Em quantos lugares?". Depois: "por que este trecho virou um método?".

#### O que não conta como deslize

- O `0` que começa um contador e o `1` que soma um.
- A opção 4 comprida, dentro do menu. É assim que a turma construiu o programa, e transformar a leitura num método que devolve uma matriz não foi ensinado. Quem fez também está certo.
- O `maquinas = 3` e o `horas = 4` em variáveis: têm nome.
- Comentário demais ou de menos.

## 5. Autonomia: a rubrica (CR06)

**LOG-CS04 — Demonstrar autonomia** (PC p. 30). Critério gradual LOG-SA3-CR06: "Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis)."

| Nível | Descrição observável |
|---|---|
| 4 — Plenamente desenvolvida | Lê a mensagem, procura no material ou no guia e só então pede ajuda, dizendo o que já tentou. Registra onde travou, onde procurou e o que decidiu, sem ser lembrado. |
| 3 — Desenvolvida | Quase sempre procura antes de pedir ajuda. Registra as decisões, às vezes depois de um lembrete. |
| 2 — Em desenvolvimento | Procura quando o docente pergunta "onde você já procurou?". Registra pouco. |
| 1 — Não desenvolvida | Pede a resposta antes de procurar, mesmo com o lembrete, e não registra. |

- **O nível é o que se repete** nas oito aulas, e não o que aconteceu hoje. Junte as sete anotações (Critérios das Aulas 9 a 15, seção "Autonomia") antes da aula.
- **Hoje, observe** na AT05: ele lê a mensagem antes de levantar a mão? Usa o caderno e os guias?
- **Pergunte** na conversa: "conte uma vez em que você travou na SA3. Onde procurou? O que decidiu?".
- **Poucas anotações sobre um aluno?** Use os registros de decisões que ele escreveu nas AT05 das Aulas 9 a 15 e a questão 4 da Parte C.
- **Pedir ajuda não baixa o nível.** O critério olha o que vem **antes** do pedido.
- **Combinado de adequação** (PEN-07): se o aluno registra falando, e não por escrito, a anotação do docente vale como registro.

Os nomes dos níveis são os das rubricas da SA1 e da SA2.

## 6. A apresentação e a ficha da banca (AT03 e AT04)

| Item | Descrição |
|---|---|
| **O que será avaliado** | A apresentação do produto, como evidência da SA3. Ela ajuda a confirmar CR02 (o aluno lê a tabela), CR04 (explica um método) e CR05 (mostra o repositório). |
| **Como será avaliado** | Em bancas de 4 pessoas, todas ao mesmo tempo. Cada uma apresenta por 5 min, com um turno diferente. O docente circula e ouve ao menos um bloco de cada aluno. |
| **Instrumento** | A ficha da banca, no caderno de quem apresenta, preenchida pelos três colegas; o roteiro da AT03; anotação do docente. |
| **Evidência esperada** | O roteiro preenchido e a ficha: cada aluno sai com o achado que a banca ouviu, uma pergunta e três pontos fortes. |
| **Estratégia de feedback** | Entre pares: três pontos fortes e uma pergunta. O docente comenta o achado, nunca a voz ou o jeito de falar. |
| **Recuperação** | Quem não apresentou, por falta ou por combinado, apresenta ao docente em outro momento. |

**A opinião dos colegas não vira nota.** A ficha é registro da apresentação.

#### O que cada turno mostra

| Turno | O achado | Tipo |
|---|---|---|
| 1 | A P-07 ficou acima de 70 °C nas quatro horas; as outras, nenhuma vez | Problema da **máquina** |
| 2 | A P-03 chegou a 86,0 °C na hora 3, mas a média dela é 67,5 °C: a média esconde o pico | **Pico** |
| 3 | As três prensas passaram do limite na hora 3, e só nela | Problema da **hora**, e não da máquina |
| 4 | A P-09 sobe a cada hora, de 66,5 a 75,0 °C. E a P-07 ficou sem uma leitura | **Tendência** e **dado que falta** |

## 7. Registro da SA3

Preencha com **A** (atende) ou **N** (não atende) nos dicotômicos e com o nível (1 a 4) no CR04 e no CR06. Copie para a folha do portfólio de cada aluno. Não há dados de alunos neste material.

| Aluno | CR01 | CR02 | CR03 | CR04 (nível) | CR05 | CR06 (nível) | Turno da prova (X ou Y) | Casos que falharam | Apresentou? | Recuperação |
|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | |
| | | | | | | | | | | |
| | | | | | | | | | | |

> **Menção ou nota:** a regra de conversão é a do Regimento da unidade (PEN-04, pendente de confirmação). Até lá, o registro fica só nos critérios.

**A folha do portfólio** (`../../Aula_010/Avaliacao/Portfolio_SA3.md`): hoje o docente passa a caneta o CR05 e escreve os níveis do CR04 e do CR06 na última linha. A folha volta para o aluno na Aula 17.

## 8. Recuperação

A LOG-SA3, seção 18, prevê para a recuperação paralela um "plano de estudos com novo conjunto de dados e entregas por etapa, negociado com o aluno". O texto é do nosso plano. A base é a MSEP (p. 157), que pede um plano de estudos negociado com o aluno.

O caso novo é a **estufa de secagem da pintura**. Lá, o problema é o contrário: a leitura **abaixo** de 60 °C é que gera alerta. Copiar o Monitor sem pensar dá errado.

| Critério não atendido | O que o aluno faz | O que ele recebe |
|---|---|---|
| CR01 | Etapa 1: ler as temperaturas com recusa e mostrar o resumo | Só a folha |
| CR02 | Etapas 1 e 2: o resumo e a tabela das zonas | Só a folha |
| CR03 | Etapa 3: ler o arquivo, avisar o defeito e gravar o relatório | `Estufa_PartidaDaEtapa3`, se não vai fazer a Etapa 2 |
| CR04 nos níveis 1 ou 2 | Etapa 4: arrumar um código que funciona, mas ninguém entende | `Estufa_CodigoSujo`, se não vai fazer a Etapa 1 |
| CR05 | Um commit por etapa, README e envio ao GitHub | O `Modelo_README` da Aula 15 |
| CR06 nos níveis 1 ou 2 | O registro de decisões em cada etapa e uma conversa | A folha |

- **Material do aluno:** `Recuperacao_SA3_Estufa.md` e a pasta `Recuperacao_SA3`. Entregue só a quem precisa e só as partes marcadas: a partida da Etapa 3 **contém a resposta da Etapa 2**.
- **Solução:** `../Material_do_Docente/Gabaritos/Gabarito_Aula_016.md`, seção 9.
- **Quando:** as datas são negociadas com o aluno e seguem o Regimento e o calendário da escola (PEN-04). Este material não define data.
- **Registro:** o resultado da recuperação substitui o "não atende" do critério recuperado, com a data anotada.

## 9. AT01 — O jogo da rubrica (gameficação)

| Item | Descrição |
|---|---|
| **O que será avaliado** | LOG-CB11: reconhecer as três regras no código de outra pessoa. |
| **Como será avaliado** | Em equipes de 4. Cada pessoa defende uma carta; a equipe decide o nível. |
| **Instrumento** | O registro da AT01, no caderno. O placar é **só do jogo**: não vira nota nem menção. |
| **Evidência esperada** | O nível de cada carta com a linha que prova. |
| **Estratégia de feedback** | Imediato: "em que linha está isso?". |
| **Recuperação** | Contínua: a AT02 usa a mesma rubrica no código do próprio aluno. |

A AT01 usa a gameficação: jogos com regras e pontuação, com objetivos definidos a partir das capacidades (MSEP p. 123). O docente anota só **quantas equipes** acertaram os quatro níveis. Se forem menos da metade, volte à tabela da rubrica antes da AT02.

## 10. Autoavaliação da SA3 (E5)

Instrumento: `../Atividades/Autoavaliacao_SA3.md` (MSEP p. 129). Individual, no papel, 10 min, depois da correção. Não entra no resultado. O docente compara com o registro e usa as diferenças na devolutiva da Aula 17. Exemplo: o aluno marcou "sei sozinho" na linha com defeito, mas o programa parou no B3.
