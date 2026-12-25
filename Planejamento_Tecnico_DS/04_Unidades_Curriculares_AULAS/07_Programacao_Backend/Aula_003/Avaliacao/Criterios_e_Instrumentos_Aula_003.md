# Aula 3 — Critérios e instrumentos de avaliação

**BE-A003 · BE-SA1 (Etapa 2) · Status de produção: Aguardando validação (v0.1, 25/12/2026)**

Fundamentos:

- situação-problema (MSEP p. 116);
- funções da avaliação: diagnóstica e formativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- diagnóstico e mediação na prática docente (MSEP p. 152);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA1 (`../../Situacoes_de_Aprendizagem/BE-SA1.md`, seções 14 a 18).

> A avaliação desta aula é **formativa, com lista de verificação**, como está na linha BE-A003 do plano de ensino aprovado. Nenhum critério da SA1 é fechado hoje. O resultado de cada um é registrado na Aula 6. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA1 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 3) | Quando é avaliado |
|---|---|---|---|---|
| BE-SA1-CR01 | Dicotômico | BE-CT01 | Mantido: a classe `Maquina` continua com os dados e os métodos | Entrega (Aula 6) |
| BE-SA1-CR02 | Dicotômico | BE-CT01 | **Primeira verificação, formativa:** a tabela de nove testes da AT05 | Entrega (Aula 6) |
| BE-SA1-CR03 | Dicotômico | BE-CT02 | Não aparece na aula. O desenho da BE-NP1a prepara a Aula 5 | Aula 5 e entrega (Aula 6) |
| BE-SA1-CR04 | Gradual | BE-CT03 | **Segunda observação:** número com nome, mensagem que ajuda, regra num lugar só. **Sem nível hoje** | Nível na Aula 6 |
| BE-SA1-CR05 | Gradual | BE-CS02 | Não está na linha desta aula. Se algo chamar a atenção, anote | Ao longo da SA1; nível na Aula 6 |

O texto do BE-SA1-CR02 é: "Os dados estão protegidos: a tentativa de gravar valor inválido é recusada em todos os casos da tabela de testes." **O aluno guarda a tabela de hoje:** ela volta, completa, na entrega.

## 2. AT01 — Retomada

| Item | Descrição |
|---|---|
| **O que será avaliado** | O que ficou da Aula 2: construtor, método que faz e método que responde. |
| **Como será avaliado** | Individual, no papel, em 8 min. O aluno confere na tela e corrige com outra cor. O docente passa pelas mesas. |
| **Instrumento** | A folha da AT01. **Sem nota e sem menção** (MSEP p. 125). |
| **Evidência esperada** | As respostas escritas **antes** de executar. |
| **Estratégia de feedback** | Imediato: a tela. Depois, a decisão da tabela abaixo. |
| **Recuperação** | O Material Teórico da Aula 2 (seções 4, 5 e 8) é o material de retomada. |

**O que fazer com o resultado.** Conte com as mãos levantadas, depois da conferência:

| Se mais de um terço da turma errou... | Faça ainda hoje |
|---|---|
| a pergunta 1 (faz e responde) | Procure com a turma a palavra `void` no projetor |
| a pergunta 3 (o que aparece) | Siga as quatro linhas no quadro, com a ficha da Ana e a da Bia |
| a pergunta 6 (direto ou por método) | Volte a ela depois da dinâmica: é a pergunta do dia |

## 3. Lista V1 a V6 da AT05

| Item | Descrição |
|---|---|
| **O que será avaliado** | A proteção dos dados do objeto (BE-CT01) e os cuidados de código limpo (BE-CT03). |
| **Como será avaliado** | Durante a E6, quando o aluno chama, o docente confere no computador do aluno (cerca de 2 min por aluno). Quem não foi visto é conferido na E7 ou no início da Aula 4. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133. |
| **Evidência esperada** | A tabela da Parte A; a tabela de testes; o código; o `git log --oneline`; o repositório no GitHub. |
| **Estratégia de feedback** | Na hora, uma pergunta por item que falta, sem dar a resposta. |
| **Recuperação** | Contínua: a AT07 (roteiro com telas) durante a aula; o que faltar é a primeira coisa da Aula 4 (BE-SA1, seção 18). |

**Procedimento de conferência.**

1. **Olhe a Parte A no caderno** (V1). Pergunte: "por onde o status muda?". Pelo construtor, pelo `EnviarParaManutencao` e pelo `VoltarAOperar`.
2. **Olhe a classe** (V2): cinco linhas com `{ get; private set; }`.
3. **Escolha um caso da tabela e peça para refazer na sua frente** (V3 e V4). Sugestão: o caso 9, com 151. Leia a mensagem: ela diz a máquina, o valor que chegou e o que serve?
4. **Olhe a tabela de testes** (V4): nove linhas preenchidas; 7 e 8 aceitas, as outras recusadas.
5. **Pergunte** (V5): "Qual caso a porta nem existe? Em qual o porteiro recusou?".
6. **No Terminal e no navegador** (V6): `git log --oneline` com os dois commits de hoje e o repositório `cadastro-da-oficina` com a marca **Private**.

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| V1 | A tabela da Parte A está preenchida, e o aluno diz por onde cada dado muda. | | |
| V2 | Os cinco dados da `Maquina` têm `private set`, e a tela é igual à da Aula 2. | | |
| V3 | O construtor recusa o limite fora de 1 a 150, e o `RegistrarLeitura` recusa a leitura fora de 0 a 150, com mensagem que diz o motivo. | | |
| V4 | Os nove casos foram testados e anotados: sete recusas e dois aceites (0 e 150). | | |
| V5 | O aluno explica a diferença entre a porta que não existe (não compila) e o porteiro que recusou (exceção), com um exemplo dele. | | |
| V6 | O `git log --oneline` mostra os dois commits de hoje, e o projeto está num repositório **privado**. Sem internet, o envio foi combinado e os commits existem. | | |

**Casos de dúvida** (propostas da v0.1, para validação do docente):

- **O aluno recusou também o ano fora de uma faixa ou o nome vazio:** atende, e vai além do pedido. Pergunte: "que documento diz qual é a faixa do ano?".
- **O construtor chama um método que confere o limite,** como no `Exemplo_TimeProtegido`: V3 atende. Se o método for `public`, pergunte: "alguém de fora pode mudar o limite de uma prensa pronta?".
- **A mensagem diz só "Erro" ou "Valor inválido":** V3 "ainda não". Pergunte: "o operador lê isto. O que ele faz?".
- **O número 150 está escrito dentro do `if`:** V3 atende, porque a regra funciona. Anote para a BE-CT03 e peça o nome.
- **Aceita o limite 0:** V3 "ainda não". Pergunte: "a quantos graus esta prensa pode trabalhar?".
- **A leitura foi comparada com `LimiteDeTemperatura`:** V3 "ainda não". A PRENSA-08, a 90 °C, é recusada, e ninguém fica sabendo que ela passou do limite.
- **Usou `Console.WriteLine` no lugar do `throw`:** V3 "ainda não". Peça para olhar a tabela: o valor errado entrou.
- **Deixou o `if` que recusa no programa, antes do `new`,** e não na classe: V3 "ainda não". Pergunte: "e se outro programa usar esta classe?".
- **Dados com `private` e métodos `ObterNome()`, `ObterAno()`:** protege do mesmo jeito. V2 atende. Mostre que o `{ get; private set; }` faz isso em uma linha.
- **Um commit só, com tudo:** V6 "ainda não".
- **Repositório público:** V6 "ainda não". Mostre onde está a marca *Public* e como mudar com o aluno.
- **O aluno terminou só até a Parte C:** V1, V2 e parte da V4. A Parte D fica para o começo da Aula 4.

**Exemplos de devolutiva em voz baixa, no computador do aluno:**

| Situação | Ponto forte | Ajuste |
|---|---|---|
| Tudo certo | "A sua máquina não deixa ninguém gravar um absurdo." | "Ainda dá para escrever *Batata* dentro do `EnviarParaManutencao`. Como você impediria?" |
| Mensagem curta demais | "A regra está no lugar certo." | "O que o operador precisa saber para corrigir?" |
| Tabela sem a coluna do que esperava | "Você testou os nove casos." | "Antes de executar o 9, o que você acha que acontece?" |

## 4. AT02 — O porteiro da ficha

A dinâmica de grupo serve para introduzir um assunto e precisa ter objetivo claro (MSEP p. 121). Aqui o objetivo é um só: separar **ler** de **gravar**, e a porta que **não existe** da porta que **confere**.

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT01: decidir se um pedido é aceito e dizer por quê. |
| **Como será avaliado** | Em grupos de quatro. O docente passa pelas mesas e ouve o porteiro. |
| **Instrumento** | A tabela da AT02, no caderno. Sem nota. |
| **Evidência esperada** | Cinco pedidos recusados: 2, 6 e 9 (porta que não existe) e 5 e 8 (valor que não serve). A ficha no fim: Bia, 99 e 4. |
| **Estratégia de feedback** | Imediato: o grupo compara a mesa com a tabela do projetor. |
| **Recuperação** | Contínua: a ficha de papel volta na AT03 para quem precisar. |

## 5. Código limpo (BE-CT03): segunda observação

**BE-CT03 — Aplicar técnicas de código limpo** (PC p. 48). Critério gradual BE-SA1-CR04: "Código limpo: nomes que explicam, métodos curtos e uma responsabilidade por classe (rubrica de 4 níveis)."

Hoje, o docente só **anota o que observa**, sem atribuir nível.

| O que observar | Onde | Anotação (aluno) |
|---|---|---|
| Dá nome ao número da regra e usa o nome na pergunta e na mensagem | AT03, passo 5; AT05, Partes C e D | |
| Escreve mensagens que dizem o que chegou e o que serve | AT04, Parte C; AT05, Partes C e D | |
| Confere primeiro e guarda depois | AT03, passo 3; AT05 | |
| Deixa a regra dentro da classe, e não no programa | AT05 | |
| Apaga as linhas de ataque depois do teste | AT05, Partes B a D | |

## 6. Autoavaliação: o semáforo da aula (E7)

Instrumento: a página "Semáforo da aula" do caderno (MSEP p. 129). Cinco frases, 3 min, sem nota. O docente recolhe e conta os vermelhos de cada frase. A Aula 4 começa pela frase com mais vermelhos.

## 7. Observação das atividades de ensino (AT03, AT04 e AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- previram certo o 1, o 99 e o 100 no passo 4 da AT03;
- acharam sozinhos por onde o Kai e a Lia ficaram errados, na Parte A da AT04;
- escreveram a recusa do `ReceberDano` sem ajuda;
- fizeram a AT06 e explicaram o perigo do `catch` vazio.

Se menos da metade da turma terminar o passo 2 da AT03 no tempo, o docente escreve o `if` do passo 3 no projetor, junto com a turma.

## 8. BE-NP1a — Atividade não presencial (5 h)

Atividade não presencial prevista no plano de ensino, com devolutiva na Aula 5. É **formativa**. O instrumento é a lista N1 a N6 do roteiro.

| Item | Atende quando... | Capacidade |
|---|---|---|
| N1 | Há duas classes sobre um tema escolhido pelo aluno, sem copiar os exemplos da aula. | BE-CT01 |
| N2 | Todos os dados têm `private set`. | BE-CT01 |
| N3 | Cada classe tem um construtor, um método que faz e um que responde. | BE-CT01 |
| N4 | Cada classe recusa um valor sem sentido, e a tabela de recusas está preenchida. | BE-CT01 |
| N5 | O desenho tem os mesmos nomes do código. | BE-CT02 (preparação) |
| N6 | O projeto executa e foi entregue pelo meio combinado. | — |

- **Como conferir:** execute o projeto do aluno, peça uma recusa e compare o desenho com o código. Cerca de 3 min por aluno, durante as práticas das Aulas 4 e 5.
- **Devolutiva na Aula 5:** um ponto forte e um ajuste. O desenho é usado na própria aula, como rascunho do diagrama.
- **Quem não entregou:** combine o prazo e verifique o motivo. Falta de computador ou de internet é resolvida com horário no laboratório ou na biblioteca, combinado com a coordenação.
- **Forma de entrega:** o repositório privado do aluno. A plataforma oficial e o registro das horas não presenciais dependem da unidade (PEN-09).

## 9. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | AT01: o que retomar | AT05: V1 a V6 (quais "sim") | Ajuste pedido | Usou a AT07? | Tema da NP1a | Anotação BE-CT03 |
|---|---|---|---|---|---|---|
| | | | | | | |
| | | | | | | |
| | | | | | | |
