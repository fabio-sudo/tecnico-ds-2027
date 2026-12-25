# Guia do docente — tutorial para aplicar a Aula 6 (BE-A006) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado** (ou avaliado), **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_006.md`;
> - critérios, rubricas, casos de dúvida e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_006.md`;
> - guias das ferramentas, os mesmos de Lógica: Visual Studio, seções 21 e 23; draw.io, seções 7 a 9; Git, seções 23 a 28;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (44 slides).
>
> **Sobre as telas.** As saídas dos programas e as respostas do Git são cópias de execuções reais de 25/12/2026. **Não foram testados com uma turma** os tempos do VAR e da prova: são estimativas. Confira no laboratório o que está na seção 2 (PEN-05).

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado ou avaliado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-5 | O dia da entrega | O que falta para um programa estar entregue | Projetor; o projeto de cada um | Ter o projeto, o diagrama e as duas tabelas de testes |
| E2 | 30 | 6-15 | **Atividade 1** — Que nível é este código? **Atividade 2** — O último ajuste | A rubrica de código limpo, com classes | **Cartas**; **Visual Studio**; Terminal | Mostrar a linha que prova o nível |
| E3 | 55 | 16-27 | Demonstração. **Atividade 3** — A minha conferência. **Atividade 4** — O VAR | Testar, comparar com o diagrama e descrever o que viu | **Visual Studio**; **draw.io** | Achar a falha antes da prova |
| — | 15 | 28 | Intervalo | — | — | — |
| E4 | 85 | 29-36 | **Atividade 5** — Prova prática da SA1 | CR01 a CR05 | **Visual Studio**; **draw.io**; **Terminal**; GitHub | A máquina e a ordem novas, os testes e a versão entregue |
| E5 | 40 | 37-44 | Correção, autoavaliação, recuperação | O caminho das seis aulas | Projetor; folha de autoavaliação | Dizer que testes passou |

Soma: 15 + 30 + 55 + 85 + 40 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Uma frase para repetir o dia todo:** "o que você espera que aconteça?".

**O caminho da aula.** O que é avaliado na E4 já foi treinado antes, no mesmo dia:

| Etapa | O que o aluno treina | Onde volta na prova |
|---|---|---|
| AT01 e AT02 | Ler código com a rubrica; de quem é o dado | Parte C e a conversa |
| Demonstração | O objeto novo em três lugares | Parte A |
| AT03 | Escrever antes, testar, comparar | Parte B |
| AT03 e AT04 | Contar as linhas do código e do diagrama | Parte D |
| AT02 | Commit e push | Parte D |

**O que não entra hoje:** classe nova, `List<T>`, composição e agregação (Aula 7).

---

## 2. Antes da aula

**Atenção ao calendário.** No cronograma simulado, a Aula 6 é **no dia seguinte** à Aula 5. Se for assim também no calendário oficial, comece esta lista antes da Aula 5.

### Uma semana antes

- [ ] **Juntar as observações da SA1** de cada aluno numa folha só: código limpo (Critérios das Aulas 2, 3 e 4) e pensamento analítico (Critérios da Aula 1, seção 5, e o que você anotou nas Aulas 4 e 5). Os dois níveis saem hoje.
- [ ] Listar quem não terminou a `OrdemDeServico` (Aula 4) ou o diagrama (Aula 5). Esses alunos usam os 25 min da AT03 para isso e, se for o caso, a AT07.
- [ ] Combinar com cada aluno que precisa de adequação (Plano de Aula, seção B). Pergunte **em particular** quem prefere fazer a Parte C falando.

### Um dia antes

- [ ] Fazer a AT05 do começo ao fim num computador do laboratório (PEN-05), partindo do `PontoDePartida_Aula5`.
- [ ] **Testar o conferidor** no laboratório (seção 5). Se a escola bloquear scripts, os casos são feitos à mão.
- [ ] Ensaiar as três cenas da demonstração (E3), com o relógio: são 10 min.
- [ ] Contar o semáforo da Aula 5 e separar a frase com mais vermelhos e **uma linha de código** que responde a ela.
- [ ] Imprimir as cartas: `../Atividades/Cartas_da_Rubrica_AT01.pdf`, 2 páginas A4 deitadas. **Um jogo por equipe de quatro.** Cortar na linha tracejada.
- [ ] Imprimir os cartões da prova: `../Avaliacao/Cartoes_da_Prova_AT05.pdf`, 1 página para cada **dois** alunos. Cortar ao meio.
- [ ] Imprimir, por aluno, em **dois blocos**: o caderno do treino (páginas 1 a 8) e a prova (páginas 9 a 13). A prova é entregue só na E4, e é o bloco que você recolhe. Imprima também a autoavaliação e, para quem precisar, a AT07 (páginas 15 e 16).
- [ ] Imprimir o registro e as duas rubricas (Critérios, seções 3 a 7) para você.
- [ ] Compactar `Codigo_Fonte` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Separar o Material Teórico para entregar **depois** da AT01: a seção 3 explica o caso de uma das cartas.
- [ ] Copiar para o seu pendrive: `Conferir_SA1.ps1` e o `PontoDePartida_Aula5`.
- [ ] Conferir as anotações dos slides: as **respostas** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`.

<img src="../Atividades/img/cartas_da_rubrica.png" alt="As quatro cartas da rubrica: o mesmo programa, escrito de quatro jeitos" width="430">

### No dia, antes de os alunos chegarem (10 min)

- [ ] Copiar `Demonstracao/Demonstracao_Controle` para `BE\Demonstracao` e executar uma vez. Aumentar a letra do editor e do console.
- [ ] Abrir o diagrama da demonstração no draw.io, em outra janela.
- [ ] Conferir se `github.com` e `app.diagrams.net` abrem.
- [ ] Deixar `Gabaritos` e os cartões da prova numa pasta sua, **fechada**.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial, ensaiar a demonstração e fazer a AT05 | 2 h | 40 min |
| Juntar as observações da SA1 | cerca de 3 min por aluno | o mesmo |
| Imprimir e cortar | 20 min | 5 min |
| Depois da aula: registro, autoavaliação e devolutiva | cerca de 8 min por aluno | o mesmo |

---

## 3. Passo a passo da aula

### E1 — O dia da entrega (15 min · slides 1 a 5)

1. **O semáforo da Aula 5 (5 min · slides 1 e 2).** Mostre a frase com mais vermelhos e responda com a linha que você separou. Por exemplo, para "a seta": abra `OrdemDeServico.cs`, aponte `public Maquina Maquina` e pergunte: "quem guarda quem?".
2. **A oficina em seis aulas (3 min · slides 3 e 4).** Aponte cada degrau: "o que o programa não fazia antes desta aula?". Feche com as três perguntas da entrega: ele acerta? Outra pessoa entende? Você sabe por que fez assim?
3. **O dia (7 min · slide 5).** Mostre as atividades e os tempos. Diga logo: "a prova não pede classe nova". Cada um separa as duas tabelas de testes e abre o projeto. Quem não enviou na Aula 5 faz o `git push` agora.

### E2 — Que nível é este código? (30 min · slides 6 a 15)

#### Atividade 1 — Que nível é este código? (AT01 · 15 min · slides 6 a 11)

| | |
|---|---|
| **O que vai ser ensinado** | A rubrica de código limpo: três regras, quatro níveis |
| **Ferramenta** | As quatro cartas |
| **O que esperar do aluno** | Dizer o nível **e** mostrar a linha que prova |

1. **A rubrica (4 min · slides 7 e 8).** Diga: "quatro pessoas fizeram o mesmo programa, e a tela é igual. Por que um código vale mais que o outro?". Leia os níveis do 1 para o 4. A diferença entre o 3 e o 4 é a **explicação**.
2. **O jogo (8 min · slide 9).** Equipes de quatro, uma carta para cada pessoa. Três minutos em silêncio, dois mostrando, três decidindo. Marque os tempos em voz alta. Diga: "cada nível aparece uma vez só".
    - Equipe de três: a carta C fica no meio da mesa, para todos.
3. **A conferência (3 min · slides 10 e 11).** Comece pela C e pela B, que são fáceis. Depois, A e D. **Sempre pergunte: "em que linha está isso?"**. O slide 11 mostra o que acontece quando a Lia empresta o controle. Só então entregue o Material Teórico.

**Respostas:** A = 2, B = 4, C = 1, D = 3 (Gabarito, seção 1).

| Se a equipe disser... | Pergunte |
|---|---|
| "A carta A é nível 4, os nomes são ótimos" | "A Lia empresta o controle. A bateria vai junto?" |
| "A carta D é nível 2, tem número solto" | "É a regra inteira que falta ou são deslizes? Quanto tempo leva para arrumar?" |
| "Todas funcionam, tanto faz" | "A partida passou a gastar 20%. Quantas linhas você muda na C?" |

**Menos da metade das equipes acertou?** Volte ao slide 8 e compare A e D antes da AT02.

#### Atividade 2 — O último ajuste (AT02 · 15 min · slides 12 a 15)

| | |
|---|---|
| **O que vai ser ensinado** | Ler o próprio código; ajustar sem mudar a tela |
| **Ferramenta** | Visual Studio e Terminal |
| **O que esperar do aluno** | Um ajuste pequeno, com commit e push |

1. **As três perguntas (2 min · slides 13 e 14).** Mostre o **Ctrl + F** com `150` no projeto de um voluntário, ou no seu: quantas vezes aparece?
2. **Parte A (4 min).** Cada um preenche o quadro. Circule e pergunte: "esse nível, qual linha prova?".
3. **Parte B (9 min · slide 15).** **Um** ajuste só. Quem quiser arrumar tudo hoje corre o risco de quebrar o programa antes da prova. Diga: "mudou uma coisa? Execute".

> **Risco desta atividade:** o aluno quebra o programa. O caminho de volta: **Ctrl + Z** até a tela voltar. Se já salvou e fechou, `git restore .` volta ao último commit e **perde o que não foi gravado**: faça junto com o aluno.

**Resposta esperada do Git:**

```text
> git commit -m "Ajuste: o contador ganhou um nome que explica"
[main 01bb090] Ajuste: o contador ganhou um nome que explica
 1 file changed, 3 insertions(+), 3 deletions(-)
> git push
   750a147..01bb090  main -> main
```

### E3 — O ensaio da entrega (55 min · slides 16 a 27)

#### O docente demonstra (10 min · slides 16 a 21)

Projeto `Demonstracao_Controle`. Ele tem **duas falhas de propósito**. Não avise: deixe a turma achar.

**Cena 1 — O objeto novo (3 min · slide 17).** "A Nina chegou com o controle verde, com 60% de bateria." Digite, nesta ordem:

```csharp
Controle verde = new Controle(60);
Jogador nina = new Jogador("Nina", verde);
nina.Controle.Jogar();
```

Execute **antes** de mexer no vetor. Pergunte: "cadê a Nina?". Só então ponha `nina` no vetor. A tela:

```text
Lia: controle com 70% de bateria
Caio: controle com 5% de bateria
Nina: controle com 45% de bateria
```

Amarre: "mudei a classe? Mudei o laço?". Nenhum dos dois.

**Cena 2 — O teste que falha (4 min · slides 18 a 20).** Escreva no quadro: "120% de bateria: **recusa**". Só depois digite, antes do vetor:

```csharp
Controle teste = new Controle(120);
```

Execute. A tela sai inteira, sem mensagem. Pergunte: "o programa está certo?". **Silêncio não é aprovação.** Abra a classe `Controle` e leia o construtor em voz alta: ele não pergunta nada. Escreva a recusa, a mesma da oficina:

```csharp
if (bateria < 0 || bateria > BateriaCheia)
{
    throw new ArgumentException($"Bateria inválida: {bateria}%. Use de 0 a {BateriaCheia}.");
}
```

Execute de novo: `Bateria inválida: 120%. Use de 0 a 100.` **Apague a linha de teste** e execute mais uma vez.

**Cena 3 — O diagrama que ficou para trás (3 min · slide 21).** Abra o diagrama da demonstração. Conte com a turma: "a classe tem quantos métodos, com o construtor?". São três. "E a caixa?" Dois. Falta `+ Carregar()`. Clique na última linha, **Ctrl + Enter**, escreva e exporte o PNG por cima do antigo.

<img src="../img/drawio_linha_nova.png" alt="A linha nova nasce como cópia da última; é só escrever por cima" width="260">

#### Atividade 3 — A minha conferência (AT03 · 25 min · slides 22 a 24)

| | |
|---|---|
| **O que vai ser ensinado** | Testar com método: escrever, digitar, executar, comparar, apagar |
| **Ferramenta** | Visual Studio e draw.io |
| **O que esperar do aluno** | A tabela dos 14 casos e a contagem do diagrama |

1. **Passos 1 e 2 (8 min · slide 23).** Cada um marca o que está pronto. **Vá direto a quem marcou "Não"** na `OrdemDeServico` ou no diagrama: essa pessoa usa os 25 min nisso. Se faltar muito, combine já a AT07.
2. **Passo 3 (12 min · slide 24).** Uma linha de cada vez. O erro mais comum é deixar duas linhas de teste ao mesmo tempo: o programa para na primeira, e a segunda nunca é testada.
3. **Passo 4 (5 min).** Contar primeiro no código.

| Se o aluno disser... | Pergunte |
|---|---|
| "Já fiz esses casos nas Aulas 3 e 4" | "E o programa mudou depois disso?" |
| "O caso 8 deu erro: apareceu ACIMA DO LIMITE" | "Ele recusou ou aceitou e avisou?" |
| "Não preciso escrever antes, eu sei" | "Então escrever leva dois segundos. O que vai aparecer no caso 13?" |

#### Atividade 4 — O VAR (AT04 · 20 min · slides 25 a 27)

| | |
|---|---|
| **O que vai ser ensinado** | Descrever o que viu, sem julgar e sem corrigir pelo outro |
| **Ferramenta** | O computador do colega |
| **O que esperar do aluno** | Quatro casos anotados e uma classe comparada com o diagrama |

1. **As regras (2 min · slides 26 e 27).** Leia os dois exemplos em voz alta. Forme as duplas: vizinhos trocam de cadeira. Evite dupla de quem ainda está terminando com quem já terminou: eles vão testar coisas diferentes.
2. **No VAR (10 min).** Avise aos 6 minutos: "passe para o diagrama".
3. **De volta (8 min).** Quem fez o programa lê, repete o teste e corrige. Commit e push se mudou algo. **Confira se ninguém deixou linha de teste no código.**

**Número ímpar de alunos:** um trio, em roda. Cada pessoa olha o computador da seguinte.

**Se alguém ficar chateado com o que leu,** mostre a diferença: a folha fala do programa, e não da pessoa. E é melhor saber agora do que na prova.

### Intervalo (15 min, não letivo · slide 28)

Separe os cartões X e Y. Abra o registro. Se vai usar o conferidor, deixe o pendrive à mão.

### E4 — Prova prática da SA1 (85 min · slides 29 a 36)

#### Atividade 5 — Prova prática (AT05 · 5 + 80 min)

| | |
|---|---|
| **O que vai ser avaliado** | CR01 a CR05 da SA1 |
| **Ferramenta** | O projeto do aluno, no Visual Studio, no draw.io, no Terminal e no GitHub |
| **O que esperar do aluno** | A tela certa, os seis testes, a explicação e a versão entregue |

**Orientação (5 min · slides 29 a 34).** Leia as quatro partes, os tempos e as regras da consulta. Diga: "se um teste falhar, eu digo qual, e você pode corrigir até o fim". Entregue as folhas da prova e o cartão: **X** para um computador, **Y** para o vizinho. Tire as dúvidas agora. Deixe o **slide 35** na tela.

**A sua rota (80 min).**

| Quando | O que fazer |
|---|---|
| 0 a 10 min | Indique a AT07 a quem tem o projeto incompleto. Confira se todos escreveram a linha esperada **antes** de digitar. |
| 10 a 45 min | Comece por quem já terminou a Parte A. Cerca de 3 min por aluno. |
| 45 a 70 min | Siga com os outros. Avise a turma a cada troca de parte (25, 45 e 60 min). |
| 70 a 80 min | Só entregas: a página do repositório ou o `git status`. Volte a quem corrigiu depois da sua passagem. |

**Os 3 minutos com cada aluno.**

1. **Os testes (1 min).** Compare a tela da Parte A com a do cartão dele (Critérios, seção 2). Olhe a linha da máquina nova: `Dentro do limite`. Peça um caso da tabela, à sua escolha. Ou use o conferidor (seção 5), que faz os 14.
2. **O código e o diagrama (1 min).** Com a rubrica na mão: nomes, números, métodos, assunto de cada classe. Escolha uma classe e conte as linhas nos dois lados.
3. **A conversa (1 min).** Duas perguntas:
    - "O sensor novo mede até 200 °C. O que você muda? Em quantos lugares?" (CR04)
    - "Por que o técnico está na ordem, e não na máquina? E o telefone dele?" (CR05)

    Anote as palavras do aluno e o nível.

**Se um caso falhar,** diga só **qual** e **o que apareceu**. Não diga a causa. Perguntas que ajudam: "que pergunta este método faz antes de gravar?"; "85 é maior que 85?"; "quem o laço percorre?".

**Sintomas mais comuns** (tabela completa nos Critérios, seção 2, e no Gabarito, seção 8):

| O que você vê | Provável causa |
|---|---|
| A máquina nova com `ACIMA DO LIMITE` | `>=` no `CalcularSituacao` |
| A máquina nova não está na primeira tabela, mas está na ordem 104 | Faltou no vetor |
| `0 °C` na leitura | Faltou o `RegistrarLeitura` |
| O P2 do cartão X é recusado | `>=` no lugar de `>` na recusa |
| O P6 compila | Falta o `private` no `set` |
| O P4 não mostra mensagem nenhuma | O `Concluir` não pergunta o status |

**A entrega (Parte D).** A tela esperada no fim, com os códigos de cada computador:

```text
> git push
   01bb090..d813418  main -> main
> git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

**Turma com mais de 25 alunos:** faça só a conversa, 2 min por aluno. Os casos e a leitura do código ficam para depois da aula, com o conferidor (seção 5): peça uma cópia do projeto ou, se o aluno convidou você para o repositório, faça o `git clone`.

**Quem terminar antes** faz a AT06, a música pulada, na pasta `BE\Aula06` (slide 36).

### E5 — Correção e fechamento da SA1 (40 min · slides 37 a 44)

1. **Recolher (3 min · slide 37).** As folhas da prova, as duas tabelas de testes e os cartões.
2. **Correção (10 min · slides 38 e 39).**
    - Abra o `Turno_X` e execute; depois, o `Turno_Y`. A turma confere no que lembra.
    - Pergunte: "que erro deixaria a máquina nova ACIMA DO LIMITE?". Troque ao vivo o `>` por `>=` no `CalcularSituacao` e execute. Desfaça (**Ctrl + Z**).
    - Tire `prensa11` do vetor e execute: ela some da tabela, e a ordem 104 continua lá. "O programa avisou?" Desfaça e feche **sem salvar**.
    - Slide 39: o telefone do técnico. Deixe duas pessoas defenderem respostas diferentes. Não feche com "certo" e "errado": feche com "a Carla trocou de número. Em quantos lugares você muda?".
3. **Autoavaliação (12 min · slide 40).** Individual, no papel, 10 min. Não vale nota. Recolha.
4. **A SA1, devolutiva e recuperação (10 min · slides 41 e 42).** Pergunte: "o que você faz hoje que não fazia na Aula 1?". Dê uma devolutiva **coletiva**: um ponto forte da turma e um ponto a treinar. O resultado de cada um volta na Aula 7. Quem não atender algum critério faz a recuperação da loja de jogos, só nas partes que faltarem. A data depende da escola (PEN-04): não prometa um dia, e **não diga nomes**.
5. **Próxima aula e saída da conta (5 min · slides 43 e 44).** A Aula 7 abre a SA2: um objeto feito de outros objetos. Antes de levantar: todos saem da conta do GitHub (Guia do Git, seção 27).

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O aluno não tem o projeto neste computador | Faltou, ou trocou de lugar | `git clone` do repositório dele (Guia do Git, seção 25) |
| O aluno não tem o projeto em lugar nenhum | Perdeu a pasta e não enviou | Entregue o `PontoDePartida_Aula5`. Na prova, os critérios das partes que vieram prontas dependem da **explicação** (Critérios, seção 3, "Casos de dúvida"). Anote no registro |
| O programa quebrou na AT02 ou na AT04 | Ajuste grande demais ou linha de teste esquecida | **Ctrl + Z**, ou `git restore .` junto com o docente |
| O projeto não compila por causa de um `using` | A classe mudou de pasta ou o projeto tem outro nome | Conferir o `namespace` no alto do arquivo da classe (Material da Aula 4, seção 10) |
| O draw.io não abre | Rede da escola ou bloqueio | Usar o draw.io para computador, se a TI instalou. Hoje o diagrama só muda se uma classe mudou |
| `github.com` não abre na hora da entrega | Rede | O commit fica gravado no computador. O envio é feito depois. Não muda nenhum critério |
| O push é recusado | Conta de outro aluno guardada no computador | Guia do Git, seções 27 e 28 |
| Dois vizinhos com o mesmo cartão | Distribuição | Trocar um deles. Se já começaram a Parte A, deixar e anotar |

---

## 5. O conferidor opcional (`../Avaliacao/Conferir_SA1.ps1`)

O script executa o programa, aplica os 14 casos nas classes do aluno, compara o código com o diagrama e mostra o que olhar no código e no histórico. Ele trabalha numa cópia temporária e **não muda o projeto do aluno**.

1. Copie `Conferir_SA1.ps1` para o seu pendrive. **Não deixe cópia** no computador do aluno: ele mostra as respostas.
2. No Terminal, troque a letra da unidade e a pasta, e execute:

    `powershell -NoProfile -ExecutionPolicy Bypass -File E:\Conferir_SA1.ps1 -Pasta "C:\BE\SA1_CadastroDaOficina"`

3. A pasta é a que tem o arquivo `.csproj`. Exemplo real, encurtado, de um construtor sem recusa:

```text
Tabela de testes, nas classes do aluno (CR02):
   1  Limite gravado de fora: não compila             certo
   2  Status gravado de fora: não compila             certo
   3  Limite -300: recusa                             confira  <--
   4  Limite 2012, trocado com o ano: recusa          confira  <--
   5  Leitura 900: recusa e guarda a anterior         certo
   ...
Casos certos: 12 de 14

Diagrama comparado com o código (CR03):
  Maquina: 6 dados e 6 métodos
  OrdemDeServico: 5 dados e 4 métodos
  ...
  Todas as linhas do código estão no diagrama, e nenhuma sobra.

Para ler o código (CR01 e CR04):
  Nenhum vetor antigo, número solto, nome curto ou método com mais de 20 linhas.
  ...
```

- **"Confira" não é "errado".** O aluno pode ter usado outros nomes. Olhe antes de marcar.
- **Ele procura os nomes combinados:** `Maquina`, `OrdemDeServico`, `RegistrarLeitura`, `Iniciar`, `Concluir`. Com outros nomes, faça os casos à mão.
- **A tela da Parte A você confere com os olhos:** os 14 casos não percebem o `>=` na situação.
- **Se a escola bloquear scripts**, não tente contornar o bloqueio: use a tela e digite três casos.
- O script não avalia a explicação nem decide o nível da rubrica.

---

## 6. Registro depois da aula

- Termine o registro da SA1 (Critérios, seção 7): A ou N nos dicotômicos, e o nível do CR04 e do CR05. A menção depende do Regimento (PEN-04).
- Compare a autoavaliação com o registro, principalmente a questão 13 (o nível do código) e a 11 ("de quem é este dado?"). Escreva a devolutiva de cada aluno: um ponto forte, um critério a melhorar e o que fazer. Ela é entregue na Aula 7.
- Separe quem vai para a recuperação e marque, na folha `Recuperacao_SA1_Loja_de_Jogos.md`, só as partes necessárias (Critérios, seção 8).
- Anote o cartão (X ou Y) de cada aluno. **A Aula 7 começa com isso:** metade da turma tem a PRENSA-11, e a outra metade, a PRENSA-12. Quem faltou recebe o outro cartão.
- Anote quantas pessoas perceberam sozinhas que o telefone do técnico pede uma classe nova. É a melhor pista para o ritmo da Aula 7.
- Anote os tempos reais do VAR e da conversa: eles servem para ajustar as próximas entregas.
