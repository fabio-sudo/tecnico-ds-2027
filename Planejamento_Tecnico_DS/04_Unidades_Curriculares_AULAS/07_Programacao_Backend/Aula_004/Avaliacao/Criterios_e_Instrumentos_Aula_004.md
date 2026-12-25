# Aula 4 — Critérios e instrumentos de avaliação

**BE-A004 · BE-SA1 (Etapa 3) · Status de produção: Aguardando validação (v0.1, 25/12/2026)**

Fundamentos:

- situação-problema (MSEP p. 116);
- funções da avaliação: diagnóstica e formativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- diagnóstico e mediação na prática docente (MSEP p. 152);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA1 (`../../Situacoes_de_Aprendizagem/BE-SA1.md`, seções 14 a 18).

> A avaliação desta aula é **formativa**, como está na linha BE-A004 do plano de ensino aprovado. Nenhum critério da SA1 é fechado hoje. O resultado de cada um é registrado na Aula 6. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA1 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 4) | Quando é avaliado |
|---|---|---|---|---|
| BE-SA1-CR01 | Dicotômico | BE-CT01 | **Primeira verificação completa, formativa:** as classes `Maquina` **e** `OrdemDeServico` existem, com dados e métodos | Entrega (Aula 6) |
| BE-SA1-CR02 | Dicotômico | BE-CT01 | **Segunda verificação, formativa:** os casos 10 a 14 da tabela de testes | Entrega (Aula 6) |
| BE-SA1-CR03 | Dicotômico | BE-CT02 | Não aparece na aula | Aula 5 e entrega (Aula 6) |
| BE-SA1-CR04 | Gradual | BE-CT03 | **Terceira observação:** nomes da lista, um arquivo para cada classe, texto num lugar só. **Sem nível hoje** | Nível na Aula 6 |
| BE-SA1-CR05 | Gradual | BE-CS02 | Não está na linha desta aula. A pergunta 1 da Parte A mostra bem o raciocínio: se algo chamar a atenção, anote | Ao longo da SA1; nível na Aula 6 |

O texto do BE-SA1-CR01 é: "As classes Maquina e OrdemDeServico reúnem os dados e os métodos do assunto, e o programa usa objetos no lugar dos vetores paralelos." **O aluno guarda as duas tabelas de testes,** a da Aula 3 e a de hoje: elas voltam, juntas, na entrega.

## 2. AT01 — Retomada

| Item | Descrição |
|---|---|
| **O que será avaliado** | O que ficou da Aula 3: ler e gravar, o construtor que confere, o vetor de objetos. |
| **Como será avaliado** | Individual, no papel, em 8 min. O aluno confere na tela e corrige com outra cor. O docente passa pelas mesas. |
| **Instrumento** | A folha da AT01. **Sem nota e sem menção** (MSEP p. 125). |
| **Evidência esperada** | As respostas escritas **antes** de executar. |
| **Estratégia de feedback** | Imediato: a tela. Depois, a decisão da tabela abaixo. |
| **Recuperação** | O Material Teórico da Aula 3 (seções 2, 3 e 8) é o material de retomada. |

**O que fazer com o resultado.** Conte com as mãos levantadas, depois da conferência:

| Se mais de um terço da turma errou... | Faça ainda hoje |
|---|---|
| a pergunta 1 (quem lê e quem grava) | Escreva `{ get; private set; }` no quadro e aponte cada palavra |
| a pergunta 4 (por que a conta não bate) | Escreva `"Gol"` e `"gol"` um embaixo do outro. Pergunte: "são iguais?" |
| a pergunta 5 (a camisa 0) | Mostre o `throw` do construtor no projetor |
| a pergunta 6 (a posição "Batata") | Volte a ela na AT03, passo 1: é a pergunta do dia |

## 3. Lista V1 a V6 da AT05

| Item | Descrição |
|---|---|
| **O que será avaliado** | A classe nova, com o status em lista fechada e o caminho protegido (BE-CT01), e a organização do projeto (BE-CT03). |
| **Como será avaliado** | Durante a E6, quando o aluno chama, o docente confere no computador do aluno (cerca de 2 min por aluno). Quem não foi visto é conferido na E7 ou no início da Aula 5. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133. |
| **Evidência esperada** | A tabela da Parte A; os casos 10 a 14; o código em duas pastas; o `git log --oneline`; o repositório no GitHub. |
| **Estratégia de feedback** | Na hora, uma pergunta por item que falta, sem dar a resposta. |
| **Recuperação** | Contínua: a AT07 (roteiro com telas) durante a aula; o que faltar é a primeira coisa da Aula 5 (BE-SA1, seção 18). |

**Procedimento de conferência.**

1. **Olhe a Parte A no caderno** (V1). Pergunte: "por que a ordem guarda a ficha da prensa, e não o nome?".
2. **Abra o Gerenciador de Soluções** (V5): as pastas `Maquinas` e `Ordens`, com dois arquivos em cada uma. Role o `Program.cs`: não pode haver `class` nem `enum`.
3. **Olhe as duas listas** (V2). Peça para mostrar onde está escrito `Em manutenção`, com acento. Só pode ser no `DescreverStatus`.
4. **Escolha um caso da tabela e peça para refazer na sua frente** (V3 e V4). Sugestão: o caso 11. A mensagem diz o número da ordem, onde ela está e o que pode?
5. **Pergunte** (V3): "O caso 12 e o caso 13 recusam pelo mesmo motivo?". Não: no 12, o valor não serve; no 13, a hora está errada.
6. **No Terminal e no navegador** (V6): `git log --oneline` com os três commits de hoje e o repositório atualizado, com a marca **Private**.

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| V1 | A tabela da Parte A está preenchida, e o aluno explica a vantagem de guardar a ficha da máquina. | | |
| V2 | `StatusDaMaquina` e `StatusDaOrdem` são listas fechadas (`enum`). O texto com acento está só no `DescreverStatus` de cada classe. | | |
| V3 | A ordem nasce Aberta. O `Iniciar` recusa sem técnico e fora de hora. O `Concluir` recusa o que não está Em andamento. As mensagens dizem o motivo. | | |
| V4 | Os casos 10 a 14 foram testados e anotados: quatro recusas e um aceite. A tela final é a da Parte D. | | |
| V5 | O projeto tem as pastas `Maquinas` e `Ordens`, com um arquivo para cada classe e cada lista. O `Program.cs` só tem o programa. | | |
| V6 | O `git log --oneline` mostra os três commits de hoje, e o projeto foi enviado ao repositório **privado**. Sem internet, o envio foi combinado e os commits existem. | | |

**Casos de dúvida** (propostas da v0.1, para validação):

- **O aluno usou o mesmo tipo de aviso para tudo,** `ArgumentException` no lugar de `InvalidOperationException`: V3 atende, porque recusa e explica. Pergunte: "o valor não servia ou a hora estava errada?".
- **Conferiu o técnico antes da hora:** V3 atende. A ordem 101, com técnico em branco, recebe outra mensagem, mas é recusada do mesmo jeito.
- **Criou mais um valor na lista,** como `Cancelada`: atende, e vai além do pedido. Pergunte: "de onde se chega a Cancelada? E dela, dá para sair?".
- **Aceita um técnico só com espaços,** `"   "`: V3 atende. A conferência pedida é a do texto vazio. Se o aluno perceber sozinho, elogie e anote.
- **Guardou só o nome da máquina,** `string`: V1 "ainda não". A tela fica igual, mas a ordem não sabe mais nada da prensa. Pergunte: "que limite tem a máquina da ordem 103?".
- **O texto com acento está também no programa:** V2 "ainda não". Pergunte: "se o supervisor quiser 'Finalizada' no lugar de 'Concluída', em quantos lugares você mexe?".
- **As duas listas no mesmo arquivo da classe,** mas nas pastas certas: V5 "ainda não". Falta um arquivo para cada uma. Funciona, mas quem procura `StatusDaOrdem` não acha pelo nome do arquivo.
- **As pastas têm outro nome,** como `Cadastro` e `Servicos`: V5 atende, se o `namespace` acompanhar a pasta.
- **As classes estão nas pastas, sem `namespace`:** o programa funciona. V5 "ainda não". Pergunte: "se houver outra classe `Maquina` no projeto, qual é qual?".
- **Um commit só, com tudo:** V6 "ainda não".
- **O aluno terminou só até a Parte C:** V2 (máquina) e metade da V5. A Parte D é a primeira coisa da Aula 5.

**Exemplos de devolutiva em voz baixa, no computador do aluno:**

| Situação | Ponto forte | Ajuste |
|---|---|---|
| Tudo certo | "Ninguém conclui uma ordem sem dizer quem fez." | "E se a pessoa que começou não for a que terminou? Onde você guardaria isso?" |
| Mensagem curta demais | "A regra está no lugar certo." | "Qual ordem? Em que situação ela está?" |
| Tudo no `Program.cs` | "A sua classe faz tudo o que foi pedido." | "Se outra pessoa procurar a ordem de serviço, em que arquivo ela abre?" |

## 4. AT02 — O quadro de missões

A dinâmica de grupo serve para introduzir um assunto e precisa ter objetivo claro (MSEP p. 121). Aqui o objetivo é um só: separar o **lugar que não existe** da **hora errada**.

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT01: decidir se um pedido é aceito, conforme a situação da missão, e dizer por quê. |
| **Como será avaliado** | Em grupos de quatro. O docente passa pelas mesas e ouve quem cuida das regras. |
| **Instrumento** | A tabela da AT02, no caderno. Sem nota. |
| **Evidência esperada** | Quatro pedidos recusados: 4 e 8 (o lugar não existe) e 2 e 6 (a hora está errada). No fim: gato e portão em Concluída, mapa em Em andamento, dragão em Disponível. |
| **Estratégia de feedback** | Imediato: o grupo compara a mesa com a tabela do projetor. |
| **Recuperação** | Contínua: o quadro de papel volta na AT04 para quem precisar. |

## 5. Código limpo (BE-CT03): terceira observação

**BE-CT03 — Aplicar técnicas de código limpo** (PC p. 48). Critério gradual BE-SA1-CR04: "Código limpo: nomes que explicam, métodos curtos e uma responsabilidade por classe (rubrica de 4 níveis)."

Hoje, o docente só **anota o que observa**, sem atribuir nível.

| O que observar | Onde | Anotação (aluno) |
|---|---|---|
| Escolhe nomes que explicam para os valores da lista | AT03, passo 5; AT05, Partes B e D | |
| Põe cada classe e cada lista no próprio arquivo, com o mesmo nome | AT04, Parte C; AT05, Partes C e D | |
| Deixa o texto da tela num lugar só (`DescreverStatus`) | AT05, Partes B e D | |
| Confere primeiro e muda depois | AT04, Parte B; AT05, Parte D | |
| Apaga as linhas de teste depois da tabela | AT05, Parte E | |

## 6. Autoavaliação: o semáforo da aula (E7)

Instrumento: a página "Semáforo da aula" do caderno (MSEP p. 129). Cinco frases, 4 min, sem nota. O docente recolhe e conta os vermelhos de cada frase. A Aula 5 começa pela frase com mais vermelhos.

## 7. Observação das atividades de ensino (AT03, AT04 e AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- acharam sozinhos os lugares para trocar o texto pela lista, no passo 2 da AT03;
- escreveram a recusa do `Concluir` olhando só o `Iniciar`, na Parte B da AT04;
- fizeram a segunda gaveta sem ajuda, na Parte C da AT04;
- fizeram a AT06 e explicaram por que a pergunta vem antes da mudança.

Se menos da metade da turma terminar a primeira gaveta da AT04 no tempo, o docente faz também a segunda no projetor, junto com a turma.

## 8. BE-NP1a: conferência durante as práticas

A atividade não presencial entregue na Aula 3 tem devolutiva na Aula 5. Hoje dá para adiantar: enquanto a turma trabalha, veja os projetos de quem já terminou, com a lista N1 a N6 (Critérios da Aula 3, seção 8). No fim da aula, lembre a turma de trazer o **projeto** e o **desenho**.

## 9. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | AT01: o que retomar | AT05: V1 a V6 (quais "sim") | Ajuste pedido | Usou a AT07? | NP1a já vista? | Anotação BE-CT03 |
|---|---|---|---|---|---|---|
| | | | | | | |
| | | | | | | |
| | | | | | | |
