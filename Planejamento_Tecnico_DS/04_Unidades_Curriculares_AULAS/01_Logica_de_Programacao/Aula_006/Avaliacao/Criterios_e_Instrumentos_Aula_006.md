# Aula 6 — Critérios e instrumentos de avaliação

**LOG-A006 · LOG-SA2 (etapas 2 a 4) · Status de produção: Aguardando validação (v0.1, 22/12/2026)**

Fundamentos:

- funções da avaliação (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- mediação (MSEP p. 152);
- feedback e recuperação (MSEP p. 157-158);
- critérios e instrumentos da SA2 (`../../Situacoes_de_Aprendizagem/LOG-SA2.md`, seções 14 e 15).

> Esta aula tem avaliação **formativa**. O plano de ensino aprovado traz, na linha LOG-A006, a evidência "Fluxograma com decisões" e a avaliação "Formativa". Nenhum critério da SA2 recebe registro de "atende" ou "não atende" hoje. O resultado da SA2 é registrado na Aula 8. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA2 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 6) | Avaliação |
|---|---|---|---|---|
| LOG-SA2-CR01 | Dicotômico | LOG-CB02, LOG-CB08 | AT05, Parte C: a faixa CRÍTICO nos valores-limite 85 °C e 11 mm/s | Aula 8 (bateria de casos, com as três faixas) |
| LOG-SA2-CR02 | Dicotômico | LOG-CB07 | AT05, Partes A e C: o `\|\|` na faixa CRÍTICO | Aula 8 |
| LOG-SA2-CR03 | Dicotômico | LOG-CB04 | AT05, Parte B: o fluxograma com o losango e as saídas rotuladas | Aula 8 (o fluxograma final, com as três faixas) |
| LOG-SA2-CR04 | Dicotômico | LOG-CB13 | — | Aula 7 (depurador) e Aula 8 |
| LOG-SA2-CR05 | Dicotômico | LOG-CB14 | AT05: o repositório chega a 5 commits | Aula 8: "pelo menos quatro commits cujas mensagens descrevem a mudança feita" |
| LOG-SA2-CR06 | Gradual | LOG-CS02 | AT04 e AT05, Parte A: segunda observação, sem nível | Aula 8 (rubrica de 4 níveis) |

**Por que nada é registrado hoje.** Na Aula 6, o programa tem só a faixa CRÍTICO. A ATENÇÃO, a ordem dos testes e a recusa de leituras inválidas entram na Aula 7 (recorte aprovado em 22/12/2026). Por isso, CR01 a CR03 só podem ser julgados na Aula 8, com o programa completo. O que se confere hoje é a **preparação** de cada critério.

## 2. Lista S1 a S6 da AT05 (formativa)

| Item | Descrição |
|---|---|
| **O que será avaliado** | A preparação de LOG-SA2-CR02 (LOG-CB07), CR03 (LOG-CB04) e CR05 (LOG-CB14) e o primeiro `if/else` da SA2 (LOG-CB08). |
| **Como será avaliado** | Durante a E5, quando o aluno chama, o docente confere no computador do aluno (cerca de 2 min). Na E6, a correção coletiva da Parte A e a conferência do `git log --oneline` de quem ainda não foi visto. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133, sem registro de resultado na SA2. |
| **Evidência esperada** | A ficha da Parte A; o arquivo `SA2_Fluxograma_P07.drawio` aberto; o programa executando a leitura 5 e a leitura 7; as saídas do `git log --oneline` e do `git status`. |
| **Estratégia de feedback** | Na hora, uma pergunta por item que falta, sem dar a resposta. Exemplos: "Com 85,0 e 2,0, o que a regra diz? E o seu programa?"; "Qual seta sai do losango quando a resposta é sim?". Coletivo na E6. |
| **Recuperação** | Contínua: a AT07 (roteiro com telas) para quem travou; o que faltar é terminado no início da Aula 7, antes do `else if`. |

**Procedimento de conferência.** No computador do aluno:

1. **Ficha da Parte A.** Confira as 4 linhas da tabela-verdade (S1).
2. **draw.io.** Abra `SA2_Fluxograma_P07.drawio`. Confira o losango e as setas Sim e Não (S2).
3. **Visual Studio.** Execute a leitura 5 (85,0 e 2,0) e a leitura 7 (72,0 e 11,0), digitando com vírgula. As duas devem dar CRÍTICO (S5).
4. **Terminal**, na pasta da solução:
    - `git log --oneline`: conte 5 commits e leia as mensagens (S3 e S6);
    - `git status`: deve mostrar `working tree clean` (S6);
    - `git ls-files`: deve mostrar `SA2_Fluxograma_P07.drawio`, `SA2_AlertaP07/Program.cs` e `SA2_AlertaP07/SA2_AlertaP07.csproj`, além dos 4 arquivos da SA1 (S3 e S4).

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| S1 | A tabela-verdade tem as 4 linhas certas (V, V, V, F na coluna "A OU B") e uma leitura certa em cada linha. | | |
| S2 | O fluxograma tem o losango com a pergunta da faixa CRÍTICO, as duas saídas rotuladas **Sim** e **Não** e a mesma ordem do código (cabeçalho, leituras, decisão, mensagens, Fim). | | |
| S3 | O `SA2_Fluxograma_P07.drawio` está na pasta da solução e entrou num commit próprio. | | |
| S4 | O projeto `SA2_AlertaP07` aparece no Gerenciador de Soluções, junto com o da SA1, e compila sem erros. | | |
| S5 | O `if/else` usa `\|\|` e `>=` e dá CRÍTICO nas leituras 5 e 7 e NÃO CRÍTICO na leitura 4 (84,9 e 6,5). | | |
| S6 | O `git log --oneline` mostra 5 commits com mensagens que descrevem a mudança, e o `git status` mostra `working tree clean`. | | |

**Casos de dúvida** (proposta da v0.1, para validação):

- **Mensagens diferentes das sugeridas** atendem S6 se descrevem a mudança. Mesmo critério da Aula 5, item R4.
- **Um commit só para o fluxograma e o código juntos:** S3 "ainda não". O histórico fica com 4 commits, o que ainda cumpre o CR05 na Aula 8. Mas a SA2 pede "um commit por etapa" (LOG-SA2, seção 10). Converse com o aluno e não desfaça o commit.
- **`if` com `>` em vez de `>=`:** S5 "ainda não". A leitura 5 (85,0) dá NÃO CRÍTICO. Peça ao aluno que execute a leitura 5 e compare com a regra. Não aponte a linha.
- **`if` com `&&`:** S5 "ainda não". As leituras 5 e 7 dão NÃO CRÍTICO. Peça a tabela da Parte A e pergunte qual linha a leitura 5 ocupa.
- **Programa certo, mas o aluno digitou `85.0` com ponto:** S5 atende; o erro foi de digitação (Material Teórico, seção 10). Mostre a diferença executando com vírgula.
- **Fluxograma salvo fora da pasta da solução:** S3 "ainda não". O aluno move o arquivo pelo Explorador de Arquivos e refaz o `git add` e o `git commit`.
- **O aluno criou o projeto SA2 fora da pasta da solução** (por exemplo, em `LOG\Aula06`): S4 "ainda não". Faça a correção **com** o aluno: apague a pasta errada, volte à pasta da solução e refaça os passos 2 a 8 da Parte C.

## 3. AT01 — O jogo verdadeiro ou falso (gameficação)

A AT01 usa a gameficação: jogos com regras e pontuação, inclusive os de cartas, com objetivos definidos a partir das capacidades a desenvolver (MSEP p. 123).

| Item | Descrição |
|---|---|
| **O que será avaliado** | LOG-CB07: o resultado de condições com operadores relacionais e lógicos e a escolha entre E e OU. |
| **Como será avaliado** | Em equipe, por rodadas. A cada rodada, o docente pede a uma equipe que explique a resposta. |
| **Instrumento** | O placar do quadro e a tabela de respostas da equipe (caderno, AT01). O placar é **só do jogo**: não vira nota nem menção. |
| **Evidência esperada** | As respostas da equipe e as explicações dadas na conferência de cada rodada. |
| **Estratégia de feedback** | Imediato, depois de cada rodada: o docente mostra a resposta no slide e a linha da tabela-verdade que a explica. |
| **Recuperação** | Contínua: as rodadas com mais erros são retomadas na AT02, quando o aluno escreve a condição no código. |

O docente anota só **quais rodadas** tiveram mais equipes erradas. Elas indicam o que retomar na E3.

## 4. Pensamento analítico (LOG-CS02): segunda observação

**LOG-CS02 — Demonstrar pensamento analítico** (PC p. 30). Critério gradual LOG-SA2-CR06: "Pensamento analítico: decompõe a regra em condições e justifica a ordem dos testes (rubrica de 4 níveis)."

Como na Aula 5, o docente só **anota o que observa**, sem atribuir nível. O nível é atribuído na Aula 8 (decisão aprovada com a Aula 5, em 22/12/2026). Hoje há uma decisão só: a ordem dos testes entre CRÍTICO e ATENÇÃO aparece na Aula 7.

| O que observar | Onde | Anotação (aluno ou dupla) |
|---|---|---|
| Separa a regra da faixa CRÍTICO em duas condições (A e B) e escolhe o operador pela regra ("basta um sensor") | AT05, Parte A, item 1 | |
| Justifica com uma leitura por que o `&&` seria ruim para a prensa | AT05, Parte A, item 3 | |
| Usa os casos de teste para chegar ao erro, sem tentar ao acaso | AT04 (dupla) | |

## 5. Autoavaliação: o semáforo da aula (E6)

Instrumento: a página "Semáforo da aula" do caderno de atividades (MSEP p. 129).

- Cada aluno marca, em 3 min, verde, amarelo ou vermelho para cinco frases.
- O semáforo não entra no resultado da SA2.
- O docente recolhe e conta os vermelhos de cada frase. A Aula 7 começa pela frase com mais vermelhos.

## 6. Devolutiva da Aula 5 (E1)

Na Aula 5, foram combinados três retornos para o início da Aula 6 (Critérios da Aula 5, seções 2, 3 e 5):

- **Ficha da AT05 da Aula 5** (a tabela das faixas):
    - o docente devolve as fichas recolhidas e mostra as leituras com mais erros;
    - essas leituras aparecem de novo na tabela-verdade de hoje (AT05, Parte A).
- **Semáforo da Aula 5:**
    - o docente começa pela frase com mais vermelhos;
    - se ela for sobre o Git, ele repete no projetor o ciclo `status` → `add` → `commit` → `log` (1 min).
- **Repositórios não conferidos na Aula 5:**
    - o docente confere a lista R1 a R6 de quem faltou ou não terminou;
    - quem estiver sem os 3 commits faz a AT07 da Aula 5 no começo da E5, antes da Parte B da AT05 de hoje;
    - os commits da SA2 dependem desse repositório.

## 7. Observação das atividades de ensino (AT02, AT03, AT04, AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- chegaram ao passo 3 da AT02 com os 5 casos certos;
- entregaram o fluxograma da AT03 com a lista F1 a F4 atendida;
- encontraram os dois erros da AT04 (o `&&` e o `>`);
- fizeram a AT06.

Se menos da metade da turma terminar a AT03 no tempo, o docente mostra a solução no projetor no fim da E4. Ela é o modelo do fluxograma da AT05, Parte B.

## 8. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | AT05: S1 a S6 (quantos "sim") | Repositório com 5 commits? | Usou a AT07? | Anotação LOG-CS02 |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |
