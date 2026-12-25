# Aula 5 — Critérios e instrumentos de avaliação

**BE-A005 · BE-SA1 (Etapa 4) · Status de produção: Aprovado (v0.1, 25/12/2026)**

Fundamentos:

- situação-problema (MSEP p. 116);
- funções da avaliação: diagnóstica e formativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- diagnóstico e mediação na prática docente (MSEP p. 152);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA1 (`../../Situacoes_de_Aprendizagem/BE-SA1.md`, seções 14 a 18).

> A avaliação desta aula é **formativa**, como está na linha BE-A005 do plano de ensino aprovado. O instrumento é a **lista de verificação do diagrama**. Nenhum critério da SA1 é fechado hoje: o resultado de cada um é registrado na Aula 6. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA1 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 5) | Quando é avaliado |
|---|---|---|---|---|
| BE-SA1-CR01 | Dicotômico | BE-CT01 | O diagrama deixa as duas classes à vista. Quem não terminou a `OrdemDeServico` na Aula 4 termina antes de desenhar | Entrega (Aula 6) |
| BE-SA1-CR02 | Dicotômico | BE-CT01 | Não aparece. As duas tabelas de testes voltam na Aula 6 | Entrega (Aula 6) |
| BE-SA1-CR03 | Dicotômico | BE-CT02 | **Primeira verificação, formativa:** a lista D1 a D7 | Entrega (Aula 6) |
| BE-SA1-CR04 | Gradual | BE-CT03 | Não está na linha desta aula. Se um nome ruim aparecer na revisão, anote | Nível na Aula 6 |
| BE-SA1-CR05 | Gradual | BE-CS02 | Não está na linha desta aula. A frase "a seta sai daqui **porque**..." mostra o raciocínio: se algo chamar a atenção, anote | Nível na Aula 6 |

O texto do BE-SA1-CR03 é: "O diagrama mostra classes, atributos, métodos e visibilidade e corresponde ao código entregue."

**O que decide o CR03 na Aula 6.** As quatro palavras do critério são os itens **D1** (classes), **D2** (atributos), **D3** (métodos) e **D4** (visibilidade), sempre iguais ao código. O **D5** (as listas) faz parte do "corresponde ao código". O **D6** (a seta) é do conhecimento 4.8 e **não está no texto do critério**: é ensinado e corrigido, mas sozinho não reprova o CR03. O **D7** é a evidência pedida na BE-SA1 (seção 16): "Arquivo do diagrama e a imagem exportada".

## 2. AT01 — Retomada

| Item | Descrição |
|---|---|
| **O que será avaliado** | O que ficou da Aula 4: achar uma classe pelo nome do arquivo, a lista fechada, a ficha dentro da ficha, a recusa fora de hora. |
| **Como será avaliado** | Em duplas, 6 min. O docente passa atrás de quem está no código e observa o caminho. |
| **Instrumento** | A folha da AT01. **Sem nota e sem menção** (MSEP p. 125). |
| **Evidência esperada** | As cinco respostas e a frase do fim. |
| **Estratégia de feedback** | Imediato: a dupla compara as colunas. Depois, a decisão da tabela abaixo. |
| **Recuperação** | O Material Teórico da Aula 4 (seções 7 a 11) é o material de retomada. |

**O que fazer com o resultado:**

| Se mais de um terço das pessoas A... | Faça ainda hoje |
|---|---|
| abriu os arquivos um por um até achar a `Banda` | Mostre o Gerenciador de Soluções: "o nome do arquivo responde" |
| respondeu "o nome", na pergunta 3 | Leia a linha `public Banda Banda` em voz alta: "o tipo é `Banda`, e não `string`" |
| contou os métodos sem o construtor | Aponte o construtor: "ele também tem parênteses, e recebe dados" |
| não achou a recusa, na pergunta 5 | Abra o `Encerrar` no projetor e leia o `if` |

## 3. Lista D1 a D7 da AT05

| Item | Descrição |
|---|---|
| **O que será avaliado** | O diagrama de classes do cadastro, igual ao código (BE-CT02). |
| **Como será avaliado** | Três vezes: pelo próprio aluno, por um colega (Parte C) e pelo docente (cerca de 2 min por aluno, durante a E7). |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133. |
| **Evidência esperada** | `Diagrama_de_Classes.drawio` e `.png` na pasta `Diagramas`; a coluna "Colega" preenchida; o `git log --oneline`. |
| **Estratégia de feedback** | Primeiro, o do colega: ele aponta e não corrige. Depois, o docente faz uma pergunta por item que falta. |
| **Recuperação** | Contínua: a AT07 durante a aula. O que faltar é a primeira coisa da Aula 6, **antes** da entrega (BE-SA1, seção 18). |

**Procedimento de conferência.**

1. **Comece pelo código.** Abra `Maquina.cs` e `OrdemDeServico.cs` ao lado do diagrama. Quem começa pelo desenho não acha o que **falta**.
2. **Conte** (D2 e D3). No projeto do gabarito são 6 e 6 na `Maquina` e 5 e 4 na `OrdemDeServico`. No projeto do aluno podem ser outros números: vale o código dele.
3. **Aponte o `const`** (D4). Pergunte: "por que esta linha tem o menos?".
4. **Aponte uma linha do código e peça a do diagrama** (D2 e D3). Sugestão: a primeira linha do `Iniciar`.
5. **Pergunte pela seta** (D6): "quem guarda quem? Em que linha do código está isso?". Depois arraste a caixa `Maquina`: a seta vai junto?
6. **Abra a pasta `Diagramas`** (D7). O PNG é o do desenho de agora ou de antes da correção?

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| D1 | Cada classe e cada lista do código tem a sua caixa, com o mesmo nome. | | |
| D2 | Todos os dados estão na caixa certa, no formato `nome: tipo`, iguais ao código. | | |
| D3 | Todos os métodos e o construtor estão na parte de baixo, com parênteses, com o que recebem e, se respondem, o tipo da resposta. | | |
| D4 | O sinal é `+` no que é `public` e `-` no que não é. | | |
| D5 | As listas têm «enumeration» e os mesmos valores, na mesma ordem. | | |
| D6 | A seta está presa nas duas caixas e sai de quem guarda. | | |
| D7 | O `.drawio` e o `.png` estão na pasta `Diagramas`, no commit, e foram enviados ao GitHub, ou o envio foi combinado. | | |

**Casos de dúvida** (propostas da v0.1, aprovadas em 25/12/2026):

- **O projeto do aluno é diferente do gabarito,** com um método a mais ou outro nome: atende, se o diagrama mostra o código **dele**.
- **O dado e o método estão em outra ordem:** D2 e D3 atendem. A ordem não muda o que existe.
- **Faltou só o `const`:** D2 "ainda não". Pergunte: "tudo o que a classe guarda está no desenho?".
- **Pôs `: void` no fim do método:** D3 atende. Não é erro na UML; o combinado da aula é não escrever. Avise e siga.
- **Escreveu só o tipo no que o método recebe,** `Iniciar(string)`: D3 "ainda não". O combinado é `nome: tipo`.
- **Pôs `= 150` no fim do `const` ou não pôs:** as duas formas atendem.
- **Desenhou uma seta da classe para a lista:** D6 atende, se a seta entre as duas classes estiver certa. Pergunte: "o tipo já não diz isso?".
- **Apagou o dado `Maquina: Maquina` porque a seta já mostra:** alguns livros fazem assim. Aqui o combinado é mostrar os dois, para o desenho ficar igual ao código. D2 "ainda não", com a explicação de que é um combinado da turma.
- **Os números da seta sumiram ou estão trocados:** D6 atende, se o lado estiver certo. Peça para corrigir. Escolher os números não é cobrado hoje.
- **O nome da lista está certo, mas sem «enumeration»:** D5 "ainda não".
- **O valor da lista está com acento,** `Concluída`: D5 "ainda não". No código é `Concluida`.
- **Desenhou à mão ou em outra ferramenta:** D1 a D6 podem ser conferidos do mesmo jeito. D7 pede o arquivo editável e a imagem; combine a passagem para o draw.io.
- **O PNG é de antes da correção:** D7 "ainda não". Exporte de novo, com o mesmo nome.
- **O aluno terminou só a `Maquina`:** D1 "ainda não". A `OrdemDeServico` é a primeira coisa da Aula 6.

**Exemplos de devolutiva em voz baixa, no computador do aluno:**

| Situação | Ponto forte | Ajuste |
|---|---|---|
| Tudo certo | "Dá para entender o seu projeto sem abrir nenhum arquivo." | "Se amanhã você mudar um método, o que mais precisa mudar?" |
| Diagrama bonito, com um método a menos | "As caixas estão muito claras." | "Leia o `OrdemDeServico.cs` em voz alta e ponha o dedo em cada linha do desenho." |
| Seta ao contrário | "Você prendeu a seta nas duas caixas." | "Qual das duas tem um dado do tipo da outra?" |

## 4. AT02 — Monte o diagrama

A dinâmica de grupo serve para introduzir um assunto e precisa ter objetivo claro (MSEP p. 121). Aqui o objetivo é um só: **traduzir** uma linha do código para uma linha da caixa.

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT02: escolher a tira certa para cada linha e explicar por que as outras não servem. |
| **Como será avaliado** | Em grupos de quatro. O docente passa pelas mesas e ouve quem confere. |
| **Instrumento** | O diagrama na mesa e a tabela das intrusas. Sem nota. |
| **Evidência esperada** | As quatro intrusas: `+ string: Nome`, `+ Autor: string`, `- Narrar(): string` e `+ MarcarGol: int`. A seta sai do `Gol`. |
| **Estratégia de feedback** | Imediato: o grupo compara a mesa com o projetor. |
| **Recuperação** | Contínua: as peças de papel ficam na sala para quem precisar delas na AT03. |

## 5. Autoavaliação: o semáforo da aula (E8)

Instrumento: a página "Semáforo da aula" do caderno (MSEP p. 129). Cinco frases, 4 min, sem nota. O docente recolhe e conta os vermelhos de cada frase. A Aula 6 começa pela frase com mais vermelhos.

## 6. Observação das atividades de ensino (AT03, AT04 e AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- pegaram o ritmo do draw.io (Enter, Ctrl + Enter, F2) até o fim da Parte A da AT03;
- prenderam a seta do lado certo na primeira tentativa, na Parte C da AT03;
- acharam o método que faltava (D3), na AT04: é o erro mais difícil, porque é uma ausência;
- fizeram a AT06 sem copiar a ordem do diagrama para o C\#.

Se menos da metade da turma terminar a caixa `Missao` no tempo, o docente faz a lista no projetor, junto com a turma.

## 7. BE-NP1a: a devolutiva

A atividade não presencial entregue na Aula 3 tem devolutiva **hoje**. O instrumento é a lista N1 a N6 (Critérios da Aula 3, seção 8). É formativa.

| Quando | O que fazer |
|---|---|
| E3, "O seu desenho" (6 min) | Passe pelas mesas e veja o desenho de cada um: é o item **N5**. O aluno transforma uma das classes em caixa de diagrama |
| E7, durante o desafio | Abra o projeto de quem falta, peça a recusa e diga **um ponto forte e um ajuste**. Cerca de 3 min por aluno |
| E8 | Diga em voz alta o que a turma fez bem, sem citar nomes |

- **Não dá tempo de ver todos hoje?** Comece por quem você não viu na Aula 4. O que faltar vai por escrito, no repositório ou no caderno.
- **Quem não entregou:** combine o prazo e verifique o motivo. Falta de computador ou de internet é resolvida com horário no laboratório ou na biblioteca, combinado com a coordenação.
- O registro das horas não presenciais depende da unidade (PEN-09).

## 8. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | AT01: o que retomar | AT05: D1 a D7 (quais "sim") | Ajuste pedido | Usou a AT07? | NP1a: N1 a N6 e devolutiva |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |
