# Aula 6 — Critérios e instrumentos de avaliação

**BE-A006 · BE-SA1 (Etapa 5: testar e entregar) · Status de produção: Aguardando validação (v0.1, 25/12/2026)**

> **Uso exclusivo do docente. Não distribuir:** este arquivo tem as respostas da prova.

Fundamentos:

- situação-problema (MSEP p. 116) e gameficação (MSEP p. 123);
- funções da avaliação: somativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127), prova prática (MSEP p. 128) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA1 (`../../Situacoes_de_Aprendizagem/BE-SA1.md`, seções 14 a 18).

> A avaliação desta aula é **somativa da SA1**, como está na linha BE-A006 do plano de ensino aprovado: "somativa da SA1 (prova prática) e autoavaliação". Os cinco critérios são registrados hoje. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).** Este material não define nota mínima nem peso.

## 1. Onde cada critério é decidido

| Critério | Tipo | Capacidade | O que já existe | O que decide hoje |
|---|---|---|---|---|
| BE-SA1-CR01 | Dicotômico | BE-CT01 | As classes, feitas nas Aulas 1 a 4 | Parte A: a máquina e a ordem novas entram como **objetos**, sem mexer nas classes nem nos laços |
| BE-SA1-CR02 | Dicotômico | BE-CT01 | A tabela de testes, casos 1 a 14 (Aulas 3 e 4) | Os 14 casos e a Parte B (P1 a P6) |
| BE-SA1-CR03 | Dicotômico | BE-CT02 | A lista D1 a D7 (Aula 5) | Parte D: D1 a D5, no diagrama entregue |
| BE-SA1-CR04 | Gradual | BE-CT03 | Três observações (Aulas 2, 3 e 4) | A leitura do código e a conversa, com a rubrica (seção 4) |
| BE-SA1-CR05 | Gradual | BE-CS02 | Uma observação (Aula 1) e o que você anotou nas Aulas 4 e 5 | Parte C e a conversa, com a rubrica (seção 5) |

O texto dos critérios, como está na BE-SA1:

- **CR01:** "As classes Maquina e OrdemDeServico reúnem os dados e os métodos do assunto, e o programa usa objetos no lugar dos vetores paralelos."
- **CR02:** "Os dados estão protegidos: a tentativa de gravar valor inválido é recusada em todos os casos da tabela de testes."
- **CR03:** "O diagrama mostra classes, atributos, métodos e visibilidade e corresponde ao código entregue."
- **CR04:** "Código limpo: nomes que explicam, métodos curtos e uma responsabilidade por classe (rubrica de 4 níveis)."
- **CR05:** "Pensamento analítico: separa o problema em partes e explica por que cada dado ficou em cada classe (rubrica de 4 níveis)."

## 2. Os dois turnos da prova: os valores certos

Há dois cartões, para vizinhos não terem os mesmos números. Eles estão em `Cartoes_da_Prova_AT05.pdf` e são entregues **só na E4**. As telas são de execuções reais, de 25/12/2026.

#### Turno X

```text
CADASTRO DA OFICINA
Máquina      Limite    Ano   Leitura   Situação           Status
PRENSA-02     80 °C   2015     76 °C   Dentro do limite   Em manutenção
PRENSA-05     95 °C   2019     31 °C   Dentro do limite   Operando
PRENSA-08     70 °C   2012     90 °C   ACIMA DO LIMITE    Em manutenção
PRENSA-11     85 °C   2021     85 °C   Dentro do limite   Operando
Em manutenção: 2

ORDENS DE SERVIÇO
Ordem  Máquina     Serviço                          Status         Técnico
101    PRENSA-02   Trocar o sensor de temperatura   Concluída      Carla Dias
102    PRENSA-05   Trocar a correia do motor        Concluída      Davi Reis
103    PRENSA-08   Lubrificar as guias              Aberta
104    PRENSA-11   Instalar a grade de proteção     Em andamento   Carla Dias
```

#### Turno Y

```text
CADASTRO DA OFICINA
Máquina      Limite    Ano   Leitura   Situação           Status
PRENSA-02     80 °C   2015     76 °C   Dentro do limite   Operando
PRENSA-05     95 °C   2019     31 °C   Dentro do limite   Em manutenção
PRENSA-08     70 °C   2012     90 °C   ACIMA DO LIMITE    Em manutenção
PRENSA-12     75 °C   2023     75 °C   Dentro do limite   Operando
Em manutenção: 2

ORDENS DE SERVIÇO
Ordem  Máquina     Serviço                          Status         Técnico
101    PRENSA-02   Trocar o sensor de temperatura   Concluída      Carla Dias
102    PRENSA-05   Trocar a correia do motor        Em andamento   Davi Reis
103    PRENSA-08   Lubrificar as guias              Em andamento   Carla Dias
104    PRENSA-12   Trocar a mangueira de óleo       Em andamento   Davi Reis
```

Nos dois turnos, a leitura da máquina nova é **igual ao limite dela**. O certo é `Dentro do limite`: acima é só **maior** que o limite (Aula 2).

#### Os testes P1 a P6

| Teste | Turno X | Turno Y | O que deve acontecer |
|---|---|---|---|
| P1 | Limite 151 | Limite 0 | **Recusa:** `Limite inválido na PRENSA-15: 151 °C. Use de 1 a 150.` No Y, `0 °C` |
| P2 | Leitura 150 | Leitura 0 | **Aceita.** No X, `ACIMA DO LIMITE`. No Y, `Dentro do limite` |
| P3 | Leitura -5 | Leitura 151 | **Recusa:** `Leitura inválida na PRENSA-11: -5 °C. Use de 0 a 150.` No Y, PRENSA-12 e `151 °C` |
| P4 | Concluir a 103 | Concluir a 101 | **Recusa:** `A ordem 103 está Aberta. Só uma ordem Em andamento pode ser concluída.` No Y, `A ordem 101 está Concluída` |
| P5 | Iniciar a 104 de novo | Iniciar a 104 de novo | **Recusa:** `A ordem 104 está Em andamento. Só uma ordem Aberta pode ser iniciada.` |
| P6 | Gravar o limite de fora | Gravar o técnico de fora | **Não compila:** CS0272 |

### O que cada erro típico faz

As nove versões abaixo foram compiladas e executadas em 25/12/2026, com o conferidor e com os testes da prova.

| Erro no programa | Casos da tabela | Teste da prova | O que aparece |
|---|---|---|---|
| Limite sem recusa no construtor | 3 e 4 | P1 | Nenhuma mensagem: a tela sai inteira |
| Leitura sem recusa | 5, 6 e 9 | P3 | `-5 °C` ou `151 °C` na tabela |
| `>=` no lugar de `>` na recusa da leitura | 8 | P2, **só no X** | Recusa os 150 °C: "Use de 0 a 150" |
| `set` aberto no limite | 1 | P6, **só no X** | Compila, e a tabela mostra `200 °C` |
| `Concluir` sem a pergunta | 11 | P4 | No X, a 103 vai direto para `Concluída`. No Y, a tela não muda, e **nenhuma mensagem** aparece |
| `Iniciar` sem a pergunta do status | 13 | P5 | O nome de quem fazia o serviço é trocado |
| `Iniciar` aceita o técnico vazio | 12 | — | Só a tabela percebe |
| `set` aberto no status da ordem | 10 | — | Só a tabela percebe |
| `>=` no `CalcularSituacao` | — | **Parte A** | A máquina nova aparece `ACIMA DO LIMITE` |

**Por isso o CR02 usa a tabela e a prova juntas:** nenhuma das duas percebe tudo sozinha.

## 3. Prova prática (AT05, ou AT05 com a AT07)

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT01 (objetos e proteção), BE-CT02 (diagrama), BE-CT03 (código limpo) e BE-CS02 (pensamento analítico). |
| **Como será avaliado** | Individual, durante 80 min da E4. O aluno consulta o próprio projeto, o diagrama, os cadernos, os materiais teóricos e os guias. Não consulta colegas nem pede o código a um assistente de inteligência artificial. O docente passa em cada computador: olha a execução, lê o código e conversa (cerca de 3 min por aluno). |
| **Instrumento** | Prova prática com casos de teste, lista de verificação (MSEP p. 128-133) e duas rubricas de 4 níveis. |
| **Evidência esperada** | O projeto com o commit `Versão entregue da SA1`; o diagrama e a imagem; as folhas da prova; as duas tabelas de testes. |
| **Estratégia de feedback** | Na hora: diga só **qual teste falhou** e o que apareceu, sem dizer a causa. O aluno pode corrigir até o fim da prova. Coletivo na E5. Individual e escrito, por critério, na Aula 7. |
| **Recuperação** | Contínua: a AT03, a AT04 e a própria prova, com correção até o fim do tempo. Paralela: a loja de jogos (seção 8). |

### Lista de verificação

| Critério | Atende quando... | Atende | Não atende |
|---|---|---|---|
| CR01 | A máquina e a ordem novas são objetos, criados com o construtor e postos nos dois vetores de objetos. Não há vetor de texto ou de número para os dados da oficina. A tela da Parte A está certa. | | |
| CR02 | Os 14 casos da tabela e os testes P1 a P6 dão o resultado certo: cada valor inválido é recusado, e cada valor válido é aceito. | | |
| CR03 | D1 a D5 iguais ao código entregue (seção 6). | | |

### O conferidor opcional (`Conferir_SA1.ps1`)

Em poucos segundos, o script:

- executa o programa e mostra a tela;
- aplica os 14 casos **nas classes do aluno**;
- compara cada linha do código com o arquivo do draw.io;
- aponta vetor antigo, número solto, nome curto e método comprido;
- mostra os commits.

Ele trabalha numa **cópia temporária**: não muda o projeto. **Ele não decide o critério.** Serve para sobrar tempo para a conversa. O uso está no Guia do Docente, seção 5.

**Casos de dúvida** (propostas da v0.1, para validação):

- **O critério atendia numa aula e falhou hoje:** vale a versão entregue. Diga qual teste falhou e dê a chance de corrigir.
- **O critério não atendia e hoje atende:** atende. O registro é o de hoje.
- **Só um caso da tabela falha:** CR02 "não atende". O texto do critério diz "em todos os casos". O aluno pode corrigir durante a prova.
- **O programa recusa com outra mensagem:** atende. O que conta é recusar.
- **O programa recusa também um valor válido** (o caso 7, o 8, o 14 ou o P2): CR02 "não atende". A proteção errada impede o trabalho da oficina.
- **A máquina nova aparece `ACIMA DO LIMITE`:** a proteção está certa, e a conta, não. É a tela da Parte A: CR01 "não atende" até corrigir. Pergunte: "85 é maior que 85?".
- **O aluno só tem a classe `Maquina`:** CR01 "não atende", porque o texto pede as duas. Aplique os casos 1 a 9 e guarde o resultado: na recuperação, ele não refaz o que já demonstrou.
- **As classes estão no `Program.cs`, sem as pastas:** CR01 e CR03 podem atender. Nenhum critério da SA1 fala dos arquivos. Escreva na devolutiva.
- **O diagrama está certo, mas a seta está ao contrário ou solta:** CR03 atende. A seta (D6) não está no texto do critério. Escreva na devolutiva.
- **O projeto tem um dado ou um método a mais:** atende, se o diagrama mostra o código **dele**.
- **O aluno pôs os dados da prova dentro da classe** (por exemplo, `if (nome == "PRENSA-11")`): CR01 "não atende". Pergunte: "e a PRENSA-13?".
- **Programa certo, mas sem o commit de entrega:** CR01 a CR05 são conferidos no programa. O commit é feito na hora. Nenhum critério da SA1 fala do envio.
- **O aluno usou o ponto de partida do docente:** os critérios das partes que vieram prontas dependem da **explicação**, na Parte C e na conversa. Quem explica o que o trecho faz e o altera atende.
- **O aluno não tem conta no GitHub (PEN-10) ou a rede caiu:** o commit fica no computador, e o envio é feito depois. Não muda critério nenhum.

## 4. Código limpo: a rubrica (CR04)

**BE-CT03 — Aplicar técnicas de código limpo (*clean code*)** (PC p. 48).

A turma recebe a rubrica **antes** de ser avaliada: ela é o assunto da AT01. Os nomes dos níveis são os mesmos da UC de Lógica.

| Nível | O que se vê no código |
|---|---|
| 4 — Plenamente desenvolvida | As três regras valem no programa inteiro, e a pessoa **explica por que** uma parte ficou assim. |
| 3 — Desenvolvida | As três regras valem, com um ou dois deslizes pequenos: um nome vago, um número solto. Outra pessoa lê e entende. |
| 2 — Em desenvolvimento | Uma das três regras falta no programa, ou os deslizes são muitos. Quem lê precisa perguntar. |
| 1 — Não desenvolvida | Faltam duas ou três regras. Só quem escreveu entende. |

As três regras, do texto do critério:

1. **O nome explica:** a classe, o dado, o método e o número (com `const`).
2. **O método é curto:** faz uma coisa só, e a mesma conta não aparece duas vezes.
3. **A classe tem um assunto só:** cada dado mora na classe a que pertence.

#### Como dar o nível em um minuto

1. **Nomes:** leia os nomes das variáveis no `Program.cs` e o começo de cada método. Há algum `x`, `m1`, `aux`?
2. **Números:** **Ctrl + F** e `150`. Ele só pode aparecer no `const` (e nos testes).
3. **Métodos e classes:** algum método passa da tela? Algum dado está na classe errada?
4. **As duas perguntas que separam o 4 do 3:**
    - "O sensor novo mede até 200 °C. O que você muda? Em quantos lugares?" No código, **um**: o `const`. No diagrama, também um.
    - "Por que a `Maquina` não tem um método `Concluir`?" Porque concluir é assunto da ordem.

#### O que não conta como deslize

- O `Program.cs` comprido: ele cria os objetos e mostra as tabelas, como a turma aprendeu.
- O `i` do laço e o `0` que começa um contador.
- A linha comprida do `Console.WriteLine` da tabela.
- O mesmo formato de `if` com `throw` em dois métodos: as perguntas são diferentes.
- Comentário demais ou de menos.

**Junte as três observações** (Critérios das Aulas 2, 3 e 4, seção 5) antes da aula. Se elas dizem uma coisa e o código de hoje diz outra, vale o código entregue.

## 5. Pensamento analítico: a rubrica (CR05)

**BE-CS02 — Demonstrar pensamento analítico** (PC p. 49), capacidade socioemocional da SA1.

| Nível | Descrição observável |
|---|---|
| 4 — Plenamente desenvolvida | Diz de quem é cada dado e **o que daria errado no outro lugar**. Diante de um dado novo, percebe sozinho quando ele não cabe em nenhuma das classes e propõe outra. |
| 3 — Desenvolvida | Diz de quem é cada dado e por quê. Acerta a classe de um dado novo. Pode precisar de uma pergunta para perceber que falta uma classe. |
| 2 — Em desenvolvimento | Diz onde o dado está, mas só explica com as perguntas do docente. Hesita com um dado novo. |
| 1 — Não desenvolvida | Põe o dado em qualquer classe e não explica, mesmo com as perguntas. |

**Onde ver, hoje:**

| Momento | O que mostra |
|---|---|
| Parte C, questão 1 | O porquê de três dados que já estão no programa |
| Parte C, questão 2 | Três dados novos: um da máquina, um da ordem e **um que não é de nenhuma das duas** (o telefone do técnico) |
| Conversa | "Se eu puser o técnico na `Maquina`, o que acontece quando ela tiver duas ordens?" |
| AT03 e Parte B | Testa uma coisa por vez e escreve o que espera antes de executar |

**Uma ajuda para o nível 2:** pergunte "se eu apagar a ordem 101, esse dado some junto ou continua existindo?". O limite da máquina continua; o serviço some.

- **O nível junta o que você viu na SA1**, e não só a resposta de hoje: use a ficha da Aula 1 (Critérios, seção 5) e as suas anotações das Aulas 4 e 5.
- **Combinado de adequação** (PEN-07): quem responde melhor falando pode fazer a Parte C em voz alta. A anotação do docente vale como resposta.
- **Escrever pouco não baixa o nível.** "É da ordem, porque muda em cada serviço" já é uma explicação completa.

## 6. O diagrama: a lista D1 a D6 (CR03)

A mesma lista da Aula 5 (Critérios da Aula 5, seção 3, com os casos de dúvida). Comece **pelo código** e procure cada linha no desenho.

| Item | Atende quando... | Decide o CR03? |
|---|---|---|
| D1 | Cada classe e cada lista do código tem a sua caixa, com o mesmo nome. | Sim |
| D2 | Todos os dados estão na caixa certa, no formato `nome: tipo`. | Sim |
| D3 | Todos os métodos e o construtor estão na parte de baixo, com o que recebem e o tipo da resposta. | Sim |
| D4 | `+` no que é `public` e `-` no que não é. | Sim |
| D5 | As listas têm «enumeration» e os mesmos valores. | Sim, pelo "corresponde ao código" |
| D6 | A seta está presa nas duas caixas e sai de quem guarda. | **Não** |

**Hoje nenhuma classe precisa mudar.** Então o diagrama certo é o da Aula 5, versão 1. Se o aluno mudou uma classe no ajuste da AT02 ou numa correção, o diagrama e a imagem mudam também.

## 7. Registro da SA1

Preencha com **A** (atende) ou **N** (não atende) nos três primeiros e com o nível (1 a 4) nos dois últimos. Não há dados de alunos neste material.

| Aluno | CR01 | CR02 | CR03 | CR04 (nível) | CR05 (nível) | Turno (X ou Y) | Casos que falharam | Frase do aluno (CR05) | Recuperação |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |

> **Menção ou nota:** a regra de conversão é a do Regimento da unidade (PEN-04, pendente de confirmação). Até lá, o registro fica só nos critérios.

## 8. Recuperação

A BE-SA1, seção 18, prevê: "reconstruir o cadastro com outro tema (biblioteca ou loja de jogos), em passos menores, até o critério não atingido ser demonstrado (MSEP p. 157)". O tema escolhido é a **loja de jogos**: a biblioteca já foi usada na verificação do Material Teórico da Aula 5.

| Critério não atendido | O que o aluno faz | O que ele recebe |
|---|---|---|
| CR01 | Parte 1: trocar os vetores por `Jogo` e `Pedido` | `Loja_Vetores` |
| CR02 | Parte 2: proteger as classes e preencher a tabela R1 a R8 | `Loja_PartidaDaParte2`, se não fez a Parte 1 |
| CR03 | Parte 3: desenhar as duas classes e a lista | `Loja_Diagrama_inicio.drawio`, e `Loja_ParaDesenhar`, se não fez a Parte 2 |
| CR04 nos níveis 1 ou 2 | Parte 4: arrumar um código que funciona, mas ninguém entende | `Loja_CodigoSujo`, se não fez a Parte 1 |
| CR05 nos níveis 1 ou 2 | Parte 5: "de quem é este dado?", por escrito e em conversa | Só a folha |

- **Material do aluno:** `Recuperacao_SA1_Loja_de_Jogos.md` (e PDF) e a pasta `Recuperacao_SA1`. Entregue só a quem precisa e **só as partes marcadas**: a partida de cada parte contém a resposta da anterior.
- **Solução:** `../Material_do_Docente/Gabaritos/Gabarito_Aula_006.md`, seção 9.
- **Quando:** as datas são combinadas com o aluno e seguem o Regimento e o calendário da escola (PEN-04). Este material não define data.
- **Registro:** o resultado da recuperação substitui o "não atende" do critério recuperado, com a data anotada.

## 9. AT01 — O jogo da rubrica (gameficação)

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT03: reconhecer as três regras no código de outra pessoa. |
| **Como será avaliado** | Em equipes de quatro. Cada pessoa defende uma carta; a equipe decide o nível. |
| **Instrumento** | O quadro da AT01, no caderno. O placar é **só do jogo**: não vira nota nem menção (MSEP p. 123). |
| **Evidência esperada** | O nível de cada carta com a linha que prova. |
| **Estratégia de feedback** | Imediato: "em que linha está isso?". |
| **Recuperação** | Contínua: a AT02 usa a mesma rubrica no código do próprio aluno. |

Respostas: **A = 2, B = 4, C = 1, D = 3** (Gabarito, seção 1). O docente anota só **quantas equipes** acertaram os quatro níveis. Se forem menos da metade, volte à tabela da rubrica antes da AT02.

## 10. AT02 a AT04 — O ensaio antes da prova

Formativa, sem registro individual.

| Atividade | O que observar | Se não acontecer |
|---|---|---|
| AT02 | O aluno mostra a linha que prova o nível | Pergunte: "leia esse nome em voz alta. O que ele guarda?" |
| AT03 | Escreve o que espera **antes** de executar | Cubra a tela com a mão: "o que vai acontecer?" |
| AT04 | Quem está no VAR escreve o que viu, sem corrigir | "Que caso você testou? O que apareceu?" |

**A nota do VAR não existe.** A folha do colega é uma ajuda para o dono do programa. Não use a coluna do VAR no registro.

## 11. Autoavaliação da SA1 (E5)

Instrumento: `../Atividades/Autoavaliacao_SA1.md` (MSEP p. 129). Individual, no papel, 10 min, depois da correção. Não entra no resultado. O docente compara com o registro e usa as diferenças na devolutiva da Aula 7. Exemplo: o aluno marcou "sei sozinho" na recusa, mas o caso 12 falhou.
