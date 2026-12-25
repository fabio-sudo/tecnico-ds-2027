# Aula 6 — Caderno de atividades

**Programação Back-End (BE) · SA1 — Da planilha ao objeto: o cadastro da oficina**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `BE\Aula06` e salve nela os treinos de hoje. O projeto da oficina continua em `BE\SA1_CadastroDaOficina`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Jogo: que nível é este código? | Em equipes de quatro, com as cartas | 15 min | E2 |
| AT02 | O meu código na rubrica e o último ajuste | Individual, no Visual Studio | 15 min | E2 |
| AT03 | A minha conferência | Individual, no Visual Studio e no draw.io | 25 min | E3 |
| AT04 | O VAR: um colega confere | Em duplas, trocando de cadeira | 20 min | E3 |
| AT05 | **Prova prática da SA1** | Individual, no computador | 80 min | E4 |
| AT06 | Complementar: a música pulada | Individual, no Visual Studio e no draw.io | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 em passos menores | Individual, com o docente | 80 min | No lugar do enunciado da AT05, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- na pasta `Codigo_Fonte`: `Exemplo_ControleSemFio` e `AT06_Playlist`, cada um com o diagrama;
- as cartas da AT01, em papel;
- o cartão da prova, em papel, só na hora da AT05.

**O que você traz:** o projeto `SA1_CadastroDaOficina`, com o diagrama da Aula 5, e as **duas tabelas de testes** (Aula 3, casos 1 a 9; Aula 4, casos 10 a 14).

Guias das ferramentas (os mesmos de Lógica, na pasta `01_Logica_de_Programacao/Ferramentas`):

- Visual Studio: seções 9 (erros), 10 (abrir um projeto), 21 (renomear) e 23 (localizar);
- draw.io: seções 8 (abrir) e 9 (exportar PNG);
- Git: seção 23 (o ciclo de todo dia, com o push).

---

<div style="break-before: page"></div>

## AT01 — Jogo: que nível é este código?

- **Contextualização:** o controle sem fio do videogame gasta bateria a cada partida. Quatro pessoas fizeram o programa, e os quatro mostram **a mesma tela**: `Lia: bateria em 70%`. Mas um deles você entende em um minuto, e outro, só quem escreveu.
- **Objetivo:** usar a rubrica de código limpo e provar o nível com uma linha do código.
- **Tempo estimado:** 15 min (rubrica 4, jogo 8, conferência 3).
- **Recursos:** as quatro cartas; a rubrica abaixo.
- **Conhecimentos envolvidos:** 4.1 Classe e 4.3 Objetos (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT03 — Aplicar técnicas de código limpo (*clean code*) (PC p. 48).
- **Requisitos:** as Aulas 1 a 4.
- **Entregáveis:** o quadro preenchido.
- **Critérios de avaliação:** formativa, sem nota. O placar é só do jogo.
- **Evidências esperadas:** o nível de cada carta com a linha que prova.

**As três regras**

1. **O nome explica:** a classe, o dado, o método e o número (com `const`).
2. **O método é curto:** faz uma coisa só, sem bloco repetido.
3. **A classe tem um assunto só:** cada dado mora na classe a que pertence.

| Nível | O que se vê no código |
|---|---|
| **4** | As três regras valem no programa inteiro, e a pessoa explica por que uma parte ficou assim |
| **3** | As três regras valem, com um ou dois deslizes pequenos |
| **2** | Uma das três regras falta no programa, ou os deslizes são muitos |
| **1** | Faltam duas ou três regras. Só quem escreveu entende |

<div style="break-before: page"></div>

#### Como se joga

1. Cada pessoa da equipe fica com **uma carta**: A, B, C ou D.
2. **3 minutos em silêncio.** Procure, na sua carta: um nome que não diz nada, um número solto, um bloco repetido e um dado na classe errada.
3. **2 minutos.** Cada um mostra o que achou. A equipe pergunta: "em que linha está?".
4. **3 minutos.** A equipe decide o nível de cada carta e preenche o quadro. **Cada nível aparece uma vez só.** Para o nível 4, considere que quem escreveu explicou as escolhas.

| Carta | O nome explica? | O método é curto? | Um assunto por classe? | Nível (1 a 4) | A linha que prova |
|---|---|---|---|---|---|
| A | | | | | |
| B | | | | | |
| C | | | | | |
| D | | | | | |

**Pontos:** 2 por nível certo e 1 pela linha que prova. O total é 12. Os nossos: \_\_\_\_\_\_\_\_

**Depois do jogo.**

1. A partida passou a gastar 20% da bateria. Em quantas linhas você mexe na carta B? \_\_\_\_\_\_ E na carta D? \_\_\_\_\_\_
2. A Lia empresta o controle para o Caio, e os dois jogam uma partida cada um. Em quais cartas dá para dizer que **o controle é o mesmo**? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT02 — O meu código na rubrica e o último ajuste

- **Contextualização:** agora a carta é o seu programa. Este é o último ajuste antes de outra pessoa olhar.
- **Objetivo:** dizer o nível do próprio código, melhorar um ponto e enviar.
- **Tempo estimado:** 15 min (explicação 2, Parte A 4, Parte B 9).
- **Recursos:** Visual Studio; Terminal; a rubrica da AT01; Material Teórico, seções 3 e 4; Guia do Visual Studio, seções 21 e 23; Guia do Git, seção 23.
- **Conhecimentos envolvidos:** 4.1 Classe (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT03 — Aplicar técnicas de código limpo (*clean code*) (PC p. 48).
- **Requisitos:** o projeto `SA1_CadastroDaOficina` abrindo e executando.
- **Entregáveis:** o quadro da Parte A; um commit de ajuste.
- **Critérios de avaliação:** formativa. O ajuste não muda a tela do programa.
- **Evidências esperadas:** o quadro; o commit.

#### Parte A — O meu nível, hoje (4 min)

| Regra | Está certo no programa inteiro? | Se não, a linha do deslize |
|---|---|---|
| 1. O nome explica (procure o número `150` com **Ctrl + F**: em quantos lugares ele aparece?) | ( ) Sim ( ) Não | |
| 2. O método é curto, sem bloco repetido | ( ) Sim ( ) Não | |
| 3. A classe tem um assunto só | ( ) Sim ( ) Não | |

O meu nível hoje: ( ) 4 ( ) 3 ( ) 2 ( ) 1

#### Parte B — O último ajuste (9 min)

1. Escolha **um** ajuste: um deslize da Parte A ou o que o docente apontou nas aulas passadas. O que você vai mudar?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

2. Mude, salve e execute. A tela continua igual? ( ) Sim ( ) Não. Se mudou, desfaça com **Ctrl + Z** e tente de novo.
3. O ajuste mudou o nome de uma classe, de um dado ou de um método? ( ) Não ( ) Sim: então mude também o **diagrama** e a imagem.
4. Grave e envie. A mensagem do commit diz o que mudou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Não há nada para ajustar? Mostre ao docente a linha que prova o nível 3 ou 4 e siga.

---

<div style="break-before: page"></div>

## AT03 — A minha conferência

- **Contextualização:** antes de um campeonato, o time confere tudo no treino: uniforme, chuteira, bola. Hoje a prova é na segunda metade da aula. Este é o treino.
- **Objetivo:** descobrir **agora** o que falta e o que falha no seu projeto, com tempo para arrumar.
- **Tempo estimado:** 25 min (lista 3, terminar o que falta 5, casos 12, diagrama 5).
- **Recursos:** o seu projeto; o diagrama; as tabelas de testes das Aulas 3 e 4; Material Teórico, seções 6, 7 e 10.
- **Conhecimentos envolvidos:** 4.3 Objetos (PC p. 49); 4.3.6 Encapsulamento e 5.1 Diagrama de classes (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT02 — Elaborar diagramas de classe (PC p. 48).
- **Requisitos:** AT02.
- **Entregáveis:** a tabela dos 14 casos e a contagem do diagrama.
- **Critérios de avaliação:** formativa. Escrever o que espera **antes** de executar.
- **Evidências esperadas:** as tabelas preenchidas.

#### Passo 1 — O que já está pronto? (3 min)

| No meu projeto | Pronto? |
|---|---|
| A classe `Maquina`, com os dados protegidos (Aulas 1 a 3) | ( ) Sim ( ) Não |
| A classe `OrdemDeServico` e as duas listas (Aula 4) | ( ) Sim ( ) Não |
| Cada classe no seu arquivo, nas pastas `Maquinas` e `Ordens` (Aula 4) | ( ) Sim ( ) Não |
| O diagrama e a imagem, na pasta `Diagramas` (Aula 5) | ( ) Sim ( ) Não |
| O envio ao GitHub | ( ) Sim ( ) Não |

#### Passo 2 — Terminar o que falta (5 min)

Comece pela primeira linha com **Não**. Falta uma classe inteira ou o diagrama? Chame o docente: você usa os 25 minutos nisso e faz os casos que o seu programa já tem.

<div style="break-before: page"></div>

#### Passo 3 — Os 14 casos, no programa de hoje (12 min)

Uma linha de cada vez: escreva o que espera (**A** aceita, **R** recusa, **N** não compila), cole a linha, execute, compare e **apague a linha**.

- Casos 1 a 9: a linha entra antes do vetor `maquinas`. Casos 10 a 14: antes do vetor `ordens`.
- Os casos 1, 2 e 10 nem precisam executar: olhe o sublinhado vermelho.

| Caso | A linha | Espero | Apareceu | Confere? |
|---|---|---|---|---|
| 1 | `prensa02.LimiteDeTemperatura = -300;` | | | |
| 2 | `prensa02.Status = "Batata";` | | | |
| 3 | `Maquina teste = new Maquina("PRENSA-02", -300, 2015);` | | | |
| 4 | `Maquina teste = new Maquina("PRENSA-08", 2012, 70);` | | | |
| 5 | `prensa02.RegistrarLeitura(900);` | | | |
| 6 | `prensa02.RegistrarLeitura(-1);` | | | |
| 7 | `prensa02.RegistrarLeitura(0);` | | | |
| 8 | `prensa02.RegistrarLeitura(150);` | | | |
| 9 | `prensa02.RegistrarLeitura(151);` | | | |
| 10 | `ordem103.Status = StatusDaOrdem.Concluida;` | | | |
| 11 | `ordem103.Concluir();` | | | |
| 12 | `ordem103.Iniciar("");` | | | |
| 13 | `ordem101.Iniciar("Davi Reis");` | | | |
| 14 | `ordem103.Iniciar("Carla Dias");` | | | |

**Se um caso falhou:** qual? \_\_\_\_\_\_\_\_ Abra a classe e leia o método em voz alta. Que pergunta ele esqueceu de fazer?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Passo 4 — O diagrama e o código (5 min)

Conte primeiro **no código**. Depois, no diagrama.

| Conte | No código | No diagrama |
|---|---|---|
| Dados da `Maquina`, com o `const` | | |
| Métodos da `Maquina`, com o construtor | | |
| Dados da `OrdemDeServico` | | |
| Métodos da `OrdemDeServico`, com o construtor | | |

Os números são iguais? ( ) Sim ( ) Não. Se não, ache a linha que falta antes de continuar.

---

## AT04 — O VAR: um colega confere

- **Contextualização:** no futebol, o VAR olha o lance de outro ângulo e **descreve o que viu**. Quem decide é o árbitro. Aqui, o árbitro é quem fez o programa.
- **Objetivo:** conferir o trabalho de um colega e receber uma conferência do seu.
- **Tempo estimado:** 20 min (regras 2, no VAR 10, corrigir 8).
- **Recursos:** o computador do colega, com o projeto e o diagrama abertos; Material Teórico, seção 8.
- **Conhecimentos envolvidos:** 4.3.6 Encapsulamento e 5.1 Diagrama de classes (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT02 — Elaborar diagramas de classe (PC p. 48).
- **Requisitos:** AT03, até onde deu.
- **Entregáveis:** a folha do VAR, preenchida pelo colega; a correção no seu projeto.
- **Critérios de avaliação:** formativa. O que o colega escreve **não vale nota** para ninguém.
- **Evidências esperadas:** a folha; o commit da correção, se houve.

**As duas regras do VAR**

1. **Diga o que viu, e não o que acha.** "Digitei 151 e a tela mostrou 151 °C" ajuda. "Está errado" não ajuda.
2. **Não conserte.** A linha de teste entra e sai. O resto do código é do colega.

<div style="break-before: page"></div>

#### Quem está no VAR preenche (10 min)

VAR: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Dono do programa: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Escolha **quatro casos** da tabela da AT03: dois de 3 a 9, um de 10 a 13 e um que o programa deve **aceitar**. Se só existe a classe `Maquina`, escolha todos de 3 a 9.

| Caso | O que eu fiz | O que eu vi |
|---|---|---|
| | | |
| | | |
| | | |
| | | |

Escolha **uma** das classes. Leia o código linha por linha, com o dedo no diagrama.

| Classe | O que está no código e não está no diagrama | O que está no diagrama e não está no código |
|---|---|---|
| | | |

Apague as linhas de teste e execute: o programa voltou a mostrar a tela de antes? ( ) Sim ( ) Não

#### O dono do programa preenche (8 min)

O que o VAR viu e eu não tinha visto: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

O que eu mudei: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Mudou alguma coisa? Execute, confira o diagrama, grave e envie.

---

<div style="break-before: page"></div>

## AT05 — Prova prática da SA1

Nome: ______________________________________ Data: \_\_\_\_/\_\_\_\_/\_\_\_\_\_\_

- **Contextualização:** a oficina recebeu uma prensa nova e quer o cadastro atualizado hoje. Antes de usar o programa todo dia, ela também quer ter certeza de que ele recusa dado errado.
- **Objetivo:** acrescentar, testar, explicar e entregar o cadastro da oficina.
- **Tempo estimado:** 80 min (Parte A 25, Parte B 20, Parte C 15, Parte D 20).
- **Recursos:** o seu projeto e o seu diagrama; o cartão da prova; Visual Studio; draw.io; Terminal.
- **Conhecimentos envolvidos:** 4.1 Classe e 4.3 Objetos (PC p. 49); 4.3.6 Encapsulamento e 5.1 Diagrama de classes (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01, BE-CT02 e BE-CT03 (PC p. 48); BE-CS02 — Demonstrar pensamento analítico (PC p. 49).
- **Requisitos:** o projeto `SA1_CadastroDaOficina`, até onde você chegou.
- **Entregáveis:** as folhas da prova; as duas tabelas de testes; o projeto com o diagrama, a imagem e o commit `Versão entregue da SA1`.
- **Critérios de avaliação:** os cinco critérios da SA1 (BE-SA1-CR01 a CR05), abaixo.
- **Evidências esperadas:** o programa executando; as respostas; o diagrama igual ao código.

**Regras.** Individual. **Pode consultar:** o seu projeto, o caderno, os materiais teóricos, os exemplos e os guias. **Não pode:** colega nem assistente de inteligência artificial. O docente vai passar no seu computador, olhar os testes e fazer duas ou três perguntas. Se um teste falhar, você pode corrigir até o fim do tempo.

#### Os critérios (BE-SA1)

| Critério | O que o docente vai conferir |
|---|---|
| CR01 | As classes `Maquina` e `OrdemDeServico` reúnem os dados e os métodos do assunto, e o programa usa objetos no lugar dos vetores paralelos |
| CR02 | Os dados estão protegidos: a tentativa de gravar valor inválido é recusada em todos os casos da tabela de testes |
| CR03 | O diagrama mostra classes, atributos, métodos e visibilidade e corresponde ao código entregue |
| CR04 | Código limpo: nomes que explicam, métodos curtos e uma responsabilidade por classe (rubrica da AT01) |
| CR05 | Pensamento analítico: separa o problema em partes e explica por que cada dado ficou em cada classe (rubrica) |

<div style="break-before: page"></div>

#### Parte A — A máquina e a ordem novas (25 min)

O meu cartão: ( ) X ( ) Y

1. **Antes de mexer no código**, leia o cartão e escreva a linha que você espera ver:

| Máquina | Limite | Ano | Leitura | Situação | Status |
|---|---|---|---|---|---|
| | | | | | |

2. Ponha no programa a máquina do cartão e as quatro notícias. **Nenhuma classe e nenhum laço precisam mudar.**
3. Execute e copie as duas tabelas:

| Máquina | Limite | Ano | Leitura | Situação | Status |
|---|---|---|---|---|---|
| PRENSA-02 | | | | | |
| PRENSA-05 | | | | | |
| PRENSA-08 | | | | | |
| | | | | | |

Em manutenção: \_\_\_\_\_\_\_\_

| Ordem | Máquina | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Serviço&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Status | Técnico |
|---|---|---|---|---|
| 101 | | | | |
| 102 | | | | |
| 103 | | | | |
| 104 | | | | |

4. A linha da máquina nova é igual à que você escreveu no item 1? ( ) Sim ( ) Não. Se não, onde está o engano: no papel ou no código?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

5. Em quantos lugares do `Program.cs` a máquina nova aparece? \_\_\_\_\_\_\_\_ Quais? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

#### Parte B — O programa recusa? (20 min)

As seis linhas estão no cartão. **Uma de cada vez:** escreva o que espera, cole a linha antes do vetor indicado, execute, compare e apague a linha.

| Teste | O que deve acontecer (escreva antes) | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;O que apareceu&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Confere? |
|---|---|---|---|
| P1 | ( ) aceita ( ) recusa ( ) não compila | | |
| P2 | ( ) aceita ( ) recusa ( ) não compila | | |
| P3 | ( ) aceita ( ) recusa ( ) não compila | | |
| P4 | ( ) aceita ( ) recusa ( ) não compila | | |
| P5 | ( ) aceita ( ) recusa ( ) não compila | | |
| P6 | ( ) aceita ( ) recusa ( ) não compila | | |

Algum teste falhou? Qual, e o que você mudou na classe?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Execute sem nenhuma linha de teste. A tela voltou a ser a da Parte A? ( ) Sim ( ) Não

<div style="break-before: page"></div>

#### Parte C — Explicar (15 min)

**1.** Complete olhando o **seu** programa:

| Dado | Em que classe ele está | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Por que não está na outra&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|
| O limite de temperatura<br><br><br> | | |
| O técnico<br><br><br> | | |
| O serviço a fazer<br><br><br> | | |

**2.** A oficina quer guardar três dados que ainda não existem. Onde você colocaria cada um? Explique.

| Dado novo | Onde eu colocaria | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Por quê&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|
| O fabricante da máquina<br><br><br> | | |
| O dia em que o serviço terminou<br><br><br> | | |
| O telefone do técnico<br><br><br> | | |

**3.** Copie do seu código a linha que faz o programa recusar a leitura fora da faixa:

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

O que apareceria na tabela sem ela? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

#### Parte D — Conferir e entregar (20 min)

1. Conte no código e no diagrama:

| Item | Conte | No código | No diagrama |
|---|---|---|---|
| D1 | Classes e listas | | |
| D2 | Dados da `Maquina`, com o `const` | | |
| D2 | Dados da `OrdemDeServico` | | |
| D3 | Métodos da `Maquina`, com o construtor | | |
| D3 | Métodos da `OrdemDeServico`, com o construtor | | |
| D4 | Linhas com o sinal `-` | | |
| D5 | Valores das duas listas, somados | | |

D6. A seta sai de \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ e chega em \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

2. Mudou alguma coisa no diagrama hoje? Exporte a **imagem** de novo, por cima da antiga: o `.png` não muda sozinho.
3. No alto do `Program.cs`, acrescente o comentário `// Aula 6: versão entregue da SA1.`
4. Execute pela última vez. No Terminal, na pasta do projeto: veja o que mudou, prepare, grave com a mensagem `Versão entregue da SA1` e envie. Escreva os quatro comandos:

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

5. Confira no site:

| Conferência | Sim |
|---|---|
| O commit `Versão entregue da SA1` está no alto da lista | |
| Há commits de várias aulas | |
| A pasta `Diagramas` tem o `.drawio` e o `.png` | |
| O `git status` diz `nothing to commit` | |

6. Entregue estas folhas com as duas tabelas de testes e o cartão.

---

<div style="break-before: page"></div>

## AT06 — Complementar: a música pulada

- **Contextualização:** a playlist do treino toca as músicas em ordem. Falta uma coisa que todo aplicativo de música tem: **pular**. Uma música pulada não pode aparecer como tocada.
- **Objetivo:** acrescentar um comportamento no código **e** no diagrama, sem que um fique para trás.
- **Tempo estimado:** 15 min.
- **Recursos:** o projeto `AT06_Playlist`; Visual Studio; draw.io; Material Teórico, seção 7.
- **Conhecimentos envolvidos:** 4.1 Classe (PC p. 49); 4.3.6 Encapsulamento e 5.1 Diagrama de classes (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT02 — Elaborar diagramas de classe (PC p. 48).
- **Requisitos:** AT05 entregue.
- **Entregáveis:** o projeto e o diagrama atualizados.
- **Critérios de avaliação:** sem nota. Não substitui nenhum critério da SA1.
- **Evidências esperadas:** a tela, os dois testes e a imagem nova do diagrama.

1. Copie `AT06_Playlist` para `BE\Aula06`, abra e execute. Hoje a tela mostra:

```text
Primeira Volta (Banda Maré Alta): Tocada
Quilômetro Cinco (Nina Prado): NaFila
Última Subida (Banda Maré Alta): Tocando
```

2. Que status falta na lista `StatusDaMusica`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Acrescente.
3. Crie na classe `Musica` o método `Pular()`. **Só uma música que está na fila pode ser pulada.** Use o `Tocar()` como modelo.
4. No `Program.cs`, pule a música "Quilômetro Cinco" antes do vetor e execute. Como ficou a segunda linha?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

5. Tente pular uma música que já tocou e outra que está tocando. O que aparece em cada caso?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

6. Atualize o **diagrama** e exporte a imagem. Quantas linhas você acrescentou nele? \_\_\_\_\_\_ Quais? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

<div style="break-before: page"></div>

## AT07 — Apoio: roteiro da AT05 em passos menores

- **Contextualização:** se o seu projeto não está completo, ou se você precisa de passos menores, siga este roteiro com o docente. Você mostra e entrega **até onde o seu programa vai**.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 80 min, no lugar do enunciado da AT05. As respostas são escritas nas folhas da AT05.
- **Recursos:** os da AT05.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05, com as partes que o seu programa tem.
- **Critérios de avaliação:** os mesmos da AT05. O que faltar hoje entra na recuperação, com um tema novo.
- **Evidências esperadas:** as mesmas da AT05.

#### Passo 1 — O que já funciona?

| Pergunta | Funciona? |
|---|---|
| O programa mostra as três prensas, com a situação e o status? | ( ) Sim ( ) Não |
| O programa mostra as três ordens de serviço? | ( ) Sim ( ) Não |
| O caso 5 (leitura 900) é recusado? | ( ) Sim ( ) Não |
| O diagrama tem as duas classes? | ( ) Sim ( ) Não |

Faça primeiro as partes com **Sim**. Sem as ordens de serviço, faça só a máquina e pule o P4 e o P5.

#### Passo 2 — A máquina nova (Parte A)

Uma linha em cada lugar. Execute depois de cada uma.

| Lugar | O que já existe | O que você acrescenta |
|---|---|---|
| 1. Criar | `Maquina prensa08 = new Maquina(...);` | Uma linha igual, com o nome, o limite e o ano do cartão, **nesta ordem** |
| 2. Usar | `prensa08.RegistrarLeitura(90);` | A leitura da máquina nova |
| 3. Pôr no vetor | `Maquina[] maquinas = { prensa02, prensa05, prensa08 };` | Uma vírgula e o nome da variável nova |

#### Passo 3 — As outras notícias (Parte A)

1. "Foi para a manutenção": procure no código `EnviarParaManutencao`. Copie a linha e troque o nome da máquina.
2. "Chegou a ordem 104": é um **objeto novo**. São os mesmos três lugares: criar (o número, a máquina, o serviço), usar (`Iniciar`, com o nome do técnico) e pôr no vetor `ordens`.
3. A última notícia é uma linha só. Quem começou uma ordem usa `Iniciar`. Quem terminou usa `Concluir`.

| Se aparecer... | Procure em |
|---|---|
| A máquina nova não está na tabela | Material Teórico, seção 5: faltou um dos três lugares |
| `0 °C` na leitura | Faltou registrar a leitura |
| `O nome "..." não existe no contexto atual` | A linha está **antes** da linha que cria o objeto |
| `não é possível converter de "string"` | A ordem guarda a máquina, sem aspas, e não o nome dela |

#### Passo 4 — Os testes (Parte B)

Para cada linha do cartão, pergunte nesta ordem:

1. A linha **grava direto**, com o sinal `=`, num dado da máquina ou da ordem? Então ela não compila.
2. A linha cria ou chama um método? Leia o `if` do começo dele. O valor do cartão passa na pergunta?
3. Passou: aceita. Não passou: recusa, e a mensagem diz por quê.

#### Passo 5 — Explicar (Parte C)

Complete com as suas palavras. O docente pode anotar o que você disser.

- O limite fica na máquina porque \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- O técnico fica na ordem porque \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- Se eu apagar a ordem 101, este dado some junto: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ . Este continua: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Passo 6 — Entregar (Parte D)

Abra o Terminal na pasta do projeto e digite um comando de cada vez:

```text
git status
git add .
git commit -m "Versão entregue da SA1"
git push
```

O último precisa responder `main -> main`. Confira no site.
