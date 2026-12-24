# Aula 16 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA3 — Monitor de turno: histórico de leituras das prensas**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `LOG\Aula16` para os arquivos de hoje. O Monitor de Turno continua em `LOG\SA3_MonitorDeTurno`.

Nome: ______________________________________ Data: \_\_\_\_/\_\_\_\_/\_\_\_\_\_\_

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Jogo: que nível é este código? | Equipes de quatro, com as cartas | 15 min | E2 |
| AT02 | O meu código na rubrica e o último ajuste | Individual, no Visual Studio e no Terminal | 15 min | E2 |
| AT03 | O meu roteiro de 5 minutos | Individual, com o turno que você recebeu | 13 min | E3 |
| AT04 | A apresentação | Em bancas de quatro | 35 min | E3 |
| AT05 | **Prova prática da SA3** | Individual | 80 min | E4 |
| AT06 | Complementar: quem é o cestinha? | Individual | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 em passos menores | Individual, com o docente | 80 min | No lugar do enunciado da AT05, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- `Atividades/Cartas_da_Rubrica_AT01.pdf`: as cartas do jogo;
- pasta `Codigo_Fonte`:
    - `Arquivos_CSV`, com as pastas `banca_1` a `banca_4`: um turno para cada pessoa da banca;
    - `AT06_Cestinha`: o ponto de partida da AT06;
- o turno da prova (`leituras_turno.csv`): só na hora da AT05.

**O que você precisa ter hoje:** o seu Monitor de Turno, no computador e no GitHub, e a folha do portfólio.

---

## AT01 — Jogo: que nível é este código?

- **Contextualização:** quatro pessoas fizeram o mesmo programa, a média de pontos no basquete. Os quatro mostram **a mesma tela**. Mas um deles você entende em um minuto, e outro, só quem escreveu.
- **Objetivo:** usar a rubrica de código limpo e provar o nível com uma linha do código.
- **Tempo estimado:** 15 min (rubrica 4, jogo 8, conferência 3).
- **Recursos:** as quatro cartas; Material Teórico, seção 3.
- **Conhecimentos envolvidos:** 3.8 Técnicas de código limpo (*clean code*) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB11 — Aplicar técnicas de código limpo (*clean code*) (PC p. 30).
- **Requisitos:** as três regras da Aula 14.
- **Entregáveis:** o quadro preenchido.
- **Critérios de avaliação:** formativa, sem nota. O placar é só do jogo.
- **Evidências esperadas:** o nível de cada carta com a linha que prova.

#### Como se joga

1. Cada pessoa da equipe fica com **uma carta**: A, B, C ou D.
2. **3 minutos em silêncio.** Procure, na sua carta: um nome que não diz nada, um número solto e um bloco repetido.
3. **2 minutos.** Cada um mostra o que achou. A equipe pergunta: "em que linha está?".
4. **3 minutos.** A equipe decide o nível de cada carta e preenche o quadro. **Cada nível aparece uma vez só.** Para o nível 4, considere que quem escreveu explicou as escolhas.

| Carta | O nome diz o que é? | Sem número mágico? | Sem bloco repetido? | Nível (1 a 4) | A linha que prova |
|---|---|---|---|---|---|
| A | | | | | |
| B | | | | | |
| C | | | | | |
| D | | | | | |

**Pontos:** 2 por nível certo e 1 pela linha que prova. O total é 12.

**Depois do jogo.** A meta mudou de 15 para 18 pontos. Em quantas linhas você mexe na carta B? \_\_\_\_ E na carta C? \_\_\_\_

---

## AT02 — O meu código na rubrica e o último ajuste

- **Contextualização:** agora a carta é o seu programa. Este é o último ajuste antes de mostrar o Monitor para outras pessoas.
- **Objetivo:** dizer o nível do próprio código, melhorar um ponto e enviar.
- **Tempo estimado:** 15 min (explicação 2, Parte A 4, Parte B 9).
- **Recursos:** Visual Studio; Terminal; a folha do portfólio; Material Teórico, seções 3, 4 e 10; Guia do Visual Studio, seções 21 e 23; Guia do Git, seção 23.
- **Conhecimentos envolvidos:** 3.8 Técnicas de código limpo (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB11 — Aplicar técnicas de código limpo (*clean code*); LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** o Monitor de Turno aberto; o repositório no GitHub (Aula 15).
- **Entregáveis:** o quadro da Parte A; um commit de ajuste no GitHub.
- **Critérios de avaliação:** formativa. O ajuste não muda a tela do programa, e o commit está no site.
- **Evidências esperadas:** o quadro; o commit.

#### Parte A — O meu nível, hoje (4 min)

| Regra | Está certo no programa inteiro? | Se não, a linha do deslize |
|---|---|---|
| 1. O nome diz o que é | ( ) Sim ( ) Não | |
| 2. Sem número mágico (procure `70` e `150` com **Ctrl + F**) | ( ) Sim ( ) Não | |
| 3. Método curto, sem bloco repetido | ( ) Sim ( ) Não | |

O meu nível hoje: ( ) 4 ( ) 3 ( ) 2 ( ) 1

#### Parte B — O último ajuste (9 min)

1. Escolha **um** ajuste: o que o docente escreveu na sua folha do portfólio, na Etapa 4, ou um deslize da Parte A. O que você vai mudar?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

2. Mude, salve e execute a opção 4. A tela continua igual? ( ) Sim ( ) Não. Se mudou, desfaça com **Ctrl + Z** e tente de novo.
3. Grave e envie. A mensagem do commit diz o que mudou. Escreva a sua: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Confira no site: o commit apareceu? ( ) Sim ( ) Não
5. Escreva a data em "Ajuste feito em", na folha do portfólio.

Não há nada para ajustar? Mostre ao docente a linha que prova o nível 3 ou 4 e siga.

---

## AT03 — O meu roteiro de 5 minutos

- **Contextualização:** a supervisão marcou uma reunião rápida. Você tem 5 minutos para mostrar o Monitor e dizer o que aconteceu no turno.
- **Objetivo:** executar o Monitor com um turno novo, achar o que importa e preparar a apresentação.
- **Tempo estimado:** 13 min (Parte A 4, Parte B 4, Parte C 5).
- **Recursos:** Visual Studio; a pasta `Arquivos_CSV` da Aula 16; Material Teórico, seções 5 a 7.
- **Conhecimentos envolvidos:** 3.7 Matrizes e 5 Manipulação de arquivos (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** ter visto a apresentação do docente.
- **Entregáveis:** o roteiro preenchido.
- **Critérios de avaliação:** formativa. O achado tem o quê, onde ou quando, e o que olhar.
- **Evidências esperadas:** o roteiro.

#### Parte A — O turno que eu recebi (4 min)

O meu número na banca: ( ) 1 ( ) 2 ( ) 3 ( ) 4

1. Copie o `leituras_turno.csv` da pasta com o seu número (`banca_1` a `banca_4`) **por cima** do arquivo do projeto, ao lado do `Program.cs`.
2. Execute a opção 4 e copie os números:

| | Média | Alertas | Maior valor da linha |
|---|---|---|---|
| P-03 | | | |
| P-07 | | | |
| P-09 | | | |

Alertas por hora: \_\_\_ \_\_\_ \_\_\_ \_\_\_ Total: \_\_\_ Linhas ignoradas: \_\_\_

#### Parte B — O achado (4 min)

Marque o que é verdade na sua tabela:

( ) Uma linha é diferente das outras: o assunto é aquela máquina.

( ) Uma coluna é diferente das outras: o assunto é aquela hora.

( ) A média esconde um valor alto.

( ) A temperatura está subindo a cada hora.

( ) Falta um dado.

**A minha frase** (o quê, onde ou quando, e o que olhar):

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte C — O roteiro (5 min)

Uma linha para cada minuto. Você **pode ler** durante a apresentação. O minuto 1 começa com a frase que você trouxe da Aula 15.

| Minuto | Bloco | O que vou dizer | O que vou mostrar |
|---|---|---|---|
| 1 | O problema | O meu programa ajuda a supervisão a | Nada: olho para a banca |
| 2 | O programa | | A opção 4 |
| 3 | O achado | | |
| 4 | O código | | O método \_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| 5 | O repositório | | O README e os commits |

Deixe abertos: o programa, o método que você escolheu e a página do repositório. Aumente a letra com **Ctrl + roda do mouse**.

---

## AT04 — A apresentação

- **Contextualização:** na indústria, quem fez mostra o sistema funcionando para quem vai usar. Hoje a sua banca é a supervisão.
- **Objetivo:** apresentar o Monitor em 5 minutos e responder a uma pergunta; ouvir e ajudar três colegas.
- **Tempo estimado:** 35 min (formar as bancas 3, quatro rodadas de 7, fechamento 4).
- **Recursos:** o seu roteiro; o programa aberto; o cronômetro na tela; a ficha da banca (página seguinte).
- **Conhecimentos envolvidos:** 3.5 Laços de repetição (PC p. 29); 3.7 Matrizes, 3.8 Técnicas de código limpo e 5 Manipulação de arquivos (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** o roteiro da AT03.
- **Entregáveis:** a ficha da banca preenchida pelos colegas.
- **Critérios de avaliação:** a apresentação é evidência da SA3. **Falar bem não é critério**: falar baixo, ler ou ficar nervoso não muda nada.
- **Evidências esperadas:** a ficha da banca.

#### Os papéis

A banca vai até o computador de quem apresenta. Na rodada seguinte, todos mudam de computador e de papel.

| Papel | O que faz |
|---|---|
| Apresenta | Entrega o caderno, aberto na ficha, para quem anota. Fala por 5 minutos |
| Marca o tempo | Mostra a mão aberta quando faltar 1 minuto. Anota o tempo |
| Pergunta | Faz **uma** pergunta sobre o programa |
| Anota | Escreve na ficha o achado, a pergunta e a resposta |

#### Cada rodada, 7 minutos

1. **5 minutos:** a apresentação. Ninguém interrompe.
2. **1 minuto:** a pergunta e a resposta. "Não sei, vou olhar" também é resposta.
3. **1 minuto:** cada um da banca escreve um ponto forte na ficha e devolve o caderno.

Banca de três pessoas: quem pergunta também anota.

Prefere apresentar só para o docente? Combine **antes** da rodada 1.

<div style="break-before: page"></div>

## Ficha da banca

Quem preenche é a banca. O caderno volta para quem apresentou.

| Campo | Escreva aqui&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|
| Quem apresentou | |
| Turno (1 a 4) e tempo que durou | |
| O achado que a banca ouviu | |
| A pergunta | |
| A resposta | |

**Mostrou:**

( ) o problema ( ) o programa executando ( ) o achado ( ) um método ( ) o repositório

#### Um ponto forte de cada pessoa da banca

Diga o que você **viu**. Exemplo: "o aviso da linha com defeito mostra o número da linha".

| Quem escreveu | Ponto forte&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|
| | |
| | |
| | |

<div style="break-before: page"></div>

## AT05 — Prova prática da SA3

Nome: ______________________________________ Data: \_\_\_\_/\_\_\_\_/\_\_\_\_\_\_

- **Contextualização:** o coletor gravou um turno que ninguém viu ainda. A supervisão vai receber o seu programa hoje e quer ter certeza de que ele não erra e não para.
- **Objetivo:** executar, conferir, explicar e entregar o Monitor de Turno.
- **Tempo estimado:** 80 min (Partes A, B, C e D, 20 min cada).
- **Recursos:** o seu projeto; o arquivo do turno da prova; Visual Studio; Terminal; calculadora.
- **Conhecimentos envolvidos:** 3.5 Laços de repetição (PC p. 29); 3.6 Vetores, 3.7 Matrizes, 3.8 Técnicas de código limpo e 5 Manipulação de arquivos (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB03 e LOG-CB09 (PC p. 29); LOG-CB10, LOG-CB11, LOG-CB14 e LOG-CS04 — Demonstrar autonomia (PC p. 30).
- **Requisitos:** o Monitor de Turno com as etapas que você concluiu.
- **Entregáveis:** as folhas da prova; o commit `Versão entregue da SA3` no GitHub; a folha do portfólio.
- **Critérios de avaliação:** os seis critérios da SA3 (LOG-SA3-CR01 a CR06), no fim da prova.
- **Evidências esperadas:** o programa executando; o `relatorio_turno.txt`; as respostas; o repositório.

**Regras.** Individual. **Pode consultar:** o seu repositório, o caderno, o Material Teórico, os exemplos e os guias. **Não pode:** colega nem assistente de inteligência artificial. O docente vai passar no seu computador, executar os testes e fazer duas ou três perguntas. Se um teste falhar, você pode corrigir até o fim do tempo.

O meu turno: ( ) X ( ) Y

#### Parte A — O turno novo (20 min)

1. Copie o `leituras_turno.csv` que o docente entregou por cima do arquivo do projeto. **Não execute ainda.**
2. Abra o arquivo e ache a linha com defeito. É a linha \_\_\_\_\_\_, da prensa \_\_\_\_\_\_\_\_.
3. Faça **essa prensa** à mão:

| Hora 1 | Hora 2 | Hora 3 | Hora 4 | Soma | Quantas chegaram | Média | Alertas |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

4. Agora execute a opção 4 e copie a tela:

| | Hora 1 | Hora 2 | Hora 3 | Hora 4 | Média | Alertas |
|---|---|---|---|---|---|---|
| P-03 | | | | | | |
| P-07 | | | | | | |
| P-09 | | | | | | |
| Alertas | | | | | | Total: |

5. A média e os alertas que você fez à mão são iguais aos da tela? ( ) Sim ( ) Não. Se não, onde está o erro?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

6. Abra o `relatorio_turno.txt`. Ele tem o mesmo turno da tela? ( ) Sim ( ) Não
7. Qual prensa a manutenção olha primeiro? Por quê?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — Casos difíceis (20 min)

Escreva o que **deve** acontecer antes de executar.

| Teste | O que fazer | O que deve acontecer | Aconteceu? |
|---|---|---|---|
| P1 | No menu, digite `b` | | ( ) Sim<br>( ) Não |
| P2 | Opção 1. Na quantidade, digite `quatro`, `9` e depois `4` | | ( ) Sim<br>( ) Não |
| P3 | Temperaturas, nesta ordem: `69,9`, `70,0`, `erro`, `151`, `85,5`, `60,6` | Quantas são recusadas? \_\_\_ | ( ) Sim<br>( ) Não |
| P4 | Opção 2: o resumo dessas 4 leituras | Média \_\_\_\_\_\_ Máxima \_\_\_\_\_\_ Mínima \_\_\_\_\_\_ Alertas \_\_\_ | ( ) Sim<br>( ) Não |
| P5 | No código, troque o nome na variável `arquivo` para `leituras_manha.csv` e escolha 4 | | ( ) Sim<br>( ) Não |

**Depois do P5, volte o nome para `leituras_turno.csv`** e execute a opção 4 mais uma vez.

Algum teste falhou? Qual, e o que você mudou no código?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte C — Explicar o código (20 min)

Responda olhando o **seu** programa.

**1.** O laço que lê as linhas do arquivo começa em 1, e não em 0. Por quê? Quantas vezes ele repete com o arquivo de hoje?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**2.** Uma leitura não chegou. Que linha do seu programa não deixa o zero entrar na média? Copie a linha.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

O que aconteceria com a média sem essa linha? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**3.** Escolha **um** método seu:

| Nome do método | O que recebe | O que faz | O que devolve |
|---|---|---|---|
| | | | |

Por que esse trecho virou um método? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**4.** Conte uma vez em que você travou, em qualquer aula da SA3:

| Onde travei | Onde procurei | O que decidi |
|---|---|---|
| | | |
| | | |

#### Parte D — Entregar (20 min)

1. No comentário do começo do programa, confira o seu nome e escreva `Entrega da SA3 (Aula 16)`.
2. Salve tudo, execute a opção 4 e confira que a tela é a da Parte A.
3. No Terminal, na pasta do repositório: veja o que mudou, prepare, grave com a mensagem `Versão entregue da SA3` e envie. Escreva os quatro comandos que você usou:

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

4. Confira no site:

| Conferência | Sim |
|---|---|
| O commit `Versão entregue da SA3` está no alto da lista | |
| Há commits das quatro etapas | |
| O README aparece na primeira página | |
| O `git status` diz `nothing to commit` | |

5. Na folha do portfólio, complete a Etapa 4 e entregue com estas folhas.

#### Os critérios (LOG-SA3)

| Critério | O que o docente vai conferir |
|---|---|
| CR01 | Usa laço de repetição para validar a entrada e para percorrer as leituras, sem repetir blocos de código |
| CR02 | Armazena as leituras em vetor e a tabela em matriz e calcula média, máxima, mínima e totais corretamente nos dados de teste |
| CR03 | Lê o CSV e grava o relatório; trata arquivo ausente e linha inválida sem encerrar de forma abrupta |
| CR04 | Código limpo: nomes significativos, métodos curtos com uma responsabilidade e sem números mágicos (rubrica) |
| CR05 | O repositório remoto no GitHub tem README e commits correspondentes às quatro etapas |
| CR06 | Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica) |

<div style="break-before: page"></div>

## AT06 — Complementar: quem é o cestinha?

- **Contextualização:** a tabela do basquete mostra a média de cada um. O treinador quer que o programa diga, sozinho, quem é o cestinha: a pessoa com a **maior média**.
- **Objetivo:** escrever um método que percorre a tabela e devolve quem tem a maior média.
- **Tempo estimado:** 15 min.
- **Recursos:** Visual Studio; `Codigo_Fonte/AT06_Cestinha`; Material Teórico da Aula 10, seção 8 (o maior valor), e da Aula 14, seção 6 (o método).
- **Conhecimentos envolvidos:** 3.5 Laços de repetição (PC p. 29); 3.7 Matrizes e 3.8 Técnicas de código limpo (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB10 — Utilizar vetores e matrizes na elaboração do programa; LOG-CB11 — Aplicar técnicas de código limpo (*clean code*) (PC p. 30).
- **Requisitos:** a AT05 terminada e conferida.
- **Entregáveis:** o programa executando; as respostas.
- **Critérios de avaliação:** formativa, sem nota. O método usa o `CalcularMedia` que já existe, sem copiar a conta.
- **Evidências esperadas:** a tela com o nome do cestinha.

#### Enunciado

1. Copie a pasta `AT06_Cestinha` para `LOG\Aula16`, **fora** do repositório do Monitor, e abra o projeto.
2. No fim do programa, escreva o método `AcharCestinha`. Ele recebe a tabela e devolve o **número** de quem tem a maior média.
3. Depois do laço que mostra as médias, chame o método e mostre `Cestinha: ` com o nome.
4. **Teste 1:** execute. Quem é o cestinha? \_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. **Teste 2:** troque os pontos da Bia para 30, 30 e 30 e execute de novo. Mudou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. **Pergunta:** o método devolve um número, e não o nome. O que dá para mostrar com o número que não daria só com o nome?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT07 — Apoio: roteiro da AT05 em passos menores

- **Contextualização:** se o seu Monitor não está completo, ou se você precisa de passos menores, siga este roteiro com o docente. Você mostra e entrega **até onde o seu programa vai**.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 80 min, no lugar do enunciado da AT05. As respostas são escritas nas folhas da AT05.
- **Recursos:** os da AT05.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05, com as partes que o seu programa tem.
- **Critérios de avaliação:** os mesmos da AT05. O que faltar hoje entra na recuperação, com um caso novo.
- **Evidências esperadas:** as mesmas da AT05.

#### Passo 1 — O que já funciona?

Execute e marque:

| Etapa | Pergunta | Funciona? |
|---|---|---|
| 1 | O menu volta depois de cada opção? A opção 1 recusa 9 leituras e 151 graus? | ( ) Sim ( ) Não |
| 2 | A opção 2 mostra média, máxima, mínima e alertas? A opção 3 mostra a lista? | ( ) Sim ( ) Não |
| 3 | A opção 4 lê o arquivo, avisa a linha com defeito e grava o relatório? | ( ) Sim ( ) Não |
| 4 | O repositório no site tem o README? | ( ) Sim ( ) Não |

Faça primeiro as partes das etapas com **Sim**. Depois, volte para a primeira com **Não**.

#### Passo 2 — A conta à mão (Parte A)

1. Abra o arquivo do turno. Leia linha por linha até achar uma que não tem número na temperatura. Conte a primeira linha, a do cabeçalho, como linha 1.
2. Anote o nome da prensa. Procure as **outras** linhas com o mesmo nome: são as leituras que chegaram.
3. Some essas leituras. Divida pela **quantidade** delas.
4. Conte quantas são 70,0 **ou mais**.

#### Passo 3 — A tabela (Parte A)

Copie o arquivo por cima do que está no projeto. Execute e escolha 4. A sua tela deve ter este formato. Os números são os do seu turno:

```text
Arquivo leituras_turno.csv: 12 leituras.
Linha __ ignorada: ____;_;_____;___
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       __,_    __,_    __,_    __,_    __,_        _
P-07       __,_    __,_    __,_    __,_    __,_        _
P-09       __,_    __,_    __,_    __,_    __,_        _
Alertas       _       _       _       _   Total: _
Linhas ignoradas: _. O 0,0 quer dizer sem leitura.
Relatório gravado em relatorio_turno.txt.
```

| Se aparecer... | Procure em |
|---|---|
| O programa parou com `FormatException` | Material da Aula 14, seção 9 |
| `700,0` no lugar de `70,0` | Material da Aula 13, seção 7 |
| Uma média menor que a menor leitura | Material da Aula 14, seção 10 |
| O turno antigo | Material da Aula 16, seção 11 |

#### Passo 4 — Os casos difíceis (Parte B)

Digite **um de cada vez** e olhe a resposta antes do próximo:

1. No menu: `b`. O programa avisa e mostra o menu de novo?
2. No menu: `1`. Na quantidade: `quatro`. Pergunta de novo? Digite `9`. Pergunta de novo? Digite `4`.
3. Temperaturas: `69,9`. Depois `70,0`. Depois `erro`: a pergunta é a mesma de antes? Depois `151`: de novo? Depois `85,5`. Depois `60,6`.
4. Some as quatro leituras aceitas e divida por 4. No menu, digite `2` e compare.

#### Passo 5 — Explicar (Parte C)

Complete com as suas palavras. O docente pode anotar o que você disser.

- O laço das linhas começa em 1 porque a linha 0 é \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- O meu método \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ recebe \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ e devolve \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- Eu travei quando \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ e procurei em \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Passo 6 — Entregar (Parte D)

Abra o Terminal na pasta de fora do projeto e digite um comando de cada vez:

```text
git status
git add .
git commit -m "Versão entregue da SA3"
git push
```

O último precisa responder `main -> main`. Confira no site.
