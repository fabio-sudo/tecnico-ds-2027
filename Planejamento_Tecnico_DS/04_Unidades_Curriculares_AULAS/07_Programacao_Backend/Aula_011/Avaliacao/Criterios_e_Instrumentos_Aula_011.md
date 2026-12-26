# Aula 11 — Critérios e instrumentos de avaliação

**BE-A011 · BE-SA2 (Etapa 5) · Status de produção: Aguardando validação (v0.1, 26/12/2026)**

Fundamentos:

- situação-problema (MSEP p. 116);
- gameficação (MSEP p. 123);
- funções da avaliação: diagnóstica e formativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- diagnóstico e mediação na prática docente (MSEP p. 152);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA2 (`../../Situacoes_de_Aprendizagem/BE-SA2.md`, seções 14 a 18).

> A avaliação desta aula é **formativa**, como está na linha BE-A011 do plano de ensino aprovado. Nenhum critério da SA2 é fechado hoje. O resultado de cada um é registrado na Aula 12. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA2 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 11) | Quando é avaliado |
|---|---|---|---|---|
| BE-SA2-CR01 | Dicotômico | BE-CT01 | Não é verificado: nenhum equipamento novo entrou na oficina | Entrega (Aula 12) |
| BE-SA2-CR02 | Dicotômico | BE-CT01 | **Primeira verificação, formativa:** as ordens voltam iguais, e o arquivo com erro não derruba o programa | Entrega (Aula 12) |
| BE-SA2-CR03 | Dicotômico | BE-CT02 | Não é verificado: o diagrama recebe as duas classes novas na Aula 12 | Entrega (Aula 12) |
| BE-SA2-CR04 | Gradual | BE-CT03 | **Terceira verificação, formativa:** uma classe só cuida do arquivo; o cadastro das ordens saiu do `Program.cs` | Nível na Aula 12 |
| BE-SA2-CR05 | Gradual | BE-CS03 | **Quinta observação, sem nível:** a dupla diante do erro | Nível na Aula 12 |

Os textos oficiais da SA2:

- **BE-SA2-CR02:** "As ordens gravadas em JSON voltam iguais quando o programa é aberto de novo, e o arquivo com erro não derruba o programa."
- **BE-SA2-CR04:** "Código limpo: sem repetição, sem sequência de if por tipo e com nomes que explicam (rubrica de 4 níveis)."

BE-CS03 não está na linha desta aula. Anote só se algo chamar a atenção.

**Hoje é a última aula antes da entrega.** Um "ainda não" no CR02 é avisado hoje, com o que falta escrito, para a dupla chegar à Aula 12 sabendo o que fazer.

## 2. O começo da aula (E1, 3 min)

- **O semáforo da Aula 10.** Conte os vermelhos das frases 1 a 3 e comece pela frase que mais teve. Uma pergunta para a turma e uma resposta curta bastam:

| Frase com mais vermelhos | A pergunta de 2 minutos |
|---|---|
| 1. Escolher o gesto | "Quantas músicas tem **cada** artista na playlist? Que gesto é esse?" |
| 2. A consulta com a seta | "Quais jogos custam menos de 50 reais? O que vem antes da seta? E depois?" |
| 3. Copiar só o que interessa | "O mural guardou nome e gols. Em que arquivo está essa classe?" |

- **V1 a V8 da Aula 10** de quem não foi visto: confira durante a preparação da AT05.
- **O que ficou para hoje.** Anote as duplas que pararam no cartão 3. A oficina delas funciona para a aula de hoje.

## 3. AT01 — Devolutiva da BE-NP1b

A atividade não presencial foi entregue na Aula 9 e termina hoje.

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT01: herança e polimorfismo num projeto próprio; a explicação do que é comum e do que é próprio. |
| **Como será avaliado** | Outra pessoa lê o projeto em silêncio e conta o que entendeu. Depois, o autor marca N1 a N6. O docente circula e olha N4 e N5. |
| **Instrumento** | A lista N1 a N6 do roteiro da BE-NP1b. **Formativa, sem nota.** |
| **Evidência esperada** | O projeto, a explicação e a lista marcada, com uma data para cada "ainda não". |
| **Estratégia de feedback** | A leitura é a devolutiva. O docente faz uma pergunta para cada N4 ou N5 que falta. |
| **Recuperação** | O item que faltou, até a data que o aluno escreveu. Apoio: Aulas 7 e 8, Material Teórico. |

| Item | Atende quando... |
|---|---|
| N1 | Há três tipos escolhidos pelo aluno, sem copiar os da aula nem o Skatista. |
| N2 | Cada tipo herda de `Personagem` e passa o nome para a base. |
| N3 | Cada tipo tem um dado só dele, e esse dado aparece na resposta do `Agir`. |
| N4 | Nenhum `if` pergunta o tipo; a classe `Personagem` e os dois `foreach` não mudaram. |
| N5 | A explicação diz o que é comum e o que é próprio, com as palavras do aluno. |
| N6 | O projeto executa e foi entregue pelo meio combinado. |

**Casos de dúvida:**

- **Quem leu não entendeu, mas o projeto está certo:** N1 a N4 atendem. O problema é do N5. Peça para reescrever duas frases.
- **O colega fez uma crítica dura:** volte ao código. "Em que linha você viu isso?"
- **O aluno não entregou:** ele participa da leitura e combina a data. Fica sem N1 a N6 até lá. As 5 horas não presenciais dependem da entrega e da regra da escola (PEN-09).
- **O projeto parece copiado da internet ou feito por uma ferramenta:** pergunte sobre uma linha. Quem escreveu explica. O que vale é a explicação.

## 4. AT02 — O fiscal de JSON

A gameficação precisa de um objetivo de aprendizagem claro (MSEP p. 123). Aqui o objetivo é um só: reconhecer as regras do JSON.

| Item | Descrição |
|---|---|
| **O que será avaliado** | Ler um JSON e dizer que regra foi quebrada (conhecimentos 2.3.1 e 2.3.2). |
| **Como será avaliado** | Em dupla, no papel, em 8 min. O programa fiscal confere. |
| **Instrumento** | A tabela da AT02, no caderno. **Os pontos são só do jogo** e não entram no registro. |
| **Evidência esperada** | A linha e a regra de cada defeito; os quatro arquivos consertados. |
| **Estratégia de feedback** | Imediato: a tela do fiscal. Depois, o arquivo que mais enganou. |
| **Recuperação** | Contínua: a vírgula esquecida volta na AT04 e na AT05. |

Se mais da metade da turma errar o arquivo E (vírgula sobrando), escreva no quadro um objeto de três linhas e peça para alguém pôr as vírgulas. São duas, e não três.

## 5. Lista V1 a V8 da AT05

| Item | Descrição |
|---|---|
| **O que será avaliado** | Guardar e recuperar os objetos (BE-CT01) e o código organizado (BE-CT03), em dupla. |
| **Como será avaliado** | Durante a E5, quando a dupla chama, o docente confere no computador dela (cerca de 4 min por dupla). **As duas pessoas respondem.** Quem não foi visto é conferido no início da Aula 12. |
| **Instrumento** | A lista de verificação (escala de cotejo), MSEP p. 129-133. |
| **Evidência esperada** | O sistema que guarda e recupera as ordens: o `ordens.json`, o código e o `git log`. |
| **Estratégia de feedback** | Na hora, uma pergunta por item que falta, sem dar a resposta. |
| **Recuperação** | Contínua: a AT07 (código para completar) e o projeto da AT04, para refazer o passo no jogo. O que faltar tem tempo na Aula 12, antes da entrega. |

**Procedimento de conferência.**

1. **Abra o `ordens.json`** (V1): dez ordens? Acentos? O status está escrito com palavra?
2. **Peça para a dupla mudar um tempo no arquivo e executar** (V2): a tela muda?
3. **Compare com a tela guardada no Bloco de Notas** (V3).
4. **Digite 108 e feche. Abra de novo** (V4): 270 min no cartão X, 285 no Y.
5. **Digite 105** (V5): "quem escreveu essa frase?".
6. **Apague a vírgula do 104 e execute** (V6): "onde estão as ordens?". Depois, a dupla conserta.
7. **Procure `File` no `Program.cs`** (V7), com Ctrl+F. Pergunte a quem **não** digitou: "por que existe a ficha?".
8. **No Terminal** (V8): `git log --oneline` e `git shortlog -sn HEAD`.

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| V1 | O `ordens.json` tem as dez ordens, um dado por linha e os acentos certos. | | |
| V2 | O `Program.cs` não cria mais as ordens uma a uma: elas vêm do arquivo. | | |
| V3 | T1: a tela é a mesma de antes, e mudou só a última linha. | | |
| V4 | T2: a ordem 108 continua concluída depois de fechar e abrir. | | |
| V5 | T3: a ordem 105 é recusada, e o programa não cai. | | |
| V6 | T4: o arquivo com erro vira um aviso com a linha, e a cópia fica guardada. | | |
| V7 | Só a classe `ArquivoDeOrdens` lê e grava: não há `File` nem `JsonSerializer` no `Program.cs`. | | |
| V8 | O histórico mostra os quatro commits de hoje, com commits das **duas** pessoas. | | |

V1 a V6 são a primeira verificação do BE-SA2-CR02: V1 a V4 mostram que as ordens voltam iguais; V6, que o arquivo com erro não derruba o programa. V2 e V7 são a terceira verificação do BE-SA2-CR04. V8 ajuda a observação do CR05.

**Casos de dúvida** (propostas da v0.1, aguardando validação):

- **O arquivo tem mais ou menos de dez ordens:** a dupla já fez outros testes. Pergunte o que aconteceu. Se ela sabe explicar, V1 atende.
- **O status está como `2`, e não `"Concluida"`:** V1 "ainda não". Faltou o `formato` no `Serialize`. "Quem lê esse arquivo entende o 2?"
- **O programa não cai, mas o `ordens.json` ficou vazio e não há cópia:** V6 "ainda não". Não derrubou, mas perdeu os dados.
- **O `catch` está vazio ou só diz "Erro":** V6 "ainda não". "O que o supervisor faz com essa mensagem?"
- **O `catch (Exception)` pega tudo:** V6 atende hoje. Pergunte: "e se a máquina não existir no cadastro? A mensagem da linha faz sentido?".
- **A dupla gravou a ordem inteira, sem a ficha:** a volta não funciona. V2 e V3 "ainda não". Mostre a figura da ficha.
- **O bloco das ordens está comentado, e não apagado:** V2 atende. Para o CR04, peça para apagar: "o Git guarda a versão antiga. Precisa guardar aqui?".
- **O 270 não aparece porque a dupla já tinha concluído outra ordem:** confira pela lista das pendentes. Se a 108 não está nela, V4 atende.
- **O `File.Copy` está no `Program.cs`:** V7 "ainda não". Existe um método pronto para isso.
- **Só uma pessoa aparece no `git shortlog` com commits de hoje,** mas as duas trabalharam: V8 "ainda não". Veja se o `user.name` do computador é de quem digitou. Não se corrige o histórico.
- **A Parte D não foi feita por falta de tempo:** V6 fica em branco, e não "ainda não". É a primeira coisa da Aula 12.

**Exemplos de devolutiva, no computador da dupla:**

| Situação | Ponto forte | Ajuste |
|---|---|---|
| Tudo certo | "A 108 continua concluída, e o arquivo estragado não assustou ninguém." | "Se chegar um tipo de máquina que a oficina não conhece, o que muda no arquivo?" |
| Perdeu os dados no T4 | "O programa não caiu." | "O que você diria a quem anotou as dez ordens?" |
| `File` no `Program.cs` | "Grava e carrega certo." | "Se amanhã for um banco de dados, em quantos lugares vocês mexem?" |

## 6. A dupla: ficha de observação (BE-CS03)

**BE-CS03 — Demonstrar inteligência emocional** (PC p. 49). A ficha é a das Aulas 7 a 10. O docente só **anota o que viu ou ouviu**, sem nível e sem adjetivo.

| O que observar | Onde | Dupla | Fato anotado |
|---|---|---|---|
| Falou do código, e não da pessoa, na leitura do projeto | AT01 | | |
| Ouviu a leitura do colega sem interromper para se defender | AT01 | | |
| Quem não digita lê, confere e pergunta, sem tomar o teclado | AT05, todas as partes | | |
| Quando as ordens sumiram, os dois procuraram a causa juntos | AT05, Parte D | | |
| Avisaram o envio e esperaram | AT05, fim de cada parte | | |

Hoje há um fato novo para procurar: **a reação ao erro**. Alguém culpou o outro, ou os dois foram atrás da cópia?

**O nível do BE-SA2-CR05 sai na Aula 12.** Antes de ir embora, confira se cada pessoa tem pelo menos um fato anotado nas Aulas 7 a 11.

## 7. Autoavaliação: o semáforo da aula e da dupla (E6)

Instrumento: a página "Fechamento" do caderno (MSEP p. 129). Seis frases e duas linhas para completar, 6 min, sem nota, **individual**. O docente recolhe, conta os vermelhos das frases 1 a 3 e começa a Aula 12 pela frase com mais vermelhos.

As frases 4 a 6 são as mesmas das Aulas 7 a 10. Leia as cinco folhas da mesma pessoa.

O jogo "Passa ou não passa?", antes do semáforo, é um termômetro da turma: conte os polegares errados em cada JSON. Não há registro por aluno.

## 8. Observação das atividades de ensino (AT03, AT04 e AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- viram a fase da Bia subir a cada abertura (AT03, passo 4);
- perceberam sozinhos que o programa apagou os jogos salvos (AT04, Parte B);
- descobriram que o construtor não recebia as moedas, sem ver a figura (AT04, Parte C);
- fizeram a AT06 com o `ThenByDescending`.

Se menos da metade da turma descobrir o construtor, refaça a pergunta na Parte B da AT05: "quem recebe os dados quando a ficha volta?".

## 9. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Dupla | AT05: V1 a V8 (quais "sim") | O que falta para a entrega | Usou a AT07? | Fato anotado (BE-CS03) |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

| Aluno | BE-NP1b: N1 a N6 (quais "sim") | Data combinada para o que falta | Frase 1, 2 ou 3 em vermelho? |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
