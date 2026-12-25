# Guia do docente — tutorial para aplicar a Aula 2 (BE-A002) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_002.md`;
> - retomada, lista V1 a V6 e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_002.md`;
> - guias das ferramentas, os mesmos de Lógica: Visual Studio, seções 7, 9, 10, 14 e 21; Git, seção 20;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (50 slides).
>
> **Sobre as telas.** As imagens do Visual Studio são capturas reais de 25/12/2026. As saídas do console e do Git aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 12 | 1-5 | Quem muda o status? | O problema que a ficha só com dados ainda tem | Projetor; pastas | Ter a pasta `BE\Aula02` com os arquivos |
| E2 | 23 | 6-10 | **Atividade 1** — O método longe da ficha; ajuste da Aula 1 | Retomada: classe, objeto e método | Papel; **Visual Studio** | "O método não sabe de quem é o gol" |
| E3 | 25 | 11-15 | **Atividade 2** — A ficha que responde | Quem trabalha; faz ou responde | **Fichas e chamadas de papel** | Achar as três chamadas que não funcionam |
| E4 | 40 | 16-24 | **Atividade 3** — A ficha que sabe fazer | Escrever métodos dentro da classe | **Visual Studio** | Três métodos na classe `Jogador` |
| — | 15 | 25 | Intervalo | — | — | — |
| E5 | 40 | 26-34 | **Atividade 4** — A batalha do castelo; demonstração | O construtor; a regra dentro da ficha; `this` | **Visual Studio** | Nenhum personagem sem vida |
| E6 | 70 | 35-46 | **Atividade 5** — A máquina que sabe fazer | Construtor e quatro métodos na `Maquina` | **Visual Studio**; **Terminal** | A tela certa e dois commits |
| E7 | 15 | 47-50 | Fechamento | Quem faz o quê na oficina | Projetor; semáforo | Explicar quem trabalha em cada chamada |

Soma: 12 + 23 + 25 + 40 + 40 + 70 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Uma frase para repetir o dia todo:** "quem está antes do ponto trabalha".

**O caminho da aula.** Cada ideia aparece no papel, no treino e só depois na oficina:

| Etapa | O que entra de novo | Onde volta no desafio |
|---|---|---|
| AT01 | Nada: é retomada | A pergunta "o que entra nos parênteses?" |
| AT02 | Quem trabalha; faz ou responde | Parte A |
| AT03 | O método dentro da classe | Partes C e D |
| AT04 | O construtor; a regra na ficha | Partes B e C |

**O que não entra hoje:** proteger os dados e propriedades (Aula 3); um arquivo por classe, namespace e enumeração (Aula 4). Se alguém perguntar, diga em que aula chega e siga.

---

## 2. Antes da aula

### Uma semana antes

- [ ] Ver em que ponto a turma está em Lógica. No cronograma simulado, a Aula 14 (métodos e código limpo) já passou. A Aula 15 (GitHub) vem depois desta.
- [ ] Ler os ajustes da Aula 1 (Critérios da Aula 1, seção 8) e separar quem ainda não terminou as Partes D e E.
- [ ] Combinar com cada aluno que precisa de adequação o que vai ser usado (Plano de Aula, seção B, "Adequações").

### Um dia antes

- [ ] Fazer a AT03, a AT04 e a AT05 num computador do laboratório, do começo ao fim (PEN-05).
- [ ] Imprimir as cartas da AT02: `../Atividades/Cartas_A_Ficha_que_Responde_AT02.pdf`, 2 páginas A4 por grupo. **Página 1:** as quatro fichas. **Página 2:** as dez chamadas. Recorte, empilhe as chamadas na ordem, com a 1 em cima, e prenda com um clipe.
- [ ] Imprimir, por aluno: a AT01, a AT03, a AT04, a AT05 e o semáforo do caderno. Por grupo: a AT02. Separe algumas cópias da AT06 e da AT07.
- [ ] Compactar `Codigo_Fonte` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Contar os vermelhos do semáforo da Aula 1 e escolher a frase para retomar na E1.
- [ ] Conferir as anotações dos slides: as **respostas das atividades** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`.

<img src="../Atividades/img/cartas_at02.png" alt="As fichas da dinâmica, com os dados e o que cada uma sabe fazer, e as dez chamadas numeradas" width="460">

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: copiar `Demonstracao_QuemTrabalha`, `AT03_FichaQueSabeFazer`, `AT04_BatalhaDoCastelo` e `Exemplo_TimeQueSabeFazer` para uma pasta sua, abrir o Visual Studio e aumentar a fonte (**Ctrl** e a roda do mouse).
- [ ] Deixar `PontoDePartida_Aula1/SA1_CadastroDaOficina` num pen drive ou na pasta da rede, para quem perdeu o projeto da Aula 1.
- [ ] Deixar `Gabaritos/Codigo/SA1_CadastroDaOficina_aula02` numa pasta sua, **fechado**.
- [ ] Deixar as fichas e as chamadas nas mesas, viradas para baixo.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT03, a AT04 e a AT05 | 1h40 | 30 min |
| Imprimir e recortar as fichas e as chamadas; imprimir o caderno | 25 min | 5 min |
| Depois da aula: semáforo e registro | cerca de 2 min por aluno | o mesmo |

---

## 3. Passo a passo da aula

### E1 — Quem muda o status? (12 min · slides 1 a 5)

1. **O caminho de hoje (2 min · slides 1 e 2).** Leitura rápida. Aproveite e retome **a frase do semáforo com mais vermelhos**, em um minuto.
2. **A história (4 min · slides 3 e 4).** O cadastro da Aula 1 ficou certo. Mas qualquer linha do programa muda o status. Um dia alguém escreveu *Em manutencao*, sem o ç e o til, e a contagem deu 0. Pergunte: "quem deveria mudar o status da máquina?". Guarde as respostas no quadro.
3. **As pastas (6 min · slide 5).** `BE\Aula02`, com os arquivos do `.zip`. O projeto da oficina **não** é copiado: continua em `BE\SA1_CadastroDaOficina`.

### E2 — O que ficou da Aula 1 (23 min · slides 6 a 10)

#### Atividade 1 — O método longe da ficha (AT01 · 15 min · slides 6 a 9)

| | |
|---|---|
| **O que vai ser ensinado** | Nada novo. É a retomada: classe, objeto e o método de Lógica |
| **Ferramenta** | Papel por 9 minutos; depois, o Visual Studio |
| **O que esperar do aluno** | As respostas escritas antes de executar e corrigidas com outra cor |

1. **Papel (9 min · slides 7 e 8).** **Não vale nota.** Silêncio. Passe pelas mesas sem corrigir.
2. **Tela (6 min · slide 9).** Cada um executa e corrige. Depois troca a terceira chamada pela linha da pergunta 4 e executa de novo.
3. **Conte as mãos** e use a tabela da seção 2 dos Critérios.
4. **A ponte.** Termine pela pergunta 6: o método **não sabe** de quem é o gol. "E se ele morasse dentro da ficha?"

| Pergunta | Resposta | O erro mais comum |
|---|---|---|
| 1 | Classe `Jogador`; objetos `ana` e `bia` | Dizer que `Jogador` é um objeto |
| 2 | Recebe os gols; devolve os gols mais 1 | "Recebe a Ana" |
| 3 | Ana 9, Bia 4 | Contar uma chamada só da Ana |
| 4 | 10 | Responder 8, com os gols do começo |
| 5 | Não | Achar que aparece um erro |
| 6 | Não sabe | "Sabe, porque está escrito `ana`" |

#### O seu ajuste da Aula 1 (8 min · slide 10)

Cada um abre o próprio `SA1_CadastroDaOficina` e faz **um** ajuste: o que você anotou na Aula 1. Quem não tinha terminado as Partes D e E termina agora. Quem está sem o projeto recebe o ponto de partida.

**Combine:** aos 8 minutos, para. O projeto precisa **executar** com a tela da Aula 1. Quem mudou alguma linha grava um commit. Quem não chegou lá usa o ponto de partida no desafio.

### E3 — A ficha que responde (25 min · slides 11 a 15)

#### Atividade 2 — A ficha que responde (AT02 · 15 min · slides 11 a 13)

| | |
|---|---|
| **O que vai ser ensinado** | Quem trabalha em cada chamada e a diferença entre fazer e responder |
| **Ferramenta** | As fichas e as chamadas de papel. Sem computador |
| **O que esperar do aluno** | Só se mexer quando ouvir o próprio nome e perceber que três chamadas não têm como funcionar |

1. **Combinar (2 min · slide 12).** Cada um pega uma ficha e lê em voz alta o que sabe fazer. Em trio, alguém segura duas.
2. **Demonstre uma vez**, com a chamada 1: `bia.MarcarGol();`. Só a Bia se mexe, **em silêncio**, e escreve 4 no quadrinho.
3. **As chamadas (9 min · slide 13).** Uma por vez, na ordem. Um lê, o dono da ficha faz, todos anotam. **Não avise quais não funcionam.** Diga só que são três.
4. **Conversa no grupo (4 min).** As duas frases do fim. Ouça dois grupos.

| Chamada | O que costuma acontecer | O que perguntar |
|---|---|---|
| 6, `MarcarGol();` | Todos se olham, ou todos marcam | "Gol de quem?" |
| 8, `Jogador.MarcarGol();` | "É o time inteiro!" | "Quem é `Jogador`? Tem alguém com essa ficha?" |
| 10, `duda.TrocarCamisa();` | A Duda inventa um número | "Quem disse esse número?" |

**No fim:** ana 10 e 8; bia 4 e 4; caio 9 e 5; duda 11 e 10.

#### Duas palavras (10 min · slides 14 e 15)

1. **A segunda parte da ficha (4 min · slide 14).** Segure a ficha de papel. "Em cima, o que ela **é**. Embaixo, o que ela **sabe fazer**." No código: atributos e métodos.
2. **Faz ou responde (6 min · slide 15).** Volte às chamadas: quem ficou em silêncio e quem falou? O que faz muda a ficha e não devolve nada: `void`. O que responde não muda nada e tem `return`.

<img src="../img/faz_ou_responde.png" alt="Faz: ana.MarcarGol muda os gols. Responde: ana.Apresentar devolve um texto" width="520">

### E4 — O método dentro da classe (40 min · slides 16 a 24)

#### Do papel ao código (10 min · slides 16 e 17)

1. **As partes do método (6 min · slide 16).** Leia de cima para baixo. A novidade em relação a Lógica é o **lugar**: dentro da classe. E `Gols` aparece sem o ponto, porque é o gol **desta ficha**.
2. **Quem está antes do ponto (4 min · slide 17).** A turma lê em voz alta: "ficha **bia**, marque um gol". O método foi escrito uma vez. Cada ficha usa com os próprios dados.

#### Atividade 3 — A ficha que sabe fazer (AT03 · 30 min · slides 18 a 24)

| | |
|---|---|
| **O que vai ser ensinado** | Escrever três métodos: um que faz, um que responde e um que recebe |
| **Ferramenta** | Visual Studio, com o projeto `AT03_FichaQueSabeFazer` |
| **O que esperar do aluno** | Executar a cada passo e chegar à tela do passo 5 |

**Escreva junto, no projetor.** Só avance quando a maioria tiver a tela do passo.

1. **Passo 1, o primeiro método (7 min · slide 19).** O lugar é o que mais confunde: **antes da última chave**. Depois, digite `ana.` devagar. Na lista aparece `MarcarGol`, com um desenho diferente do dos atributos.
2. **Passo 2, mais gols (5 min · slide 20).** **Antes de executar**, peça os números. Ana 9, Bia 4. Conte quantos acertaram e anote.
3. **Passo 3, a ficha se apresenta (8 min · slide 21).** Pergunte: "este faz ou responde?". Quem escrever só `ana.Apresentar();` não vê nada na tela: "a ficha respondeu. Quem mostrou?"
4. **Passo 4, a camisa nova (6 min · slide 22).** A chamada, cada um escreve sozinho. O método recebe porque a ficha não tem como adivinhar o número.
5. **Passo 5, um lugar só (4 min · slide 23).** Muda uma linha, e as duas da tela mudam. É a regra de Lógica: **sem repetição**.

#### Erros que vão aparecer

| O que aparece | Causa | Pergunta |
|---|---|---|
| CS0106 ou CS8803 | O método ficou depois da última chave da classe | "Que chave fecha a classe?" |
| CS0103, "não existe no contexto" | Faltou o objeto: `MarcarGol();` | "Gol de quem?" |
| CS0122, "inacessível" | Falta o `public` | "Compare com a linha dos atributos" |
| CS0127 | `void` num método que tem `return` com valor | "Ele faz ou responde?" |
| CS0161 | Falta o `return` em algum caminho | "Qual linha entrega a resposta?" |
| CS0201 | Faltaram os parênteses na chamada | "Como você chama um método em Lógica?" |

Deixe o slide 24 na tela enquanto a turma trabalha. A lista completa, com as situações testadas, está no Gabarito, seção 8.

### Intervalo (15 min · slide 25)

### E5 — A ficha nasce completa (40 min · slides 26 a 34)

#### O construtor (7 min · slides 26 e 27)

1. **A pergunta que ficou (3 min · slide 26).** Na Aula 1: "o 0 é de verdade ou alguém esqueceu?". A resposta é não deixar a ficha nascer em branco. Siga as setas do desenho: cada valor entra, na ordem, e vai para o seu campo.
2. **Como se escreve (4 min · slide 27).** Mesmo nome da classe, sem `void`. `Nome` com maiúscula é o campo; `nome` com minúscula é o que chegou. Leia: "o campo Nome **recebe** o nome que chegou".

<img src="../img/construtor_preenche.png" alt="Cada valor do new entra num parâmetro do construtor e vai para um campo da ficha" width="520">

#### Atividade 4 — A batalha do castelo (AT04 · 28 min · slides 28 a 32)

| | |
|---|---|
| **O que vai ser ensinado** | Escrever o construtor; guardar uma regra dentro da ficha; responder com `if` |
| **Ferramenta** | Visual Studio, com o projeto `AT04_BatalhaDoCastelo` |
| **O que esperar do aluno** | Provocar o erro do dado que falta, ler a mensagem e escrever `CalcularSituacao` sem ajuda |

1. **Parte A (5 min · slide 29).** Todos executam. O Kai está com vida 0. A linha que falta é `kai.Vida = 100;`. "O Visual Studio avisou?" Não.
2. **Parte B (12 min · slides 30 e 31).** Escreva o construtor junto com a turma. Quando ele fica pronto, o programa **enche de erros**. Avise antes: é o que a gente quer. Depois cada um faz o `kai` **sem a vida, de propósito**, e lê o CS7036. A palavra que importa é `'vida'`.
3. **Parte C (11 min · slide 32).** `ReceberDano` está pronto no caderno. `CalcularSituacao` é o aluno que escreve: é o ensaio da oficina. Passe pelas mesas e anote quem fez sem ajuda.

![A lista de erros do Visual Studio com o CS7036: falta o parâmetro vida](../img/vs_faltou_um_dado.png)

#### Demonstração — Quem está trabalhando? (5 min · slides 33 e 34)

Só o docente faz, com o projeto `Demonstracao_QuemTrabalha`.

1. Mostre o programa: três jogadoras e o método `CalcularMedia`, que divide os pontos pelos jogos.
2. Pressione **F5**. Ele mostra a Ana e a Bia e **para** na linha do `return`: divisão por zero.
3. "Dentro do método está escrito `Pontos / Jogos`. De **quem** são esses pontos?" Deixe a turma tentar.
4. Na janela **Locais**, clique na setinha ao lado de `this`. É a **Eva**, com 0 jogos.

![O Visual Studio parado dentro do método: this é a ficha da Eva, com 0 jogos](../img/vs_quem_trabalha.png)

5. Diga a frase: "`this` é **esta ficha**, a que estava antes do ponto". Ninguém precisa escrever `this` hoje.

**Se sobrar tempo:** pare a depuração com **Shift + F5**, coloque um ponto de interrupção na linha 11 e pressione **F5**. A tecla **F11** entra no método; a **F10** executa a linha inteira. A correção está em `Gabaritos/Codigo/Demonstracao_QuemTrabalha_pronta`.

### E6 — A máquina que sabe fazer (70 min · slides 35 a 46)

#### Antes do desafio (6 min · slides 35 a 37)

1. **A tela que o supervisor quer (1 min · slide 35).** "Quais colunas são novas?" Leitura e Situação.
2. **Guardar ou calcular? (4 min · slide 36).** Use a mochila. Se o aviso é guardado, alguém precisa lembrar de mudar. Se é calculado, a resposta nunca fica velha. **Não use a oficina como exemplo:** é o que a turma vai decidir na Parte A.
3. **O mesmo caminho do treino (1 min · slide 37).** Deixe o `Exemplo_TimeQueSabeFazer` aberto no projetor durante o desafio.

#### Atividade 5 — A máquina que sabe fazer (AT05 · 64 min · slides 38 a 46)

| | |
|---|---|
| **O que vai ser ensinado** | Usar construtor e métodos para resolver os pedidos do supervisor |
| **Ferramenta** | Visual Studio e Terminal |
| **O que esperar do aluno** | Um construtor, quatro métodos, nenhum `.Status =` fora da classe e dois commits |

| Quando | Parte | O que fazer |
|---|---|---|
| 0 a 8 min | A — os pedidos, no papel (slide 39) | Pergunte em cada linha: "muda alguma coisa nela ou dá uma resposta?". Só `CalcularSituacao` responde. |
| 8 a 24 min | B — o construtor (slide 40) | A tela **não pode mudar**. Quem trocar uma prensa por vez e executar no fim tem menos erros. |
| 24 a 41 min | C — a leitura e a situação (slides 41 e 42) | É a parte que mais pede ajuda. O teste 79, 80 e 81 vem **antes** da tabela. Indique a AT07 a quem ainda está na Parte B. |
| 41 a 54 min | D — o status (slide 43) | As duas notícias do dia são duas chamadas. Peça para procurar `.Status =` com **Ctrl + F**. |
| 54 a 64 min | E — commit e conferência (slides 44 e 45) | V1 a V6 com cada aluno. Comece por quem terminou antes. |

**A Parte B é um bom momento para o elogio.** O aluno apagou doze linhas, e a tela ficou igual. É o que chamamos de refatorar.

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Escrevi o construtor e tudo ficou vermelho" | "Quais linhas ainda criam uma máquina em branco?" |
| "O status sumiu da tabela" | "Quem preenche o status quando a máquina nasce?" |
| "O limite apareceu 2012 °C" | "Qual é a ordem dos três dados no construtor?" |
| "Os três nomes estão vazios" | "No construtor, o campo está à esquerda ou à direita?" |
| "`CalcularSituacao` precisa receber o limite?" | "A máquina não sabe o próprio limite?" |
| "80 deu acima do limite" | "80 **passou** de 80?" |
| "A PRENSA-08 está com leitura 0" | "A leitura foi registrada antes ou depois da tabela?" |
| "`Em manutenção: 2`" | "Quais são as duas notícias do dia? As duas estão no programa?" |
| "O segundo commit não mudou nada" | "Você salvou o arquivo antes do `git add`?" |

**Quem não vai terminar.** A Parte C pronta já mostra o principal: o construtor, um método que faz e um que responde. Grave o commit com o que está funcionando. A Parte D é a primeira coisa da Aula 3.

**Código limpo (BE-CT03).** Anote quem dá nome com verbo, quem escreve métodos curtos e quem confere a tela depois de melhorar o código. Hoje **não há nível**: é a primeira observação.

**Se alguém disser "mas ainda dá para escrever `prensa02.Status = "Batata";`"**, elogie e escreva no quadro. Está certo: a ficha ainda aceita tudo. É o assunto da Aula 3.

#### A resposta esperada do Git

```text
> git log --oneline
e960864 Maquina registra leitura, calcula a situação e muda o status
4934ee1 Construtor da classe Maquina: nenhuma ficha nasce em branco
b11c7a0 Cadastro com a classe Maquina e três objetos
abb08ea Programa antigo da oficina: um vetor para cada coluna
> git status
On branch master
nothing to commit, working tree clean
```

Os códigos mudam em cada computador. **O repositório continua local.** No cronograma simulado, o GitHub chega na próxima aula de Lógica (Aula 15), antes da Aula 3 de Back-End.

**Quem recebeu o ponto de partida** não tem repositório na pasta. Antes da Parte B: `git init`, `dotnet new gitignore`, o nome e o e-mail com `git config` e um commit do que recebeu (os mesmos passos da Parte B da AT05 da Aula 1).

**Quem terminar antes** faz a AT06: a máquina que ninguém mediu. Ela mostra que o 0 pode mentir.

### E7 — Fechamento (15 min · slides 47 a 50)

1. **Quem faz o quê na oficina? (4 min · slide 47).** Leia cada tarefa e peça as mãos: é do programa ou de uma pessoa? O programa registra e avisa. Decidir parar a produção e consertar é responsabilidade de pessoas. Assim como no código, **cada um precisa saber qual é a sua parte**. Pergunte: "no trabalho em grupo da escola, o que acontece quando ninguém sabe quem faz o quê?".
2. **O que fica de hoje (4 min · slide 48).** A turma completa cada linha antes de você ler.
3. **Semáforo (4 min · slide 49).** Individual, no papel. Recolha.
4. **Próxima aula (3 min · slide 50).** "E se alguém escrever um limite de 300 graus negativos?" Hoje a ficha aceita. Na Aula 3, ela aprende a se proteger.

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O projeto da Aula 1 não está no computador | O aluno usou outra máquina, ou a pasta foi apagada | Entregar o `PontoDePartida_Aula1/SA1_CadastroDaOficina` |
| O ponto de partida diz que não é um repositório Git | Ele vai sem a pasta `.git` | `git init` e um commit antes da Parte B |
| A lista depois do ponto não mostra o método novo | A classe ainda tem um erro | Corrigir primeiro o erro da classe; a lista volta |
| A janela **Locais** não aparece | Foi fechada em outra aula | Com o programa parado: menu **Depurar**, **Janelas**, **Locais** |
| O Visual Studio pergunta se quer continuar com a última compilação | Há um erro no código | Responder **Não** e ler a **Lista de Erros** |
| Na demonstração, o programa fecha sem parar | Foi executado com **Ctrl + F5** | Executar com **F5** |
| CS0101 e CS8802 em um projeto que estava certo | O aluno copiou um projeto para **dentro** de outro | Mover a pasta: cada projeto fica ao lado do outro, dentro de `Aula02` |

---

## 5. Registro depois da aula

- Anote na tabela dos Critérios, seção 8: quais itens V1 a V6 ficaram "sim".
- Escreva **um** ajuste por aluno. Ele volta no começo da Aula 3.
- Conte os vermelhos de cada frase do semáforo: a Aula 3 começa pela frase com mais vermelhos.
- Anote quantos escreveram o `CalcularSituacao` da AT04 sem ajuda. É a melhor pista de quem vai bem na Parte C do desafio.
- Anote o que viu de código limpo. Sem nível.
- Anote os tempos reais da AT02 e das Partes B e C da AT05: são os que mais podem variar.
