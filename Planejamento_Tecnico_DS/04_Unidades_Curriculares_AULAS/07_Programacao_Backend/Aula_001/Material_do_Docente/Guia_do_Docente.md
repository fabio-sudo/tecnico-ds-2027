# Guia do docente — tutorial para aplicar a Aula 1 (BE-A001) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_001.md`;
> - diagnóstico, lista V1 a V6 e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_001.md`;
> - guias das ferramentas, os mesmos de Lógica: Visual Studio, seções 2 a 5, 7, 9, 10 e 14; Git, seções 19 e 20;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (50 slides).
>
> **Sobre as telas.** As imagens do Visual Studio são capturas reais de 24/12/2026. As saídas do console e do Git aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-7 | A nova unidade e a história da oficina | O que é back-end; o problema da planilha | Projetor; pastas | Ter a pasta `BE\Aula01` com os arquivos |
| E2 | 20 | 8-11 | **Atividade 1** — O elenco em três vetores | Diagnóstico: o que ficou de Lógica | Papel; **Visual Studio** | "Mexo em três lugares" |
| E3 | 25 | 12-18 | **Atividade 2** — Soltos ou em ficha? | Classe, objeto e atributo, sem código | **Cartas** | Três linhas erradas na rodada A; nenhuma na B |
| E4 | 45 | 19-28 | **Atividade 3** — A ficha do jogador | Escrever a classe; `new`; o ponto | **Visual Studio** | Duas fichas com o mesmo modelo |
| — | 15 | 29 | Intervalo | — | — | — |
| E5 | 30 | 30-35 | **Atividade 4** — Os personagens do jogo; demonstração | Um vetor de fichas, com o `for` de sempre | **Visual Studio** | Cada personagem com o próprio nível |
| E6 | 75 | 36-46 | **Atividade 5** — O cadastro da oficina | Achar o defeito; decidir de quem é o dado; a classe `Maquina` | **Excel**; **Visual Studio**; **Terminal** | A tela certa e dois commits |
| E7 | 15 | 47-50 | Fechamento | Guardar só o dado necessário | Projetor; semáforo | Explicar por que os dados andam juntos |

Soma: 15 + 20 + 25 + 45 + 30 + 75 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Uma frase para repetir o dia todo:** "o que é da mesma pessoa fica na mesma ficha".

**O caminho da aula.** A ideia vem antes do código, e o treino vem antes da oficina:

| Etapa | O que entra de novo | Onde volta no desafio |
|---|---|---|
| AT01 | Nada: é retomada | O `for`, o contador e o `if` da Parte E |
| AT02 | A ficha, em papel | Parte A |
| AT03 | A classe, o `new` e o ponto | Parte C |
| AT04 | O vetor de fichas | Partes D e E |

**O que não entra hoje:** métodos dentro da classe, construtor, propriedades e namespace. Se alguém perguntar, diga em que aula chega (2, 3 e 4) e siga.

---

## 2. Antes da aula

### Uma semana antes

- [ ] Ver em que ponto a turma está em Lógica. No cronograma simulado, a Aula 13 de Lógica já passou, e a Aula 14 (métodos) vem depois desta.
- [ ] Combinar com cada aluno que precisa de adequação o que vai ser usado (Plano de Aula, seção B, "Adequações").
- [ ] Pensar nos grupos de quatro da AT02: junte quem fala mais com quem fala menos.

### Um dia antes

- [ ] Fazer a AT03, a AT04 e a AT05 num computador do laboratório, do começo ao fim (PEN-05).
- [ ] Imprimir as cartas da AT02: `../Atividades/Cartas_Soltos_ou_em_Ficha_AT02.pdf`, 2 páginas A4 por grupo. **Página 1: envelope A** (12 cartas soltas). **Página 2: envelope B** (4 fichas preenchidas e 2 em branco). Recorte e separe em dois envelopes.
- [ ] Imprimir, por aluno: a AT01, a AT03, a AT04, a AT05 e o semáforo do caderno. Por grupo: a AT02. Separe algumas cópias da AT06 e da AT07.
- [ ] Compactar `Codigo_Fonte` e a `Planilha_da_Oficina.xlsx` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas das atividades** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`.

<img src="../Atividades/img/cartas_at02.png" alt="As cartas da dinâmica: doze cartas soltas no envelope A e as fichas no envelope B" width="420">

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: copiar `Demonstracao_TrocaDeLugar`, `AT04_PersonagensDoJogo` e `Exemplo_TimeDeFichas` para uma pasta sua, abrir o Visual Studio e aumentar a fonte (**Ctrl** e a roda do mouse).
- [ ] Abrir a `Planilha_da_Oficina.xlsx` na aba **Maquinas**.
- [ ] Deixar `Gabaritos/Codigo/SA1_CadastroDaOficina_aula01` numa pasta sua, **fechado**.
- [ ] Deixar os envelopes A nas mesas e os **envelopes B com você**.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT03, a AT04 e a AT05 | 1h40 | 30 min |
| Imprimir e recortar as cartas; imprimir o caderno | 30 min | 5 min |
| Depois da aula: diagnóstico, semáforo e registro | cerca de 2 min por aluno | o mesmo |

---

## 3. Passo a passo da aula

### E1 — A nova unidade e a história da oficina (15 min · slides 1 a 7)

1. **O caminho de hoje (2 min · slides 1 e 2).** Leitura rápida. "O desafio é a Atividade 5. As quatro primeiras existem para ela ficar fácil."
2. **O que é back-end (3 min · slides 3 e 4).** Pergunte antes de mostrar: "se você trocar de celular, por que o seu nível no jogo continua lá?". Porque ele não está na tela: está guardado do outro lado. No mapa do slide 4, não explique cada parte. A turma só precisa saber que está no começo: **objetos**.
3. **A planilha (4 min · slides 5 e 6).** Conte a história: alguém organizou **só** a coluna dos limites, a PRENSA-08 chegou a 90 °C e ninguém estranhou. Pergunte: "a planilha avisou alguém?". Não diga quais limites estão certos: isso é descoberta da AT05.
4. **As pastas (6 min · slide 7).** `BE\Aula01`, ao lado da pasta `LOG`, com os arquivos do `.zip`. A pasta `SA1_CadastroDaOficina` só é copiada na AT05.

### E2 — O que ficou de Lógica (20 min · slides 8 a 11)

#### Atividade 1 — O elenco em três vetores (AT01 · 20 min · slides 8 a 11)

| | |
|---|---|
| **O que vai ser ensinado** | Nada novo. É o diagnóstico: vetor, `for`, acumulador e `if` |
| **Ferramenta** | Papel por 12 minutos; depois, o Visual Studio |
| **O que esperar do aluno** | As respostas escritas antes de executar e corrigidas com outra cor |

1. **Papel (12 min · slides 9 e 10).** Diga com todas as letras: **não vale nota**. Silêncio. Deixe o slide 9 na tela enquanto a turma lê, e o 10 no final. Passe pelas mesas sem corrigir.
2. **Tela (8 min · slide 11).** Cada um executa o `AT01_ElencoDoTime` e corrige com outra cor.
3. **Conte as mãos** em cada pergunta e use a tabela da seção 2 dos Critérios. Ela diz o que retomar ainda hoje.
4. **A ponte.** Termine pela pergunta 6: a Eva pede três mudanças. "O que liga o nome da Ana aos gols da Ana?" Só a **posição**.

| Pergunta | Resposta | O erro mais comum |
|---|---|---|
| 1 | 5 linhas | Esquecer a linha do total |
| 2 | Caio | Responder Bia, contando a partir do 1 |
| 3 | `8 - Caio: 5 gols` | Trocar a ordem, colocando o nome antes da camisa |
| 4 | 24 | Erro de soma |
| 5 | `if (gols[i] >= 5)` | Usar `>` e perder o Caio |
| 6 | 3 lugares | Responder 1 |

### E3 — Soltos ou em ficha? (25 min · slides 12 a 18)

#### Atividade 2 — Soltos ou em ficha? (AT02 · 18 min · slides 12 a 15)

| | |
|---|---|
| **O que vai ser ensinado** | Por que os dados de uma pessoa precisam andar juntos |
| **Ferramenta** | As cartas. Sem computador |
| **O que esperar do aluno** | Perceber sozinho que três linhas ficaram erradas e que o total não avisou |

1. **Papéis (2 min · slide 13).** Nomes, camisas, gols e narrador. Em trio, o narrador também cuida das camisas.
2. **Rodada A (7 min · slide 14).** Leia a ordem uma vez: "organizem os gols, do maior para o menor". Só quem cuida dos gols mexe. **Não avise que vai dar errado.** Alguém vai querer levar o nome junto: não pode, cada um cuida do próprio vetor.
3. **Rodada B (5 min · slide 15).** Recolha o envelope A e entregue o B. A ordem é a **mesma**. Agora a ficha vai inteira.
4. **Conversa no grupo (4 min).** As duas frases do fim. Ouça dois grupos.

| O que olhar na mesa | Rodada A | Rodada B |
|---|---|---|
| Linhas erradas | 3. O Caio fica certo **por sorte** | Nenhuma |
| O total de gols | 24: não mudou | 24 |
| O que a Eva precisa | 3 cartas | 1 ficha |

#### Três palavras (7 min · slides 16 a 18)

1. **O que aconteceu (2 min · slide 16).** Mostre só depois da dinâmica. A Duda, artilheira, virou a última. Volte à oficina: é a história da planilha.
2. **O modelo e as fichas (3 min · slide 17).** Segure uma ficha em branco e uma preenchida. "Esta não é ninguém: é o modelo. Esta é a Ana."

<img src="../img/modelo_e_fichas.png" alt="A ficha em branco é a classe. As fichas da Ana e da Bia são os objetos" width="520">

3. **As palavras (2 min · slide 18).** Classe, objeto, atributo. Use o perfil de um jogo: a tela "criar perfil", vazia, é a classe; o perfil de cada um é um objeto.

### E4 — Da ficha ao código (45 min · slides 19 a 28)

#### Da ficha ao código (10 min · slides 19 a 21)

1. **A classe (4 min · slide 19).** Leia de cima para baixo, com a ficha em branco na mão: cada campo do papel virou uma linha. Sobre o `public`, diga só: "o resto do programa pode usar este campo". A Aula 3 volta nele.
2. **Criar e preencher (4 min · slide 20).** A turma lê em voz alta: "da ficha ana, o Nome". Essa leitura evita o erro mais comum do dia, `Jogador.Nome`.
3. **O lugar de cada coisa (2 min · slide 21).** O programa em cima, o modelo no fim. Se a classe vier antes, aparece o erro CS8803.

#### Atividade 3 — A ficha do jogador (AT03 · 35 min · slides 22 a 28)

| | |
|---|---|
| **O que vai ser ensinado** | Escrever uma classe, criar objetos, mudar um dado e acrescentar um campo |
| **Ferramenta** | Visual Studio, com um projeto novo |
| **O que esperar do aluno** | Executar a cada passo e chegar à tela do passo 6 |

**Escreva junto, no projetor.** Só avance quando a maioria tiver a tela do passo.

1. **Passo 1, o modelo (8 min · slide 23).** Projeto novo, `AT03_FichaDoJogador`. Pergunte: "quantos jogadores existem agora?". **Nenhum.** Quem executar vê o CS5001: o programa não tem o que fazer. Não é erro de digitação.
2. **Passo 2, a primeira ficha (7 min · slide 24).** Digite `ana.` devagar: o Visual Studio mostra a lista com Camisa, Gols e Nome. "De onde veio essa lista?" Da classe que eles escreveram.
3. **Passo 3, a Bia (5 min · slide 25).** Cada um faz sozinho. A classe não é escrita de novo.
4. **Passo 4, gol da Ana (4 min · slide 25).** **Antes de executar**, peça as mãos: os gols da Bia mudam? Conte e anote. Não mudam: cada ficha tem os seus dados.
5. **Passo 5, a ficha em branco (4 min · slide 26).** Aparece `0 - : 0 gols`. "O 0 é de verdade, ou alguém esqueceu de preencher?" O programa não sabe. Guarde a pergunta no quadro: a Aula 2 responde.
6. **Passo 6, um campo novo (7 min · slide 27).** Uma linha no modelo, e todas as fichas ganham o campo. Compare com a AT01: lá era um vetor inteiro.

A tela do editor no fim da AT03:

![O programa da AT03 no Visual Studio: as fichas da Ana e da Bia em cima e a classe Jogador no fim](../img/vs_codigo_da_ficha.png)

**Se sobrar tempo no passo 4,** mostre a ficha por dentro: ponto de interrupção na linha que mostra a Ana, **F5** e a janela **Locais**. A setinha ao lado de `ana` abre a ficha.

<img src="../img/vs_ficha_da_ana.png" alt="Janela Locais: a variável ana aberta, com Camisa 10, Gols 7 e Nome Ana" width="560">

#### Erros que vão aparecer

| O que aparece | Causa | Pergunta |
|---|---|---|
| CS8803 | A classe ficou em cima do programa | "O que vem primeiro?" |
| CS0122, "inacessível" | Falta o `public` | "Compare as linhas da classe. O que falta em uma delas?" |
| CS0120, "referência de objeto" | `Jogador.Nome` no lugar de `ana.Nome` | "De qual jogador é esse nome?" |
| CS0165, "não atribuída" | Falta o `new` | "Quem criou a ficha?" |
| CS1061, "não contém uma definição" | Letra minúscula, ou o campo ainda não existe no modelo | "Como está escrito no modelo?" |
| CS0128, "já está definida" | Copiou a ficha e não trocou o nome da variável | "Quantas `ana` existem?" |

Deixe o slide 28 na tela enquanto a turma trabalha. A lista completa, com 27 situações testadas, está no Gabarito, seção 8.

### Intervalo (15 min · slide 29)

### E5 — Um vetor de fichas (30 min · slides 30 a 35)

#### Atividade 4 — Os personagens do jogo (AT04 · 25 min · slides 30 a 34)

| | |
|---|---|
| **O que vai ser ensinado** | Trocar três vetores por um vetor de fichas e percorrer com o `for` |
| **Ferramenta** | Visual Studio, com o projeto `AT04_PersonagensDoJogo` |
| **O que esperar do aluno** | A classe `Personagem` escrita sem ajuda e os vetores antigos apagados |

1. **O vetor de fichas (dentro da Parte B · slide 30).** Um vetor só, e em cada posição uma ficha inteira. Pergunte: "`time[0].Nome`?". Ana. "`time[3].Camisa`?" 11.
2. **Parte A (5 min · slide 32).** Todos executam e comparam com a tela do jogo. Os **três** níveis estão errados: alguém organizou só os níveis.
3. **Parte B (13 min · slide 33).** Escreva junto a classe e a `lia`. O `theo` e o `kai`, cada um faz. No `for`, faça **uma** troca no projetor e execute.
4. **Apagar os vetores antigos.** Alguém vai ter medo. "Apague. Se alguém ainda usa, o Visual Studio avisa." O erro é o CS0103, com o nome do vetor.
5. **Parte C (7 min · slide 34).** Contador antes do `for`, `if` dentro. O nível **9** conta: `>=`. A resposta é 2.

#### Demonstração — Trocar de lugar (5 min · slide 35)

Só o docente faz, com o projeto `Demonstracao_TrocaDeLugar`.

1. Execute: `0: Ana, 7 gols` e `1: Duda, 9 gols`.
2. Mostre com as fichas de papel: para trocar duas de lugar, uma precisa ficar **na mão**.
3. Digite as três linhas abaixo, depois do vetor.

```csharp
Jogador guardada = fila[0];
fila[0] = fila[1];
fila[1] = guardada;
```

4. Execute. A Duda foi para a posição 0, **com os gols dela**. "Na rodada A, isso foi possível?"

A ordenação completa não é assunto de hoje. Se perguntarem, diga que o C\# tem uma forma pronta, e que ela chega com as listas (Aulas 7 e 10).

### E6 — O cadastro da oficina (75 min · slides 36 a 46)

#### Antes do desafio (10 min · slides 36 a 38)

1. **A tela que o supervisor quer (4 min · slide 36).** Mostre o resultado final primeiro. "Cada linha desta tabela é uma ficha. Quantas fichas?"
2. **O mesmo caminho do treino (2 min · slide 37).** `Jogador` vira `Maquina`. Deixe o `Exemplo_TimeDeFichas` aberto no projetor durante o desafio.
3. **De quem é este dado? (4 min · slide 38).** Com o futebol: a camisa é do jogador; a data é da partida. "Titular" e "encerrada" são dois **status**, de assuntos diferentes. **Não use a oficina como exemplo:** é o que a turma vai decidir na Parte A.

#### Atividade 5 — O cadastro da oficina (AT05 · 65 min · slides 39 a 46)

| | |
|---|---|
| **O que vai ser ensinado** | Usar a classe para resolver um problema da empresa, do defeito ao commit |
| **Ferramenta** | Excel, Visual Studio e Terminal |
| **O que esperar do aluno** | Os limites corrigidos pela placa, uma classe, um vetor e dois commits |

| Quando | Parte | O que fazer |
|---|---|---|
| 0 a 15 min | A — planilha e placas (slide 40) | Leve a turma a ler **por linha**, e não por coluna. Na tabela "De quem é este dado?", cobre o porquê, e não só o X. |
| 15 a 25 min | B — programa antigo e commit (slide 41) | Todos executam antes de gravar. Confira se o Terminal está na pasta do `Program.cs`. |
| 25 a 41 min | C — a classe e as três fichas (slide 42) | É a parte que mais pede ajuda. O teste dos três limites precisa mostrar 80, 95 e 70. |
| 41 a 51 min | D — um vetor só (slide 43) | Uma troca, executar, outra troca. Indique a AT07 a quem ainda não terminou a Parte C. |
| 51 a 58 min | E — o ano e a contagem (slide 44) | O campo entra no modelo, nas três fichas e na tabela. |
| 58 a 65 min | F — commit e conferência (slides 44 e 46) | V1 a V6 com cada aluno. Comece por quem terminou antes. |

**A Parte A é o coração do dia.** Se alguém disser que a planilha "está certa porque os números são os mesmos", volte às cartas: o total também continuava 24.

![A planilha da oficina, aba Ordens: três ordens, com o serviço, o status e o técnico](../Atividades/img/planilha_ordens.png)

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "O limite deu 70 na PRENSA-02" | "De onde veio este 70? O que a placa diz?" |
| "Os três limites do teste são iguais" | "Leia as fichas. O nome da variável mudou nas quatro linhas?" |
| "Não sei se o status é da máquina ou da ordem" | "Se a oficina fechar amanhã, a máquina ainda está operando?" |
| "Aparece `Maquina` na tabela, no lugar do nome" | "Depois da posição, qual campo você quer?" |
| "Apaguei os vetores e deu erro" | "Que nome aparece na mensagem? Em que linha?" |
| "O ano aparece 0" | "Em qual ficha faltou uma linha?" |
| "`Em manutenção: 0`" | "O texto do `if` é igual ao da ficha, letra por letra? E o acento?" |
| "O programa parou com `NullReferenceException`" | "Quantos lugares o vetor tem? Quantas fichas você colocou nele?" (slide 45) |
| "O Git diz que não é um repositório" | "Em que pasta o Terminal está? O `Program.cs` está nela?" |
| "O segundo commit não mudou nada" | "Você salvou o arquivo no Visual Studio antes do `git add`?" |

O slide 45 mostra o **lugar vazio** no Visual Studio. Use só se alguém cair nele, ou nos minutos finais:

![O Visual Studio parado na linha do laço: time[] era null, e a posição 2 está com null](../img/vs_lugar_vazio.png)

**Quem não vai terminar.** A Parte C pronta já mostra o principal: a classe e as três fichas. Grave o commit com o que está funcionando. A Parte D é a primeira coisa da Aula 2.

**Pensamento analítico (BE-CS02).** Anote quem compara linha por linha antes de concluir e quem separa os dois status com um bom porquê. Hoje **não há nível**: é a primeira observação.

**Se alguém perguntar "e se digitarem um limite negativo?"**, elogie e escreva no quadro. A ficha de hoje aceita qualquer valor. É o assunto da Aula 3.

#### A resposta esperada do Git

```text
> git log --oneline
b11c7a0 Cadastro com a classe Maquina e três objetos
abb08ea Programa antigo da oficina: um vetor para cada coluna
> git status
On branch master
nothing to commit, working tree clean
```

Os códigos mudam em cada computador. O primeiro commit tem 3 arquivos, ou 4, se o Visual Studio salvou um arquivo de solução na pasta.

**O repositório continua local.** O GitHub só chega na Aula 15 de Lógica. Peça que cada um guarde a pasta `BE` do jeito combinado na escola.

**Quem terminar antes** faz a AT06: duas variáveis e uma ficha só. A imagem da resposta está no Gabarito, seção 6.

### E7 — Fechamento (15 min · slides 47 a 50)

1. **Que dados guardar sobre uma pessoa? (4 min · slide 47).** A ficha é do time da escola. Leia cada dado e peça as mãos: entra ou fica de fora? Nome e camisa entram. CPF, endereço e religião não são necessários, e guardar é um risco. A lei chama isso de **necessidade** (LGPD, art. 6º, III). Ninguém precisa contar dados próprios.
2. **O que fica de hoje (4 min · slide 48).** A turma completa cada linha antes de você ler. Feche com: "o que teria acontecido na oficina, se o cadastro fosse assim?".
3. **Semáforo (4 min · slide 49).** Individual, no papel. Recolha.
4. **Próxima aula (3 min · slide 50).** "Quem muda o status da máquina quando ela vai para a manutenção?" Hoje, qualquer linha do programa. Na Aula 2, a própria máquina sabe fazer isso.

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O projeto pronto não abre com dois cliques | O arquivo `.csproj` está associado a outro programa | Abrir pelo Visual Studio: **Abrir um projeto ou uma solução** (Guia do Visual Studio, seção 10) |
| A planilha abre no Modo de Exibição Protegido | O arquivo veio de um `.zip` da rede | Só leitura basta: ninguém precisa editar a planilha hoje |
| Não há Excel no computador | Instalação incompleta | Usar a imagem `Atividades/img/planilha_maquinas.png` e a `planilha_ordens.png`, no projetor |
| CS0101 e CS8802 em um projeto que estava certo | O aluno copiou um projeto para **dentro** de outro | Mover a pasta: cada projeto fica ao lado do outro, dentro de `Aula01` |
| O Visual Studio não mostra a lista depois do ponto | A classe ainda tem um erro | Corrigir primeiro o erro da classe; a lista volta |
| O `git config` do aluno anterior aparece no commit | O nome foi gravado com `--global` em outra aula | Usar o `git config` sem `--global`, na pasta do projeto: ele vale mais que o global |
| O Terminal não reconhece `git` | O Git não está instalado ou o Terminal foi aberto antes da instalação | Fechar e abrir o Terminal. Se continuar, falar com a TI (PEN-05) |
| O projeto do aluno ficou no computador de outro dia | A pasta não foi copiada | Hoje não faz falta: todos começam do zero |

---

## 5. Registro depois da aula

- Anote na tabela dos Critérios, seção 8: o que cada aluno precisa retomar de Lógica e quais itens V1 a V6 ficaram "sim".
- Escreva **um** ajuste por aluno. Ele volta no começo da Aula 2.
- Conte os vermelhos de cada frase do semáforo: a Aula 2 começa pela frase com mais vermelhos.
- Anote quantos acertaram a pergunta do passo 4 da AT03. É a melhor pista de quem entendeu que cada objeto tem os seus dados.
- Anote o que viu do pensamento analítico. Sem nível.
- Anote os tempos reais da AT02 e das Partes A e C da AT05: são os que mais podem variar.
