# Aula 2 — Critérios e instrumentos de avaliação

**BE-A002 · BE-SA1 (Etapa 2) · Status de produção: Aguardando validação (v0.1, 25/12/2026)**

Fundamentos:

- situação-problema (MSEP p. 116);
- funções da avaliação: diagnóstica e formativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- diagnóstico e mediação na prática docente (MSEP p. 152);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA1 (`../../Situacoes_de_Aprendizagem/BE-SA1.md`, seções 14 a 18).

> A avaliação desta aula é **formativa, por observação**, como está na linha BE-A002 do plano de ensino aprovado. Nenhum critério da SA1 é fechado hoje. O resultado de cada um é registrado na Aula 6. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA1 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 2) | Quando é avaliado |
|---|---|---|---|---|
| BE-SA1-CR01 | Dicotômico | BE-CT01 | **Avança hoje:** a classe `Maquina` reúne os dados **e os métodos** | Entrega (Aula 6) |
| BE-SA1-CR02 | Dicotômico | BE-CT01 | Não aparece: os dados ainda são públicos. O gancho fica para a Aula 3 | Aula 3 e entrega (Aula 6) |
| BE-SA1-CR03 | Dicotômico | BE-CT02 | Não aparece | Aula 5 e entrega (Aula 6) |
| BE-SA1-CR04 | Gradual | BE-CT03 | **Primeira observação:** nomes com verbo, método curto, regra num lugar só. **Sem nível hoje** | Nível na Aula 6 |
| BE-SA1-CR05 | Gradual | BE-CS02 | Não está na linha desta aula. Se algo chamar a atenção, anote | Ao longo da SA1; nível na Aula 6 |

O texto do BE-SA1-CR01 é: "As classes Maquina e OrdemDeServico reúnem os dados e os métodos do assunto, e o programa usa objetos no lugar dos vetores paralelos." Hoje a parte da `Maquina` fica quase completa. A `OrdemDeServico` chega na Aula 4.

## 2. AT01 — Retomada

| Item | Descrição |
|---|---|
| **O que será avaliado** | O que ficou da Aula 1 (classe, objeto, atributo) e dos métodos de Lógica (receber e devolver). |
| **Como será avaliado** | Individual, no papel, em 9 min. O aluno confere na tela e corrige com outra cor. O docente passa pelas mesas. |
| **Instrumento** | A folha da AT01. **Sem nota e sem menção** (MSEP p. 125). |
| **Evidência esperada** | As respostas escritas **antes** de executar. |
| **Estratégia de feedback** | Imediato: a tela. Depois, a decisão da tabela abaixo. |
| **Recuperação** | A Aula 14 de Lógica (métodos) e a Aula 1 de Back-End são o material de retomada. |

**O que fazer com o resultado.** Conte com as mãos levantadas, depois da conferência:

| Se mais de um terço da turma errou... | Faça ainda hoje |
|---|---|
| a pergunta 1 (classe e objetos) | Na E3, comece segurando uma ficha em branco e uma preenchida |
| a pergunta 2 (recebe e devolve) | Antes da AT03, faça no quadro: `SomarGol(7)`, entra 7, sai 8 |
| a pergunta 3 (9 e 4) | Refaça as três chamadas no quadro, uma por vez |
| a pergunta 6 (de quem é o gol) | Volte a ela depois da dinâmica: é a pergunta do dia |

## 3. Lista V1 a V6 da AT05

| Item | Descrição |
|---|---|
| **O que será avaliado** | O construtor e os métodos do objeto (BE-CT01) e os primeiros cuidados de código limpo (BE-CT03). |
| **Como será avaliado** | Durante a E6, quando o aluno chama, o docente confere no computador do aluno (cerca de 2 min por aluno). Quem não foi visto é conferido na E7 ou no início da Aula 3. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133. |
| **Evidência esperada** | A tabela da Parte A; a tela; o código; o `git log --oneline` e o `git status`. |
| **Estratégia de feedback** | Na hora, uma pergunta por item que falta, sem dar a resposta. |
| **Recuperação** | Contínua: a AT07 (roteiro com telas) durante a aula; o que faltar é a primeira coisa da Aula 3 (BE-SA1, seção 18). |

**Procedimento de conferência.**

1. **Olhe a Parte A no caderno** (V1). Pergunte: "por que `CalcularSituacao` não recebe o limite?". Porque a máquina já sabe o próprio limite.
2. **Olhe o começo do programa** (V2): três linhas com `new Maquina(...)`, três dados em cada uma.
3. **Procure `.Status =` fora da classe** (V3). Não pode haver nenhum.
4. **Olhe a tela** (V4): 76, 31 e 90; só a PRENSA-08 acima do limite; `Em manutenção: 1`. Peça para registrar 80 na PRENSA-02: precisa dizer `Dentro do limite`.
5. **Pergunte** (V5): "Aponte um método que faz. Agora um que responde. Como você sabe?"
6. **No Terminal** (V6): `git log --oneline` com os dois commits de hoje e `git status` com `working tree clean`.

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| V1 | A tabela da Parte A está preenchida, e o aluno explica por que a situação não recebe o limite. | | |
| V2 | A classe `Maquina` tem um construtor, e cada prensa nasce em uma linha, com os três dados. | | |
| V3 | Os quatro métodos estão dentro da classe. Fora dela, nenhuma linha muda o `Status`. | | |
| V4 | O teste da fronteira está certo (79 e 80 dentro, 81 acima), e a tela é igual à esperada. | | |
| V5 | O aluno explica a diferença entre o método que faz e o que responde, com um exemplo do programa dele. | | |
| V6 | O `git log --oneline` mostra os dois commits de hoje, com mensagens que dizem o que foi feito, e o `git status` mostra `working tree clean`. | | |

**Casos de dúvida** (propostas da v0.1, para validação):

- **O método de voltar tem outro nome**, como `Liberar` ou `VoltarAoTrabalho`: atende. O nome foi escolha do aluno e precisa ter um verbo.
- **`CalcularSituacao` recebe o limite ou a temperatura pelos parênteses:** V1 "ainda não". Pergunte: "a máquina já não sabe isso?".
- **O status entra pelo construtor**, como `new Maquina("PRENSA-05", 95, 2019, "Em manutenção")`: funciona. V2 atende. Pergunte: "o que impede alguém de escrever *Em manutencao* ali?".
- **O aluno criou um atributo `Situacao` e muda o valor dentro do `RegistrarLeitura`:** a tela fica certa. V4 atende, mas converse sobre guardar e calcular. Se o limite mudar, a situação guardada fica velha.
- **Usou `>=` no lugar de `>`:** V4 "ainda não". O pedido é "quando **passa** do limite". Com 80 e limite 80, a máquina está dentro.
- **O método mostra na tela** (`Console.WriteLine` dentro do `CalcularSituacao`): V5 "ainda não". Pergunte: "e se a resposta precisar ir para um arquivo?".
- **Não refez a Parte B e tentou direto a Parte D:** o que está pronto vale. O construtor fica para o começo da Aula 3.
- **Um commit só, com tudo:** V6 "ainda não". O primeiro guarda a melhoria que não mudou a tela.
- **O aluno terminou só até a Parte C:** V1, V2 e V4 em parte. A Parte D fica para o começo da Aula 3.

**Exemplos de devolutiva em voz baixa, no computador do aluno:**

| Situação | Ponto forte | Ajuste |
|---|---|---|
| Tudo certo | "A máquina cuida do próprio status. Ninguém erra o acento de novo." | "Tente quebrar: o que alguém ainda consegue mudar por fora?" |
| Sobrou um `.Status =` | "O construtor e os métodos estão certos." | "Procure `.Status =` no programa. Quem deveria fazer isso?" |
| Situação guardada | "A tela está certa." | "Mude o limite da PRENSA-02 para 70. O que a situação diz?" |

## 4. AT02 — A dinâmica das fichas

A dinâmica de grupo serve para introduzir um assunto e precisa ter objetivo claro (MSEP p. 121). Aqui o objetivo é um só: descobrir **quem trabalha** em cada chamada.

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT01: dizer qual objeto trabalha e se ele faz ou responde. |
| **Como será avaliado** | Em grupos de quatro. O docente passa pelas mesas e lê a tabela. |
| **Instrumento** | A tabela da AT02, no caderno. Sem nota. |
| **Evidência esperada** | As três chamadas que não funcionam (6, 8 e 10) e as fichas no fim: 10 e 8, 4 e 4, 9 e 5, 11 e 10. |
| **Estratégia de feedback** | Imediato: o grupo compara a mesa com a tabela do projetor. |
| **Recuperação** | Contínua: a ficha de papel volta na AT03 para quem precisar. |

## 5. Código limpo (BE-CT03): primeira observação

**BE-CT03 — Aplicar técnicas de código limpo** (PC p. 48). Critério gradual BE-SA1-CR04: "Código limpo: nomes que explicam, métodos curtos e uma responsabilidade por classe (rubrica de 4 níveis)."

Hoje, o docente só **anota o que observa**, sem atribuir nível.

| O que observar | Onde | Anotação (aluno) |
|---|---|---|
| Batiza o método com um verbo que diz o que ele faz | AT05, Partes A e D | |
| Escreve métodos curtos, com uma tarefa só | AT04, Parte C; AT05 | |
| Deixa a regra num lugar só, sem repetir a conta fora da classe | AT05, Parte C | |
| Confere que a tela não mudou depois de melhorar o código | AT05, Parte B | |
| Apaga o teste e as linhas que não são mais usadas | AT05, Partes B e C | |

## 6. Autoavaliação: o semáforo da aula (E7)

Instrumento: a página "Semáforo da aula" do caderno (MSEP p. 129). Cinco frases, 4 min, sem nota. O docente recolhe e conta os vermelhos de cada frase. A Aula 3 começa pela frase com mais vermelhos.

## 7. Observação das atividades de ensino (AT03, AT04 e AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- previram certo os gols da Ana e da Bia no passo 2 da AT03;
- escreveram sozinhos a chamada `bia.TrocarCamisa(7);`;
- escreveram o `CalcularSituacao` da AT04 sem ajuda;
- fizeram a AT06 e explicaram o perigo do "Dentro do limite" sem leitura.

Se menos da metade da turma terminar o passo 3 da AT03 no tempo, o docente escreve o `Apresentar` no projetor antes do passo 4.

## 8. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | AT01: o que retomar | AT05: V1 a V6 (quais "sim") | Ajuste pedido | Usou a AT07? | Anotação BE-CT03 |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |
