# Aula 4 — Critérios e instrumentos de avaliação

**LOG-A004 · LOG-SA1 (entrega) · Status de produção: Aprovado (v0.1, 22/12/2026)**

Fundamentos: funções da avaliação (MSEP p. 125); instrumentos: ficha de observação (MSEP p. 127), prova prática (MSEP p. 128) e autoavaliação (MSEP p. 129); critérios dicotômicos e graduais (MSEP p. 129-133); mediação (MSEP p. 152); menção (MSEP p. 153-157); feedback e recuperação (MSEP p. 157-158); critérios e instrumentos da SA1 (`../../Situacoes_de_Aprendizagem/LOG-SA1.md`, seções 14 e 15).

> Esta é a aula da **avaliação somativa da SA1**, como prevê o plano de ensino aprovado ("Somativa da SA1 (prova prática) e autoavaliação"). **A conversão dos critérios em menção ou nota depende do Regimento da unidade (PEN-04)**: este material não define nota mínima nem peso.

## 1. Onde cada critério da SA1 é avaliado

| Critério | Tipo | Capacidades | Onde é avaliado | Instrumento | Evidência |
|---|---|---|---|---|---|
| LOG-SA1-CR01 | Dicotômico | LOG-CB01 | Fluxograma e pseudocódigo da AT05 da **Aula 2**, na versão revisada com o feedback no início da Aula 3 | Lista de verificação do fluxograma (seção 3) | `LOG\Aula02\AT05_fechamento_fluxograma.drawio` e `AT05_fechamento.txt` |
| LOG-SA1-CR02 | Dicotômico | LOG-CB04 | Os mesmos arquivos da Aula 2 | Lista de verificação do fluxograma (seção 3) | Os mesmos |
| LOG-SA1-CR03 | Dicotômico | LOG-CB05, LOG-CB12 | **Prova prática** da Aula 4 (AT05 ou AT07) | Lista de verificação da prova (seção 2) | `LOG\Aula04\SA1_FechamentoTurno\Program.cs` |
| LOG-SA1-CR04 | Dicotômico | LOG-CB06, LOG-CB09 | Prova prática: execução dos três casos | Lista de verificação da prova (seção 2) | O console de cada caso; a tabela de casos de teste |
| LOG-SA1-CR05 | Dicotômico | LOG-CB13 | Prova prática: o projeto no Visual Studio | Lista de verificação da prova (seção 2) | O projeto na pasta; a Lista de Erros vazia |
| LOG-SA1-CR06 | Gradual | LOG-CS01 | Observação durante as Aulas 1 a 4 | Ficha de observação com a rubrica (seção 4) | Pastas e arquivos de cada aula; cumprimento dos tempos e do prazo |

**Decisão do docente responsável (18/12/2026):** CR01 e CR02 são avaliados nos trabalhos das Aulas 2 e 3, sem tempo de prova na Aula 4.

## 2. Prova prática (AT05, ou AT07 com roteiro)

| Item | Descrição |
|---|---|
| **O que será avaliado** | LOG-CB05 e LOG-CB12 (variáveis, tipos e constante), LOG-CB06 e LOG-CB09 (contas certas nos três casos) e LOG-CB13 (projeto criado, compilado e executado na IDE). |
| **Como será avaliado** | Individual, no computador, durante 80 min da E5. O aluno pode consultar o Material Teórico, os exemplos e os próprios projetos; não pode consultar colegas. Quando o aluno avisa que terminou, o docente vai até o computador, abre o projeto e executa os três casos com ele, marcando a lista abaixo. Os projetos que não forem conferidos na aula são recolhidos na E6 e conferidos depois, com o mesmo procedimento. |
| **Instrumento** | Prova prática com lista de verificação (escala de cotejo: atende / não atende), MSEP p. 128-133. |
| **Evidência esperada** | Projeto `LOG\Aula04\SA1_FechamentoTurno`; tabela de casos de teste preenchida pelo aluno. |
| **Estratégia de feedback** | Na hora, ao conferir: para cada "não atende", uma pergunta, sem dar a resposta ("O caso 2 conferiu e o caso 1 não. O que o caso 1 tem que o caso 2 não tem?"). Coletivo na E6, com a solução executada no projetor. Individual e escrito na Aula 5, com a lista preenchida. |
| **Recuperação** | Paralela, para quem não atender algum critério dicotômico: novo caso com os mesmos critérios (fechamento do turno do setor de embalagem), com roteiro de estudo e atendimento individual (seção 6; MSEP p. 157-158). |

**Procedimento de conferência** (cerca de 3 min por aluno):

1. Abra a pasta `LOG\Aula04` e confira se existe `SA1_FechamentoTurno` (CR05).
2. Abra o projeto: a Lista de Erros deve estar vazia. Compile e execute (CR05).
3. Leia as declarações no `Program.cs` (CR03).
4. Execute os três casos, digitando as entradas da tabela, e compare os 12 valores (CR04).
5. Marque a lista. Anote se o aluno usou o roteiro da AT07 e se recebeu ajuda.

### Lista de verificação da prova

| Critério | Atende quando... | Atende | Não atende |
|---|---|---|---|
| CR03 | Peças produzidas, peças refugadas e peças boas são `int`; percentual de refugo, horas efetivas, produção por hora e atingimento da meta são `double`; a meta por hora está declarada com `const`. | | |
| CR04 — caso 1 | Mostra 873; 3,0 %; 120,4 peças/h; 90,9 %. | | |
| CR04 — caso 2 | Mostra 950; 5,0 %; 118,8 peças/h; 99,0 %. | | |
| CR04 — caso 3 | Mostra 369; 10,0 %; 92,2 (ou 92,3 ou 92,25) peças/h; 38,4 %. | | |
| CR05 | O projeto está em `LOG\Aula04`, compila sem erros (Lista de Erros vazia) e executa. | | |

CR04 só é **atende** quando os três casos conferem.

**Como interpretar os casos de dúvida** (aprovado com a v0.1 em 22/12/2026):

- **Minutos de parada** podem ser `int` (minutos inteiros, como na ficha) ou `double`: os dois atendem CR03. As **horas efetivas** precisam ser `double`.
- **A duração do turno** como constante é pedida no enunciado, mas o CR03 exige só a **meta por hora** como constante. A falta da constante da duração vira observação, não "não atende".
- **Casas decimais na tela.** CR04 confere os **valores**. Se o aluno mostrou 120,41379310344827 em vez de 120,4, o valor coincide: atende, com observação sobre o `:F1`.
- **Textos da tela** diferentes dos pedidos (por exemplo, "Peças boas = 873") não fazem o critério falhar.
- **Valor certo com conta "na mão" no código** (por exemplo, `double horasEfetivas = 7.25;`) não atende CR04: o programa precisa calcular a partir do que foi digitado. Os três casos revelam isso.

> Código de referência, saídas reais dos três casos e erros típicos: `../Material_do_Docente/Gabaritos/Gabarito_Aula_004.md`, seção 5 (só para o docente).

## 3. Lista de verificação do fluxograma (CR01 e CR02)

Aplicada aos arquivos da AT05 da Aula 2, na versão revisada no início da Aula 3. Usa os critérios C1 a C4 da Aula 2 (`../../Aula_002/Avaliacao/Criterios_e_Instrumentos_Aula_002.md`), já conhecidos dos alunos.

| Critério da SA1 | Critérios da Aula 2 que o compõem | Atende quando... | Atende | Não atende |
|---|---|---|---|---|
| CR01 | C3 e C4 | As leituras vêm antes das contas, cada conta vem antes de mostrar o seu resultado, e o pseudocódigo tem os mesmos passos e a mesma ordem do fluxograma. | | |
| CR02 | C1 e C2 | Oval para Início e Fim, paralelogramo para ler e mostrar, retângulo para calcular; todas as formas ligadas por setas de Início a Fim, sem forma solta. | | |

## 4. Autogestão: ficha de observação (CR06)

**LOG-CS01 — Demonstrar autogestão** (PC p. 30). Critério gradual LOG-SA1-CR06: "Autogestão: organiza as etapas da SA e cumpre o prazo de entrega (rubrica de 4 níveis)."

Evidências reunidas nas quatro aulas: os arquivos de cada aula na pasta combinada (`LOG\Aula01` a `LOG\Aula04`), com os nomes pedidos; a revisão do trabalho com o feedback antes de seguir; o cumprimento dos tempos; a entrega da prova dentro dos 80 min.

| Nível | Descrição observável |
|---|---|
| 4 — Plenamente desenvolvida | Organiza os arquivos na pasta combinada sem lembrete, planeja as etapas da atividade, cumpre todos os tempos e prazos, e procura ajuda ou recursos sozinho quando trava. |
| 3 — Desenvolvida | Organiza os arquivos e cumpre os prazos, com lembretes ocasionais; pede ajuda quando trava. |
| 2 — Em desenvolvimento | Precisa de lembretes frequentes para organizar arquivos e cumprir tempos; entrega com atraso ou incompleto. |
| 1 — Não desenvolvida | Não organiza os arquivos nem cumpre os tempos, mesmo com lembretes; não entrega. |

(Rubrica da SA1, a mesma do Guia do docente da Aula 2, seção 7.)

## 5. Registro da SA1

Preencha com **A** (atende) ou **N** (não atende) nos dicotômicos e com o nível (1 a 4) no CR06. Os nomes são preenchidos na escola; não há dados de alunos neste material.

| Aluno | CR01 | CR02 | CR03 | CR04 | CR05 | CR06 (nível) | Prova com AT05 ou AT07 | Precisa de recuperação? |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |
| | | | | | | | | |
| | | | | | | | | |

> **Menção ou nota:** a regra de conversão dos critérios em resultado da UC é a do Regimento da unidade (PEN-04, pendente de confirmação). Até lá, o registro fica só nos critérios.

## 6. Recuperação paralela

Conforme a SA1 (seção 18) e o MSEP (p. 157-158): "novo caso com os mesmos critérios (fechamento do turno do setor de embalagem), com roteiro de estudo e atendimento individual".

- **Para quem:** alunos com "não atende" em CR03, CR04 ou CR05 na prova. Para CR01 ou CR02, o aluno refaz o fluxograma ou o pseudocódigo da Aula 2 com o feedback, e o docente aplica de novo a lista da seção 3.
- **Material do aluno:** `Recuperacao_SA1_Embalagem.md` (nesta pasta). O docente entrega só a quem precisa.
- **Solução:** `../Material_do_Docente/Gabaritos/Codigo/Recuperacao_Embalagem` e Gabarito, seção 7.
- **Quando:** a data e a forma (horário de atendimento, aula de reforço) seguem o Regimento da unidade e o calendário da escola (PEN-04). Este material não define data.
- **Registro:** o resultado da recuperação substitui o "não atende" do critério recuperado, com a data anotada.

## 7. Autoavaliação da SA1 (E6)

Instrumento: `../Atividades/Autoavaliacao_SA1.md` (MSEP p. 129). Cada aluno preenche no papel, em 10 min, depois da correção coletiva. Não entra no resultado da SA1: o docente compara com a lista de verificação e usa as diferenças no feedback individual da Aula 5 (por exemplo, o aluno marcou "sei fazer sozinho" na divisão com `.0`, mas o caso 1 não conferiu).

## 8. Observação das atividades de ensino (AT01 a AT04)

Formativa, sem registro individual. Durante a E2 a E4, o docente anota só **quantos** alunos:

- acertaram pelo menos 8 dos 10 itens da AT01;
- explicaram por que a primeira versão da AT02 deu 0;
- terminaram a AT03 com os dois casos conferindo;
- encontraram os dois erros da AT04.

Se menos da metade da turma terminou a AT03, o docente indica a AT07 (roteiro) aos alunos que ainda não leem números sozinhos, antes de começar a prova.
