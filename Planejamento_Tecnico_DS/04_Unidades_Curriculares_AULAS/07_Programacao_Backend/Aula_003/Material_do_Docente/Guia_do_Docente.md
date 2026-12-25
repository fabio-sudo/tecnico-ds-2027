# Guia do docente — tutorial para aplicar a Aula 3 (BE-A003) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_003.md`;
> - retomada, lista V1 a V6, atividade para casa e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_003.md`;
> - guias das ferramentas, os mesmos de Lógica: Visual Studio, seções 9, 10 e 16; Git, seções 20 a 22;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (50 slides).
>
> **Sobre as telas.** As imagens do Visual Studio são capturas reais de 25/12/2026. As saídas do console e do Git aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 12 | 1-5 | O cadastro que aceita tudo | O problema da ficha aberta | Projetor; pastas | Ter a pasta `BE\Aula03` com os arquivos |
| E2 | 21 | 6-10 | **Atividade 1** — O placar maluco; ajuste da Aula 2 | Retomada: construtor e métodos | Papel; **Visual Studio** | Achar as duas linhas que causaram os absurdos |
| E3 | 25 | 11-15 | **Atividade 2** — O porteiro da ficha | Ler e gravar; dois jeitos de dizer não | **Ficha, regras e pedidos de papel** | Separar os cinco pedidos recusados em dois grupos |
| E4 | 40 | 16-25 | **Atividade 3** — A ficha que se protege | Trancar os dados; conferir e recusar | **Visual Studio** | A classe `Jogador` que recusa a camisa 0 |
| — | 15 | 26 | Intervalo | — | — | — |
| E5 | 38 | 27-34 | **Atividade 4** — O personagem impossível; demonstração | O construtor também confere; quem recusa e quem decide | **Visual Studio** | Recusar o nível 999 e o golpe negativo |
| E6 | 70 | 35-45 | **Atividade 5** — A máquina que se protege | A `Maquina` protegida e a tabela de testes | **Visual Studio**; **Terminal**; **GitHub** | Nove testes anotados e dois commits |
| E7 | 19 | 46-50 | Fechamento | A atividade para casa; o que o programa não sabe | Projetor; semáforo | Escolher o tema e dizer o que uma pessoa precisa garantir |

Soma: 12 + 21 + 25 + 40 + 38 + 70 + 19 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Uma frase para repetir o dia todo:** "todo mundo lê; só a ficha grava".

**O caminho da aula.** Cada ideia aparece no papel, no treino e só depois na oficina:

| Etapa | O que entra de novo | Onde volta no desafio |
|---|---|---|
| AT01 | Nada: é retomada | Reconhecer um absurdo na tela |
| AT02 | Ler e gravar; a porta e o porteiro | Parte A e a tabela de testes |
| AT03 | `{ get; private set; }`; `throw`; teste no limite; `const` | Partes B e D |
| AT04 | A regra no construtor; a mensagem que ajuda | Parte C |

**O que não entra hoje:** enumeração, um arquivo por classe e a `OrdemDeServico` (Aula 4). Escrever `try` e `catch` só aparece na AT06, para quem termina antes. Se alguém perguntar por um `set` com código dentro, diga que existe e que o método resolve com o que a turma já conhece.

---

## 2. Antes da aula

### Uma semana antes

- [ ] Ver em que ponto a turma está em Lógica. No cronograma simulado, a Aula 15 (GitHub) já passou. Se ela ainda não aconteceu, o envio da Parte E fica para depois. Os commits não dependem dela.
- [ ] Ler os ajustes da Aula 2 (Critérios da Aula 2, seção 8) e separar quem ainda não terminou a Parte D.
- [ ] Combinar com a coordenação **onde** fazem a atividade para casa os alunos sem computador: laboratório ou biblioteca, com dia e horário (PEN-09).
- [ ] Combinar com cada aluno que precisa de adequação o que vai ser usado (Plano de Aula, seção B, "Adequações").

### Um dia antes

- [ ] Fazer a AT03, a AT04 e a AT05 num computador do laboratório, do começo ao fim (PEN-05).
- [ ] No mesmo computador, abrir o GitHub e entrar com uma conta. Se a rede da escola bloquear, avise a turma: hoje só o commit.
- [ ] Imprimir as cartas da AT02: `../Atividades/Cartas_O_Porteiro_da_Ficha_AT02.pdf`, 2 páginas A4 por grupo. **Página 1:** a ficha da Bia e as regras do porteiro. **Página 2:** os dez pedidos. Recorte, empilhe os pedidos na ordem, com o 1 em cima, e prenda com um clipe.
- [ ] Imprimir, por aluno: a AT01, a AT03, a AT04, a AT05, o semáforo e o `Roteiro_BE-NP1a.pdf`. Por grupo: a AT02. Separe algumas cópias da AT06 e da AT07.
- [ ] Compactar `Codigo_Fonte` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Contar os vermelhos do semáforo da Aula 2 e escolher a frase para retomar na E1.
- [ ] Conferir as anotações dos slides: as **respostas das atividades** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`.

<img src="../Atividades/img/cartas_at02.png" alt="A ficha da Bia, trancada, as regras do porteiro e os dez pedidos numerados" width="460">

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: copiar `Demonstracao_QuatroPedidos`, `AT03_FichaQueSeProtege`, `AT04_PersonagemImpossivel` e `Exemplo_TimeProtegido` para uma pasta sua, abrir o Visual Studio e aumentar a fonte (**Ctrl** e a roda do mouse).
- [ ] Deixar `PontoDePartida_Aula2/SA1_CadastroDaOficina` num pen drive ou na pasta da rede, para quem perdeu o projeto da Aula 2.
- [ ] Deixar `Gabaritos/Codigo/SA1_CadastroDaOficina_aula03` numa pasta sua, **fechado**.
- [ ] Deixar a ficha, as regras e os pedidos nas mesas, virados para baixo.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT03, a AT04 e a AT05 | 1h40 | 30 min |
| Imprimir e recortar as cartas; imprimir o caderno e o roteiro | 25 min | 5 min |
| Depois da aula: semáforo e registro | cerca de 2 min por aluno | o mesmo |
| Conferir a atividade para casa, nas Aulas 4 e 5 | cerca de 3 min por aluno | o mesmo |

---

## 3. Passo a passo da aula

### E1 — O cadastro que aceita tudo (12 min · slides 1 a 5)

1. **O caminho de hoje (2 min · slides 1 e 2).** Leitura rápida. Aproveite e retome **a frase do semáforo com mais vermelhos**, em um minuto.
2. **A história (4 min · slides 3 e 4).** A tela do cadastro mostra uma prensa com limite de 300 graus negativos e status "Batata". Deixe a turma rir. Depois pergunte: "o programa avisou?". Não. "Se você fosse o supervisor, confiaria nas outras linhas?". Guarde as respostas.
3. **As pastas (6 min · slide 5).** `BE\Aula03`, com os arquivos do `.zip`. O projeto da oficina **não** é copiado: continua em `BE\SA1_CadastroDaOficina`.

### E2 — O que ficou da Aula 2 (21 min · slides 6 a 10)

#### Atividade 1 — O placar maluco (AT01 · 13 min · slides 6 a 9)

| | |
|---|---|
| **O que vai ser ensinado** | Nada novo. É a retomada: construtor, método que faz e método que responde |
| **Ferramenta** | Papel por 8 minutos; depois, o Visual Studio |
| **O que esperar do aluno** | As respostas escritas antes de executar e corrigidas com outra cor |

1. **Papel (8 min · slides 7 e 8).** **Não vale nota.** Silêncio. Passe pelas mesas sem corrigir.
2. **Tela (5 min · slide 9).** Cada um executa e corrige.
3. **Conte as mãos** e use a tabela da seção 2 dos Critérios.
4. **A ponte.** Termine pela pergunta 6. Um absurdo entrou **direto no campo**. O outro passou **por um método que não confere**. São os dois buracos que a turma vai fechar hoje.

| Pergunta | Resposta | O erro mais comum |
|---|---|---|
| 1 | Responde: `Apresentar`. Fazem: os outros dois | Achar que todo método mostra na tela |
| 2 | 8 | Responder 7, sem contar o gol |
| 3 | `10 - Ana: -5 gols` e `0 - Bia: 4 gols` | Subtrair: 8 − 5 = 3 |
| 4 | −5 gols; camisa 0 | Ver só um |
| 5 | `ana.Gols = -5;` e `bia.TrocarCamisa(0);` | Culpar o `MarcarGol` |
| 6 | Ana: direto. Bia: por método | Não ver diferença entre as duas |

#### O seu ajuste da Aula 2 (8 min · slide 10)

Cada um abre o próprio `SA1_CadastroDaOficina` e faz **um** ajuste: o que você anotou na Aula 2. Quem não tinha terminado a Parte D termina agora. Quem está sem o projeto recebe o ponto de partida.

**Combine:** aos 8 minutos, para. O projeto precisa **executar** com a tela da Aula 2. Quem mudou alguma linha grava um commit. Quem não chegou lá usa o ponto de partida no desafio.

### E3 — O porteiro da ficha (25 min · slides 11 a 15)

#### Atividade 2 — O porteiro da ficha (AT02 · 15 min · slides 11 a 13)

| | |
|---|---|
| **O que vai ser ensinado** | A diferença entre ler e gravar e os dois motivos para recusar |
| **Ferramenta** | A ficha, as regras do porteiro e os pedidos de papel. Sem computador |
| **O que esperar do aluno** | Seguir a regra mesmo quando o número é bom (pedido 6) |

1. **Combinar (2 min · slide 12).** Um segura a ficha, um é o porteiro, dois leem os pedidos. Em trio, só um lê. O porteiro lê as regras em voz alta, uma vez.
2. **Demonstre uma vez**, com o pedido 1: `bia.MarcarGol();`. "É uma das portas?" É. "Aceito." Quem segura a ficha apaga o 3 e escreve 4.
3. **Os pedidos (9 min · slide 13).** Um por vez, na ordem. No pedido 6, os papéis trocam. **Não conte quantos são recusados.**
4. **Conversa no grupo (4 min).** As duas perguntas do fim. Ouça dois grupos.

| Pedido | O que costuma acontecer | O que perguntar |
|---|---|---|
| 3, `Console.WriteLine(bia.Gols);` | O porteiro recusa, porque "não é uma das portas" | "Ele quer mudar alguma coisa ou só olhar?" |
| 6, `bia.Camisa = 10;` | O porteiro aceita, porque 10 é bom | "Por qual porta ele entrou?" |
| 7, `bia.TrocarCamisa(99);` | Dúvida: 99 vale? | "Leia a regra. De 1 **a** 99." |

**No fim:** Bia, camisa 99, 4 gols. A porta não existe: 2, 6 e 9. O valor não serve: 5 e 8.

#### Dar nome às coisas (10 min · slides 14 e 15)

1. **Ler e gravar (5 min · slide 14).** À esquerda, a ficha da Aula 2. À direita, a de hoje, com o cadeado. "O que continua funcionando nas duas?" Ler e usar o método.
2. **Dois jeitos de dizer não (5 min · slide 15).** Volte aos pedidos 2 e 5. No 2, a porta nem existe: o Visual Studio não deixa executar. No 5, a porta existe, e o porteiro recusa: o programa executa e para ali.

<img src="../img/dois_jeitos_de_dizer_nao.png" alt="A porta não existe: bia.Gols = 900. O porteiro recusou: bia.TrocarCamisa(0)" width="520">

### E4 — Trancar e conferir (40 min · slides 16 a 25)

#### Do papel ao código (10 min · slides 16 a 18)

1. **A linha trancada (4 min · slide 16).** Leia da esquerda para a direita: é pública; ler, todo mundo pode; gravar, só a própria ficha. Aponte os dois pontos e vírgulas **dentro** das chaves e nenhum fora. É onde a turma mais erra.
2. **Aberto, trancado ou secreto (2 min · slide 17).** Os três jeitos numa tabela. O baú é o único que nem deixa ler. São os **modificadores de acesso** da ementa: `public` e `private`.
3. **O porteiro no código (4 min · slide 18).** Três partes: confere, recusa, guarda. A pergunta do `if` é **"está fora?"**. Leia: "se a camisa é menor que 1 **ou** maior que 99, recuse".

<img src="../img/partes_da_recusa.png" alt="O método TrocarCamisa em três partes: confere, recusa e só guarda o que passou" width="560">

#### Atividade 3 — A ficha que se protege (AT03 · 30 min · slides 19 a 25)

| | |
|---|---|
| **O que vai ser ensinado** | Trancar os dados, recusar com motivo, testar no limite e dar nome ao número |
| **Ferramenta** | Visual Studio, com o projeto `AT03_FichaQueSeProtege` |
| **O que esperar do aluno** | Executar a cada passo e prever o resultado do 1, do 99 e do 100 |

**Escreva junto, no projetor.** Só avance quando a maioria tiver a tela do passo.

1. **Passo 1, piore de propósito (4 min · slide 20).** Uma jogadora sem nome e outra com 900 mil gols. O Visual Studio não reclama de nada. É a última vez que isso funciona.
2. **Passo 2, tranque (9 min · slide 21).** Avise antes: vão aparecer **três erros**, e é o que a gente quer. Leia a mensagem com a turma e pare na palavra `set`. Depois de apagar as três linhas, mostre que `ana.` ainda oferece `Gols`: ler continua permitido.

![O Visual Studio marca a linha ana.Gols = -5 e mostra o CS0272 na Lista de Erros](../img/vs_porta_nao_existe.png)

3. **Passo 3, o porteiro confere (8 min · slide 22).** O programa vai **parar**. Diga antes: "é a nossa mensagem, e não um defeito". Mostre a janela da exceção e, em Locais, o `nova` com 0. **Shift + F5** para voltar.

![O Visual Studio parado no throw, com a mensagem A camisa vai de 1 a 99 e nova igual a 0](../img/vs_porteiro_recusou.png)

4. **Passo 4, no limite (5 min · slide 23).** A previsão vem **antes**. Conte quantos acertaram os três e anote.
5. **Passo 5, o número com nome (4 min · slide 24).** A constante fica na primeira linha **da classe**, e não dentro do método. A mensagem precisa do cifrão.

A tela acima é de um programa menor, com uma jogadora só, para caber na imagem. No projeto da AT03, a janela da exceção é a mesma.

#### Erros que vão aparecer

| O que aparece | Causa | Pergunta |
|---|---|---|
| CS1514, `{ esperado` | Ponto e vírgula depois de `Gols` | "Onde a linha termina de verdade?" |
| CS8180 | Faltou o ponto e vírgula depois do `set` | "O `get` tem. E o `set`?" |
| CS1002 | Sobrou o `= ""` | "Quem preenche o nome agora?" |
| CS0200, "somente leitura" | Escreveu `{ get; }` | "O `MarcarGol` precisa gravar?" |
| CS1955 | Faltou o `new` depois do `throw` | "Que palavra cria uma coisa nova?" |
| CS0103, `CamisaMaxima` | A constante ficou dentro de um método | "Quem enxerga esta linha?" |
| **Nenhum erro**, e a camisa 0 entra | `&&` no lugar de `\|\|`, ou `new ArgumentException` sem `throw` | "Um número é menor que 1 **e** maior que 99?" "Quem entregou o aviso?" |

Deixe o slide 25 na tela enquanto a turma trabalha. A lista completa, com as situações testadas, está no Gabarito, seção 9.

### Intervalo (15 min · slide 26)

### E5 — O construtor também é uma porta (38 min · slides 27 a 34)

#### Duas portas, uma regra (7 min · slides 27 e 28)

1. **A porta que ficou sem porteiro (3 min · slide 27).** No projeto da AT03, troque a segunda linha por `new Jogador("Bia", 0, 3)` e apague a linha do `TrocarCamisa`. Execute. A camisa 0 está de volta: `0 - Bia: 4 gols`. "Por onde ela entrou?" Pelo construtor.
2. **A mesma regra (4 min · slide 28).** O construtor está dentro da ficha, então grava à vontade. Quando a regra é a mesma, ele **chama o método** que já confere. Mostre a linha `TrocarCamisa(camisa);` no `Exemplo_TimeProtegido`.

<img src="../img/duas_portas_uma_regra.png" alt="O construtor e o método TrocarCamisa passam pela mesma regra, de 1 a 99, antes da ficha" width="540">

#### Atividade 4 — O personagem impossível (AT04 · 25 min · slides 29 a 32)

| | |
|---|---|
| **O que vai ser ensinado** | Conferir no construtor e no método; escrever uma mensagem que ajuda |
| **Ferramenta** | Visual Studio, com o projeto `AT04_PersonagemImpossivel` |
| **O que esperar do aluno** | Achar por onde cada absurdo entrou e escrever sozinho a recusa do dano negativo |

1. **Parte A (5 min · slide 30).** Todos executam. Os dados **já estão trancados**, e mesmo assim há dois absurdos. O 999 entrou no `new`. O 130 entrou no `ReceberDano(-50)`: 80 menos (−50) é 130. Faça essa conta no quadro.
2. **Parte B (10 min · slide 31).** Escreva a regra do construtor junto com a turma. A mensagem mostra **o que chegou** e **o que serve**. Depois de corrigir o Kai para 9, a Lia continua com 130.
3. **Parte C (10 min · slide 32).** A regra do dano é o aluno que escreve. É o ensaio da oficina. Passe pelas mesas e anote quem fez sem ajuda. Aceite `dano < 0` ou `dano < 1`, se a pessoa souber explicar.

**Uma confusão comum:** o `if (Vida < 0)`, que já estava no método, parece igual ao novo. O novo **recusa** um pedido errado. O antigo **ajusta** um resultado possível, quando o golpe é maior que a vida.

#### Demonstração — Quatro pedidos (6 min · slides 33 e 34)

Só o docente faz, com o projeto `Demonstracao_QuatroPedidos`.

1. Mostre o programa: quatro pedidos de camisa num vetor, 7, 0, 99 e 100.
2. Pressione **Ctrl + F5**. Aparece `Pedido 7: aceito`, e o programa **para** no 0. "E os outros dois pedidos?" Ninguém ficou sabendo.
3. Pare. Coloque as duas linhas do laço dentro de um `try` e escreva o `catch`, como no slide 34. Execute de novo:

```text
Pedido 7: aceito
Pedido 0: RECUSADO. A camisa vai de 1 a 99.
Pedido 99: aceito
Pedido 100: RECUSADO. A camisa vai de 1 a 99.
99 - Bia: 3 gols
```

4. Diga a frase: "a ficha recusa; o programa decide o que fazer". A classe não mudou nenhuma linha.
5. Avise: hoje ninguém precisa escrever `try`. Basta ler.

A versão pronta está em `Gabaritos/Codigo/Demonstracao_QuatroPedidos_pronta`. Se preferir não digitar ao vivo, abra a pronta.

### E6 — A máquina que se protege (70 min · slides 35 a 45)

#### Antes do desafio (5 min · slides 35 a 37)

1. **Impossível ou alto? (2 min · slide 35).** O sensor mede de 0 a 150 °C. 900 é impossível: a máquina recusa. 90 na PRENSA-08 é alto: a máquina aceita e **avisa**. Se ela recusasse, ninguém ficaria sabendo do problema.
2. **A tabela que prova (2 min · slide 36).** Use a da camisa: o que tentei, o que esperava, o que aconteceu. Os testes ficam **dos dois lados da linha**.
3. **O mesmo caminho do treino (1 min · slide 37).** Deixe o `Exemplo_TimeProtegido` aberto no projetor durante o desafio.

#### Atividade 5 — A máquina que se protege (AT05 · 65 min · slides 38 a 45)

| | |
|---|---|
| **O que vai ser ensinado** | Proteger a classe `Maquina` e provar com uma tabela de testes |
| **Ferramenta** | Visual Studio, Terminal e GitHub |
| **O que esperar do aluno** | Cinco dados trancados, duas portas que conferem, nove testes anotados e dois commits |

| Quando | Parte | O que fazer |
|---|---|---|
| 0 a 7 min | A — por onde cada dado muda, no papel (slide 39) | Pergunte em cada linha: "qual método escreve aqui?". O limite só entra pelo construtor. |
| 7 a 21 min | B — trancar (slide 40) | A tela **não pode mudar**. Os casos 1 e 2 são as linhas da história: agora não compilam. Primeiro commit. |
| 21 a 37 min | C — o construtor confere (slide 41) | É a parte que mais pede ajuda, por causa da mensagem comprida. Indique a AT07 a quem ainda está na Parte B. |
| 37 a 51 min | D — a leitura confere (slides 42 e 43) | A regra é parecida com a da Parte C, mas começa em **0**. A previsão vem antes de cada teste. |
| 51 a 65 min | E — commit, GitHub e conferência (slides 44 e 45) | V1 a V6 com cada aluno. Comece por quem terminou antes. |

**Um cuidado com os testes que recusam.** Cada caso é um por vez: mudar a linha, executar, anotar e desfazer com **Ctrl + Z**. Quem deixa um caso para trás acha que o próximo não funciona.

**O caso 4 merece uma parada.** O limite e o ano trocados passavam sem aviso na Aula 2. Peça para um aluno ler a mensagem em voz alta: `Limite inválido na PRENSA-08: 2012 °C. Use de 1 a 150.`

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Tranquei e o `RegistrarLeitura` deu erro" | "Você escreveu `private set` ou só `get`?" |
| "80 deu limite inválido" | "Você conferiu o que chegou ou o campo, que ainda está vazio?" |
| "A PRENSA-08 não aceita 90" | "90 é impossível ou é alto? Com o que você comparou?" |
| "Escrevi a regra e o −300 ainda entra" | "Olhe o sinal entre as duas perguntas. É *e* ou é *ou*?" |
| "A mensagem mostra `{nome}` escrito" | "O que vem antes das aspas?" (falta o cifrão) |
| "Ficou tudo vermelho depois da regra" | "Que chave fecha o construtor? A regra está dentro?" |
| "O 150 foi recusado" | "150 está fora da faixa?" |
| "Posso conferir o ano também?" | "Pode. Que documento diz qual é a faixa?" |
| "O `git push` pediu para entrar" | "Você está na sua conta? É a mesma da Aula 15." |

**Quem não vai terminar.** A Parte C pronta já mostra o principal: dados trancados e uma porta que confere. Grave o commit com o que está funcionando. A Parte D é a primeira coisa da Aula 4.

**Código limpo (BE-CT03).** Anote quem dá nome ao 150, quem escreve mensagens que ajudam e quem apaga as linhas de ataque depois do teste. É a segunda observação. Ainda **não há nível**.

**Se alguém disser "mas dentro do método eu ainda posso escrever Batata"**, elogie e escreva no quadro. Está certo: o texto ainda é livre dentro da classe. É o assunto da Aula 4.

#### O primeiro envio ao GitHub

A turma já fez isso na Aula 15 de Lógica, com outro projeto. O passo a passo com telas está no Guia do Git, seções 21 e 22. Relembre em um minuto (slide 44):

1. No GitHub, repositório novo, **Private**, sem README, sem `.gitignore` e sem licença. O nome é `cadastro-da-oficina`.
2. No Terminal, os três comandos do caderno, com o nome da conta no lugar de `SEU-USUARIO`.
3. Atualizar a página e procurar a marca **Private**.

A resposta esperada:

```text
> git log --oneline
9b13019 Maquina recusa limite e leitura fora da faixa do sensor
b8a3365 Maquina: só a própria classe grava os dados
e960864 Maquina registra leitura, calcula a situação e muda o status
4934ee1 Construtor da classe Maquina: nenhuma ficha nasce em branco
b11c7a0 Cadastro com a classe Maquina e três objetos
abb08ea Programa antigo da oficina: um vetor para cada coluna
```

Os códigos mudam em cada computador. **Sem internet?** Os commits bastam para hoje. O envio é a primeira coisa da Aula 4, e o item V6 atende se o envio foi combinado.

**Quem recebeu o ponto de partida** não tem repositório na pasta. Antes da Parte B: `git init`, `dotnet new gitignore`, o nome e o e-mail com `git config` e um commit do que recebeu.

**Quem terminar antes** faz a AT06: o cofrinho que recusa. É a hora de escrever um `try` e um `catch`.

### E7 — Fechamento (19 min · slides 46 a 50)

1. **A atividade para casa (7 min · slide 46).** Entregue o roteiro da **BE-NP1a**. Execute o exemplo dos filmes (1 min). Leia com a turma: duas classes, tema do aluno, uma recusa em cada classe e o desenho. São **5 horas**, com entrega na Aula 5. Dê 2 minutos para cada um escrever o tema no roteiro e ouça três temas. **Pergunte, sem expor ninguém, quem precisa de computador:** peça para falar com você no fim da aula e informe o horário combinado com a coordenação.
2. **O que a ficha não consegue saber (4 min · slide 47).** A PRENSA-08 mediu 90 °C. Alguém pede para digitar 60, para não parar a produção. "A máquina recusa?" Não: 60 é possível. "O que pode acontecer com quem trabalha na prensa?" O programa protege contra o impossível. Contra o falso, quem protege são as pessoas. Não julgue as respostas: peça para dizerem **quem** precisa ser avisado.
3. **O que fica de hoje (2 min · slide 48).** A turma completa cada linha antes de você ler.
4. **Semáforo (3 min · slide 49).** Individual, no papel. Recolha.
5. **Próxima aula (3 min · slide 50).** O status ainda é um texto livre dentro da classe. Na Aula 4, ele ganha uma lista fechada de valores, e a oficina ganha as ordens de serviço.

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O projeto da Aula 2 não está no computador | O aluno usou outra máquina, ou a pasta foi apagada | Entregar o `PontoDePartida_Aula2/SA1_CadastroDaOficina` |
| O Visual Studio pergunta se quer continuar com a última compilação | Há um erro no código. Nos casos 1 e 2, é o esperado | Responder **Não** e ler a **Lista de Erros** |
| O programa ficou parado na linha amarela | Uma recusa interrompeu a execução | **Shift + F5** para parar; só depois mudar o código |
| Com **Ctrl + F5**, aparece `Unhandled exception` e o caminho do arquivo | É a mesma recusa, no console | Ler só a primeira linha: ela traz a mensagem do aluno |
| O computador não abre o GitHub | Rede da escola ou bloqueio | Ficar com os commits e combinar o envio |
| `remote origin already exists` | O comando `git remote add` foi repetido | `git remote -v` para conferir; Guia do Git, seção 22 |
| O repositório ficou público | A opção **Private** não foi marcada | Com o aluno, mudar nas configurações do repositório dele |
| CS0101 e CS8802 em um projeto que estava certo | O aluno copiou um projeto para **dentro** de outro | Mover a pasta: cada projeto fica ao lado do outro, dentro de `Aula03` |

---

## 5. Registro depois da aula

- Anote na tabela dos Critérios, seção 9: quais itens V1 a V6 ficaram "sim" e o tema da NP1a.
- Escreva **um** ajuste por aluno. Ele volta no começo da Aula 4.
- Conte os vermelhos de cada frase do semáforo: a Aula 4 começa pela frase com mais vermelhos.
- Anote quantos escreveram a recusa do `ReceberDano` sem ajuda. É a melhor pista de quem vai bem nas Partes C e D do desafio.
- Liste quem precisa de computador para a NP1a e confirme o horário combinado.
- Anote o que viu de código limpo. Sem nível.
- Anote os tempos reais das Partes C e D da AT05 e do envio ao GitHub: são os que mais podem variar.
