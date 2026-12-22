# Aula 5 — Critérios e instrumentos de avaliação

**LOG-A005 · LOG-SA2 (início) · Status de produção: Aprovado (v0.1, 22/12/2026)**

Fundamentos: funções da avaliação (MSEP p. 125); instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129); critérios dicotômicos e graduais (MSEP p. 129-133); mediação (MSEP p. 152); feedback e recuperação (MSEP p. 157-158); critérios e instrumentos da SA2 (`../../Situacoes_de_Aprendizagem/LOG-SA2.md`, seções 14 e 15).

> Esta aula tem avaliação **formativa** (plano de ensino aprovado, linha LOG-A005: "Formativa (git log)"). Nenhum critério da SA2 recebe registro de "atende" ou "não atende" hoje. O resultado da SA2 é registrado na Aula 8. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA2 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 5) | Avaliação |
|---|---|---|---|---|
| LOG-SA2-CR01 | Dicotômico | LOG-CB02, LOG-CB08 | AT05: as leituras no papel, inclusive os valores-limite | Aula 8 (bateria de casos) |
| LOG-SA2-CR02 | Dicotômico | LOG-CB07 | AT05: o "ou" da regra (qualquer sensor aciona a faixa) | Aula 8 |
| LOG-SA2-CR03 | Dicotômico | LOG-CB04 | — | Aulas 6 e 8 (fluxograma) |
| LOG-SA2-CR04 | Dicotômico | LOG-CB13 | — | Aula 7 (depurador) e Aula 8 |
| LOG-SA2-CR05 | Dicotômico | LOG-CB14 | AT03: o repositório da SA1, com 3 commits | Aula 8: "pelo menos quatro commits cujas mensagens descrevem a mudança feita" |
| LOG-SA2-CR06 | Gradual | LOG-CS02 | AT05: primeira observação, sem nível | Aulas 6 a 8 (ficha de observação) |

## 2. Lista de verificação do repositório (AT03, formativa)

| Item | Descrição |
|---|---|
| **O que será avaliado** | LOG-CB14: repositório local criado na pasta certa, com commits do aluno e mensagens que descrevem a mudança. É a preparação do LOG-SA2-CR05. |
| **Como será avaliado** | Durante a E4, quando o aluno chama, o docente confere no Terminal do aluno (cerca de 2 min por aluno). Quem não for conferido na aula é conferido no início da Aula 6, no mesmo repositório. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133, sem registro de resultado na SA2. |
| **Evidência esperada** | As saídas do `git log`, do `git status` e do `git ls-files` no repositório `LOG\Aula04\SA1_FechamentoTurno`. |
| **Estratégia de feedback** | Na hora, uma pergunta para cada item que falta, sem dar a resposta ("O `git status` mostra um arquivo em vermelho. O que falta para ele entrar no histórico?"). Coletivo na E6. |
| **Recuperação** | Contínua: quem não terminar faz com o roteiro da AT07 no início da Aula 6 (os primeiros commits da SA2 dependem deste repositório). |

**Procedimento de conferência.** No Terminal do aluno, na pasta da solução:

1. `git log` — confira o autor (`Author`) e as mensagens (itens R2 e R4).
2. `git log --oneline` — conte os commits (R3).
3. `git status` — deve terminar em `nothing to commit, working tree clean` (R5).
4. `git ls-files` — lista os arquivos do repositório. Devem ser 4: `.gitignore`, `SA1_FechamentoTurno.slnx`, `SA1_FechamentoTurno/Program.cs` e `SA1_FechamentoTurno/SA1_FechamentoTurno.csproj` (R1 e R6).

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| R1 | O repositório está na pasta **da solução** (a que tem o `.slnx`): o `git ls-files` mostra o `.slnx` e o caminho `SA1_FechamentoTurno/Program.cs`. | | |
| R2 | O autor dos commits é o próprio aluno (nome e e-mail configurados neste repositório). | | |
| R3 | O histórico tem pelo menos 3 commits. | | |
| R4 | Todas as mensagens descrevem a mudança feita (verbo + o que mudou). Mensagens como "asdf", "mudanças" ou "teste" não atendem. | | |
| R5 | O `git status` mostra `working tree clean`. | | |
| R6 | Não há `bin`, `obj` nem `.vs` no repositório (o `git ls-files` não mostra essas pastas), e o `.gitignore` está gravado. | | |

**Casos de dúvida** (aprovados com a v0.1 em 22/12/2026):

- **Mensagens diferentes das sugeridas** atendem R4 se descrevem a mudança ("Coloca o meu nome no topo do código" atende; "melhoria 1" não).
- **Mais de 3 commits** atendem R3. Um commit extra com mensagem ruim faz R4 ficar "ainda não": é a hora de conversar sobre a mensagem.
- **O aluno usou `--global`** no `git config`: R2 atende se o autor é ele, mas oriente a desfazer no fim da aula (`git config --global --unset user.name` e `git config --global --unset user.email`), porque o próximo aluno do computador gravaria com o nome dele.
- **O repositório está na pasta do projeto** (a de dentro, sem o `.slnx`): R1 "ainda não". O aluno chama o docente: a correção (apagar a pasta `.git` errada e refazer na pasta certa) é feita **com** o docente.

## 3. AT05 — Conferência da tabela das faixas (formativa)

| Item | Descrição |
|---|---|
| **O que será avaliado** | LOG-CB02 (a decisão aplicada às leituras, na ordem certa) e LOG-CB12 (a escolha dos tipos). |
| **Como será avaliado** | Em dupla, no papel. Correção coletiva na E6: cada dupla confere a própria ficha enquanto o docente mostra a tabela no projetor e pergunta, nas leituras-limite, "por quê?". |
| **Instrumento** | A própria ficha da AT05, recolhida no fim da aula. O docente anota **quantas** duplas acertaram pelo menos 9 das 10 leituras e **quais** leituras tiveram mais erros. |
| **Evidência esperada** | A ficha preenchida, com o nome da dupla. |
| **Estratégia de feedback** | Coletivo na E6 e no início da Aula 6, que começa pelas leituras com mais erros. |
| **Recuperação** | Contínua: as leituras com mais erros viram os primeiros casos da tabela-verdade da Aula 6. |

## 4. Pensamento analítico (LOG-CS02): primeira observação

**LOG-CS02 — Demonstrar pensamento analítico** (PC p. 30). Critério gradual LOG-SA2-CR06: "Pensamento analítico: decompõe a regra em condições e justifica a ordem dos testes (rubrica de 4 níveis)."

**Decisão aprovada com a v0.1 em 22/12/2026:** na Aula 5, o docente só **anota o que observa** nas Partes C e D da AT05, **sem atribuir nível**. O nível é atribuído na Aula 8, com as evidências das Aulas 6 a 8. O motivo: hoje a dupla trabalha no papel, ainda sem as decisões em C#, e a rubrica pede a justificativa da ordem dos testes no programa.

| O que observar na AT05 | Anotação (dupla) |
|---|---|
| Separa a regra em duas perguntas (CRÍTICO e ATENÇÃO), cada uma com as duas leituras e o "ou" | |
| Começa pela faixa CRÍTICO e explica o porquê com uma leitura da tabela | |
| Trata os valores-limite (70; 85; 7; 11) como "maior ou igual" | |

## 5. Autoavaliação: o semáforo da aula (E6)

Instrumento: a última página do caderno de atividades (MSEP p. 129). Cada aluno marca, em 3 min, verde, amarelo ou vermelho para cinco frases. Não entra no resultado da SA2. O docente recolhe, conta os vermelhos de cada frase e começa a Aula 6 pela frase com mais vermelhos.

## 6. Devolutiva da SA1 (E1)

Na Aula 4, foi combinado que a lista de verificação da prova e a autoavaliação da SA1 voltariam com um comentário individual na Aula 5 (Critérios da Aula 4, seções 2 e 7).

- Cada aluno recebe a **lista de verificação** da prova preenchida e a **autoavaliação** com um comentário escrito do docente (uma frase sobre um ponto forte e uma sobre o que rever).
- O comentário compara o que o aluno marcou na autoavaliação com o que apareceu na prova.
- **Recuperação da SA1:** os alunos com "não atende" em algum critério recebem a folha `../../Aula_004/Avaliacao/Recuperacao_SA1_Embalagem.md`. A data e a forma seguem o Regimento e o calendário da escola (PEN-04); este material não define data.

## 7. Observação das atividades de ensino (AT01, AT02, AT04, AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- acertaram pelo menos 8 dos 10 itens da AT01;
- chegaram aos 3 commits da AT02 com o próprio nome no `git log`;
- encontraram as duas mensagens ruins e gravaram só o `Program.cs` na AT04;
- fizeram a AT06.

Se menos da metade da turma chegar aos 3 commits da AT02 no tempo, o docente indica a AT07 (roteiro) na E4 a quem travou.

## 8. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | AT03: R1 a R6 (quantos "sim") | Conferido na Aula 5 ou 6? | Usou a AT07? | Recebeu a recuperação da SA1? |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |
