# Aula 8 — Critérios e instrumentos de avaliação

**BE-A008 · BE-SA2 (Etapa 2) · Status de produção: Aguardando validação (v0.1, 25/12/2026)**

Fundamentos:

- situação-problema (MSEP p. 116);
- funções da avaliação: diagnóstica e formativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- diagnóstico e mediação na prática docente (MSEP p. 152);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA2 (`../../Situacoes_de_Aprendizagem/BE-SA2.md`, seções 14 a 18).

> A avaliação desta aula é **formativa**, como está na linha BE-A008 do plano de ensino aprovado. Nenhum critério da SA2 é fechado hoje. O resultado de cada um é registrado na Aula 12. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA2 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 8) | Quando é avaliado |
|---|---|---|---|---|
| BE-SA2-CR01 | Dicotômico | BE-CT01 | **Primeira verificação, formativa:** a herança e a classe abstrata. A interface e o polimorfismo entram na Aula 9 | Entrega (Aula 12) |
| BE-SA2-CR02 | Dicotômico | BE-CT01 | Não aparece: o JSON é da Aula 11 | Entrega (Aula 12) |
| BE-SA2-CR03 | Dicotômico | BE-CT02 | **Segunda verificação, formativa:** o diagrama agora tem herança, agregação e composição | Entrega (Aula 12) |
| BE-SA2-CR04 | Gradual | BE-CT03 | Observação, **sem nível:** o dado e o método comuns escritos num lugar só | Nível na Aula 12 |
| BE-SA2-CR05 | Gradual | BE-CS03 | **Segunda observação, sem nível:** os papéis invertidos e o que cada pessoa disse que ia mudar | Nível na Aula 12 |

O texto do BE-SA2-CR01 é: "Herança, interface e polimorfismo são usados onde o problema pede: incluir o equipamento surpresa não exige mudar as classes que já existiam." O do BE-SA2-CR03: "O diagrama diferencia herança, agregação e composição e corresponde ao código."

BE-CT03 e BE-CS03 não estão na linha desta aula. Anote só se algo chamar a atenção.

## 2. O começo da aula (E1, 4 min)

- **O semáforo de ontem.** Conte os vermelhos das frases 1 a 3 da Aula 7 e comece pela frase que mais teve. Uma pergunta para a turma e uma resposta curta bastam:

| Frase com mais vermelhos | A pergunta de 2 minutos |
|---|---|
| 1. A lista (`Add`, `Count`, `foreach`) | "Qual linha põe a sexta máquina na lista?" |
| 2. A classe que guarda vários | "Quais são as três peças?" |
| 3. Agregação e composição | "O time acaba. E os jogadores? A partida some. E os gols?" |

- **O que ficou para hoje.** Anote as duplas que ainda têm convite, envio ou diagrama da Aula 7 para terminar. O convite e o envio se resolvem na preparação da AT05. O diagrama versão 2 pronto **não** é necessário: o arquivo de hoje já traz as caixas dele.
- **V1 a V8 da Aula 7** de quem não foi visto: confira durante a preparação da AT05.

## 3. AT01 — Retomada

| Item | Descrição |
|---|---|
| **O que será avaliado** | Ler duas classes, achar o que se repete e prever o resultado de um método. |
| **Como será avaliado** | Individual, no papel, em 8 min. O aluno confere na tela em 4 min e corrige com outra cor. |
| **Instrumento** | A folha da AT01. **Sem nota e sem menção** (MSEP p. 125). |
| **Evidência esperada** | As linhas circuladas e a previsão escrita **antes** de executar. |
| **Estratégia de feedback** | Imediato: a tela. Depois, a decisão da tabela abaixo. |
| **Recuperação** | Aula 2 (métodos) e Aula 3 (o `private set`) de Back-End, Material Teórico. |

**O que fazer com o resultado.** Conte com as mãos levantadas, depois da conferência:

| Se mais de um terço da turma errou... | Faça ainda hoje |
|---|---|
| a pergunta 1 (o que se repete) | Projete o slide 7 e leia as duas classes linha a linha, com a turma |
| a pergunta 3 (a vida da Bruna) | Faça a conta no quadro: 100 menos 130, e depois o `if` |
| a pergunta 5 (quantos arquivos) | Volte a ela depois do passo 5 da AT03, com o arqueiro pronto |

## 4. AT02 — É um ou tem?

A dinâmica de grupo serve para introduzir um assunto e precisa ter objetivo claro (MSEP p. 121). Aqui o objetivo é um só: decidir com a frase "todo ___ é um ___".

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT02: diferenciar a herança das ligações da Aula 7, antes do desenho. |
| **Como será avaliado** | Em grupos de quatro. Uma pessoa levanta a placa, e quem for chamado diz o motivo. |
| **Instrumento** | A tabela da AT02, no caderno. Sem nota. |
| **Evidência esperada** | As dez frases marcadas e uma frase própria, com o lado certo. |
| **Estratégia de feedback** | Imediato: depois de cada frase, um grupo explica. Uma resposta diferente é testada em voz alta, com a frase. |
| **Recuperação** | Contínua: a frase volta antes de cada classe nova da AT03, da AT04 e da AT05. |

## 5. Lista V1 a V8 da AT05

| Item | Descrição |
|---|---|
| **O que será avaliado** | A herança e a classe abstrata no código (BE-CT01) e no diagrama (BE-CT02), feitas em dupla. |
| **Como será avaliado** | Durante a E5, quando a dupla chama, o docente confere no computador dela (cerca de 4 min por dupla). **As duas pessoas respondem.** Quem não foi visto é conferido no início da Aula 9. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133. |
| **Evidência esperada** | A tela com sete equipamentos; os testes T1 a T4 anotados; o código; o diagrama e a imagem; o `git log`. |
| **Estratégia de feedback** | Na hora, uma pergunta por item que falta, sem dar a resposta. |
| **Recuperação** | Contínua: a AT07 (código para completar) e o desenho no papel, antes de programar, como pede a BE-SA2, seção 18. O que faltar é a primeira coisa da Aula 9. |

**Procedimento de conferência.**

1. **Execute** (V4). Sete equipamentos em cima, cinco prensas e dois tornos embaixo, 105 no TORNO-02.
2. **Olhe a Lista de Erros** (V3): nenhum aviso `CS0108`. Se houver, a mensagem diz qual nome está nas duas classes.
3. **Peça um teste na sua frente** (V2 e V5). Sugestão: o T1. "Por que não compila? Isso é um defeito?"
4. **Pergunte à pessoa que não digitou a Parte A:** "onde está escrito o `EnviarParaManutencao`? Quantas classes usam?".
5. **Pergunte à pessoa que não digitou a Parte C:** "o construtor do torno recebe três valores. Para onde vai cada um?".
6. **Abra a `OrdemDeServico`** (V6): "e se a oficina comprar uma solda, o que muda aqui?".
7. **Abra o diagrama** (V7) ao lado do código. O triângulo está encostado na classe que vem **depois** dos dois-pontos?
8. **No Terminal** (V8): `git log --oneline` e `git shortlog -sn HEAD`.

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| V1 | `Prensa` e `Torno` herdam de `Equipamento`, e a classe `Maquina` não existe mais. | | |
| V2 | `Equipamento` é `abstract`: o T1 não compila. | | |
| V3 | `Nome`, `Ano`, `Status` e os três métodos do status estão escritos **só** em `Equipamento`, sem aviso `CS0108`. | | |
| V4 | A tela mostra sete equipamentos na lista geral, cinco prensas e dois tornos. | | |
| V5 | O torno recusa a rotação 5000, com o nome dele e a faixa na mensagem. | | |
| V6 | A ordem guarda um `Equipamento`; a 105 é do TORNO-02, e a `OrdemDeServico` não cita `Prensa` nem `Torno`. | | |
| V7 | No diagrama, os dois triângulos encostam na `Equipamento`, que tem `{abstract}`; as caixas correspondem ao código. | | |
| V8 | O histórico mostra os três commits de hoje, com commits das **duas** pessoas. | | |

**Casos de dúvida** (propostas da v0.1, para validação):

- **A tela da Parte A mudou:** peça para comparar com a do começo, linha por linha. Se só o título mudou, a dupla adiantou a Parte B: atende.
- **`CalcularSituacao` está repetido na `Prensa` e na `Torno`:** atende. As duas comparam dados diferentes. É o assunto da Aula 9.
- **A dupla levou o `CalcularSituacao` para a base, com um dado "limite" e um dado "leitura" comuns:** pode dar a mesma tela, e V3 atende. Pergunte: "o que esse número quer dizer: grau ou rotação? E se o próximo equipamento tiver dois limites?". Não peça para desfazer hoje.
- **O torno não confere o limite no construtor:** V5 atende, porque o pedido do item é a rotação. Peça na hora: a tabela da Parte C tem a regra.
- **`Torno` herda de `Prensa`:** V1 "ainda não". Compila, com um aviso, e o torno ganha uma temperatura que não tem. Leia a frase em voz alta: "todo torno é uma prensa?".
- **`protected set` no lugar de `private set`:** atende, se a dupla souber explicar. O nosso jeito continua sendo pedir pelo método.
- **O nome da propriedade continua `Maquina`, mas o tipo é `Equipamento`:** V6 atende. Peça para renomear: o nome precisa contar a verdade.
- **O triângulo está ao contrário:** V7 "ainda não". Pergunte: "leia de baixo para cima: o equipamento é uma prensa?".
- **O triângulo está certo, mas a caixa da `Prensa` repete o `Nome`:** V7 "ainda não". É rápido: clicar na linha e **Delete**.
- **Só uma pessoa aparece no `git shortlog` com commits de hoje,** mas as duas trabalharam: V8 "ainda não". Veja se o `user.name` do computador é de quem digitou. Não se corrige o histórico.
- **O diagrama ficou para depois:** V7 é conferido no início da Aula 9.

**Exemplos de devolutiva, no computador da dupla:**

| Situação | Ponto forte | Ajuste |
|---|---|---|
| Tudo certo | "O torno entrou, e a ordem nem percebeu." | "O `CalcularSituacao` está nas duas. Dá para pedir a mesma coisa aos dois? Pensem até amanhã." |
| Sobrou o `Nome` na `Prensa` | "A base está completa." | "Leiam o aviso amarelo. Que nome ele diz?" |
| O torno foi copiado da prensa, com temperatura | "As duas peças estão no lugar." | "Torno tem termômetro? O que sobrou aqui?" |

## 6. A dupla: ficha de observação (BE-CS03)

**BE-CS03 — Demonstrar inteligência emocional** (PC p. 49). A ficha é a de ontem. O docente só **anota o que viu ou ouviu**, sem nível e sem adjetivo.

| O que observar | Onde | Dupla | Fato anotado |
|---|---|---|---|
| Cada pessoa disse em voz alta o que ia mudar hoje | AT05, preparação | | |
| Quem digitou ontem lê e pergunta, sem tomar o teclado | AT05, Partes A e B | | |
| Decidiram juntos a tabela "todo equipamento ou só a prensa" | AT05, Parte A | | |
| Numa divergência, os dois falaram antes de decidir | AT05, Partes A e C | | |
| Avisaram o envio e esperaram | AT05, fim da Parte B | | |

Compare com a folha de ontem. **A mudança conta mais do que o ponto de partida.** Quem tomou o teclado ontem e hoje esperou tem um fato bom para anotar.

## 7. Autoavaliação: o semáforo da aula e da dupla (E6)

Instrumento: a página "Fechamento" do caderno (MSEP p. 129). Seis frases e a pergunta sobre a mudança prometida, 6 min, sem nota, **individual**. O docente recolhe, conta os vermelhos das frases 1 a 3 e começa a Aula 9 pela frase com mais vermelhos.

As frases 4 a 6 são as mesmas da Aula 7. Leia as duas folhas da mesma pessoa, a de ontem e a de hoje.

## 8. Observação das atividades de ensino (AT01, AT03, AT04 e AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- previram os -30 de vida do Milo, na AT01;
- escreveram o `Arqueiro` sozinhos, no passo 5 da AT03;
- escreveram a `Nadador` sem ajuda, na Parte A da AT04;
- prenderam o segundo triângulo do lado certo, sem ajuda, na Parte B da AT04;
- fizeram a AT06 e escolheram um nome bom para a classe base.

Se menos da metade da turma escrever o `Arqueiro` sozinha, faça a classe `Torno` da AT05 no projetor, junto com a turma, até o construtor.

## 9. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Dupla | AT05: V1 a V8 (quais "sim") | Ajuste pedido | Usou a AT07? | Diagrama terminado? | Fato anotado (BE-CS03) |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |

| Aluno | AT01: o que retomar | Frase 1, 2 ou 3 em vermelho? | O que disse que ia mudar: mudou? |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
