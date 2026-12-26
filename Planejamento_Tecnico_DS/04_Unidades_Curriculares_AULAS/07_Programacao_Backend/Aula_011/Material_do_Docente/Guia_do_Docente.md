# Guia do docente — tutorial para aplicar a Aula 11 (BE-A011) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_011.md`;
> - lista V1 a V8, ficha da dupla e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_011.md`;
> - guias das ferramentas, os mesmos de Lógica: Visual Studio, seções 9, 10 e 23; Git, seções 20 a 23, 27 e 38;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (52 slides).
>
> **Sobre as telas.** As imagens do Visual Studio são capturas reais de 26/12/2026. As saídas do console e do Git aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 25 | 1-7 | **Atividade 1** — Ler o projeto de outra pessoa | Ler código alheio; a devolutiva da BE-NP1b | **Visual Studio**; papel | Contar o que entendeu, sem ajuda de quem fez |
| E2 | 27 | 8-14 | **Atividade 2** — O fiscal de JSON | As regras do JSON | Papel; **Visual Studio** | Achar a vírgula que falta e a que sobra |
| E3 | 33 | 15-22 | **Atividade 3** — O jogo que lembra | `Serialize`, `WriteAllText`, `ReadAllText` e `Deserialize` | **Visual Studio** | A fase sobe a cada vez que o programa abre |
| — | 15 | 23 | Intervalo | — | — | — |
| E4 | 30 | 24-31 | **Atividade 4** — O save estragado | `try` e `catch`; o que volta do arquivo | **Visual Studio** | Descobrir que o construtor não recebia as moedas |
| E5 | 88 | 32-47 | **Atividade 5** — A oficina não esquece, em dupla | Gravar e carregar objetos com regras | **Visual Studio**; **Terminal**; **GitHub** | A ordem concluída continua concluída amanhã |
| E6 | 22 | 48-52 | Passa ou não passa? e o fechamento | Resumo; semáforo da aula e da dupla | Projetor; papel | Dizer o defeito, e não só "está errado" |

Soma: 25 + 27 + 33 + 30 + 88 + 22 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Duas frases para repetir o dia todo:** "onde isso ficou guardado?" e "volta do arquivo o que o **construtor** recebe".

**O caminho da aula.** Cada passo aparece no jogo e só depois na oficina:

| O passo | No jogo (AT03 e AT04) | Na oficina (AT05) |
|---|---|---|
| Gravar | os três jogos no `saves.json` | as dez ordens no `ordens.json` |
| Carregar | a Bia continua da fase em que parou | as ordens não são mais criadas no `Program.cs` |
| O que volta | as moedas, quando o construtor recebe | a ficha, com os cinco dados |
| O arquivo com erro | avisa a linha e guarda uma cópia | igual |

**O que não entra hoje:** banco de dados, que é da SA4, e o diagrama, que é da Aula 12. Se perguntarem por Newtonsoft, por duas pessoas gravando ao mesmo tempo ou por CSV, o Gabarito, seção 8, tem a resposta curta.

---

## 2. Antes da aula

### Um dia antes

A Aula 12, da entrega, é no **dia seguinte** ao desta aula no cronograma. Se der, imprima e teste o material **das duas**.

- [ ] Contar os vermelhos das frases 1 a 3 do semáforo da Aula 10 e escolher a pergunta da abertura (Critérios, seção 2).
- [ ] Fazer a AT03, a AT04 e a AT05 num computador do laboratório, do começo ao fim (PEN-05).
- [ ] Ver quem enviou a BE-NP1b. Para quem não fez, separar o `AT01_ProjetoParaLer` e combinar a nova data.
- [ ] Pensar nas duplas da AT01: **diferentes** das duplas da SA2. Junte quem tem facilidade de ler código com quem escreve explicações claras.
- [ ] Imprimir, por aluno: a AT01, a AT02, a AT03, a AT04 e o fechamento. Por dupla: a AT05. Separe algumas cópias da AT06 e da AT07. **Hoje não há cartas para cortar.**
- [ ] Compactar `Codigo_Fonte` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas** estão só lá. Entregue o `Material_Teorico.pdf` **depois da AT02** e o `Apresentacao.pdf` **depois da aula**.

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: copiar `AT02_FiscalDeJson`, `AT03_JogoSalvo` e `Exemplo_LeiturasDaPrensa` para uma pasta sua, abrir o Visual Studio e aumentar a fonte (**Ctrl** e a roda do mouse).
- [ ] Deixar `PontoDePartida_Aula10/SA1_CadastroDaOficina` num pen drive ou na pasta da rede, para a dupla que está sem projeto.
- [ ] Deixar `Gabaritos/Codigo/Turno_X` e `Turno_Y` numa pasta sua, **fechados**.
- [ ] Escrever no quadro as duas viagens: **gravar** = objeto → texto → arquivo; **carregar** = arquivo → texto → objeto. **Elas ficam lá até o fim.**

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT03, a AT04 e a AT05 | 2h | 30 min |
| Imprimir o caderno e formar as duplas da AT01 | 20 min | 10 min |
| Depois da aula: semáforo, ficha da dupla, N1 a N6 e registro | cerca de 4 min por dupla | o mesmo |

---

## 3. Passo a passo da aula

### E1 — Ler o projeto de outra pessoa (25 min · slides 1 a 7)

1. **O caminho de hoje (2 min · slides 1 e 2).** Leitura rápida. Na Aula 10, a oficina respondeu a cinco perguntas. Só que, quando o programa fecha, tudo some.
2. **A frase com mais vermelhos (3 min · slide 3).** Uma pergunta, uma resposta curta.

#### Atividade 1 — Ler o projeto de outra pessoa (AT01 · 18 min · slides 4 a 6)

| | |
|---|---|
| **O que vai ser ensinado** | Ler código que outra pessoa escreveu. É a devolutiva da BE-NP1b |
| **Ferramenta** | Visual Studio, com o projeto de cada um; o caderno |
| **O que esperar do aluno** | Quatro respostas escritas a partir do código, e não da explicação |

1. **Troquem de lugar (2 min · slide 5).** Dupla **diferente** da dupla da SA2. O projeto fica aberto, e a folha da explicação, virada. Quem não trouxe usa o `AT01_ProjetoParaLer`: ele lê e é lido do mesmo jeito.
2. **Leitura em silêncio (7 min).** **Quem fez não explica.** É a parte mais difícil da atividade. Se a pessoa que leu não entendeu, isso é a devolutiva.
3. **Conversa (6 min · slide 6).** Três minutos para cada um. Primeiro fala quem **leu**. Quem fez só diz "é isso" ou "faltou isto". Avise a troca aos 3 minutos.
4. **A própria lista (3 min).** Cada um volta ao lugar e marca N1 a N6 no **seu** projeto. Um "ainda não" ganha uma data.

**Circule com a lista da turma** e olhe dois itens em cada projeto: o **N4** (nenhum `if` pergunta o tipo) e o **N5** (a explicação com as próprias palavras). As 5 horas não presenciais entram no registro que a escola definir (PEN-09).

**Se o assunto virar crítica à pessoa,** volte ao código: "em que linha você viu isso?".

**Quem não fez a BE-NP1b** participa da leitura do mesmo jeito e combina com você quando entrega. Não vira castigo nem fica sem dupla.

**A ponte (2 min · slide 7).** "Desliguei o videogame sem salvar. O que acontece?" Todo mundo sabe. "E a oficina, quando fecha?" Mostre a figura.

<img src="../img/esquece_e_lembra.png" alt="Sem arquivo, o programa esquece. Com arquivo, ele grava antes de fechar e carrega quando abre" width="520">

### E2 — O fiscal de JSON (27 min · slides 8 a 14)

**O que é um JSON (7 min · slides 8 a 10).** Um arquivo de texto com regras. Aponte na figura: **colchetes**, uma lista; **chaves**, um objeto; aspas no texto; número sem aspas; vírgula entre um e outro; nada depois do último. Cinco regras, um minuto cada. Depois, a tabela dos tipos: eles já conhecem todos, com outro nome.

<img src="../img/partes_do_json.png" alt="Um arquivo JSON com as partes marcadas: colchetes, chaves, texto, número, true ou false e a vírgula" width="520">

#### Atividade 2 — O fiscal de JSON (AT02 · 18 min · slides 11 a 13)

| | |
|---|---|
| **O que vai ser ensinado** | Achar o defeito num JSON, no olho e com o Visual Studio |
| **Ferramenta** | Papel por 8 minutos; depois, o projeto `AT02_FiscalDeJson` |
| **O que esperar do aluno** | Apontar a linha e dizer a regra quebrada |

1. **No papel (8 min · slide 12).** Seis arquivos, em dupla. **Sem computador.** Passe pelas mesas sem corrigir.
2. **O programa fiscal (4 min · slide 12).** Executem e contem os pontos.

| Arquivo | O defeito | O que costuma acontecer |
|---|---|---|
| A | Nenhum | Acham defeito onde não tem |
| B | Falta vírgula, linha 2 | O programa diz 3. "Por que ele parou depois?" |
| C | `Fase` sem aspas, linha 3 | É o primeiro que acham |
| D | Nenhum: é uma lista | Estranham o colchete |
| E | Vírgula sobrando, linha 4 | É o que mais gente deixa passar |
| F | `7,5`, linha 3 | "Mas no Brasil é com vírgula!" No JSON, é com ponto |

3. **O conserto (6 min · slide 13).** Agora com o Visual Studio. Ele põe um risquinho **verde** no lugar do defeito. É um aviso, e não um erro: o programa compila. Só dá problema quando alguém lê o arquivo.

<img src="../img/vs_virgula_esquecida.png" alt="O arquivo JSON aberto no Visual Studio, com o risquinho verde depois de Rafa e o contador de avisos no rodapé" width="460">

**Onde a gente tropeçou (2 min · slide 14).** Levante a mão quem errou o E. A regra para levar: **olhe a linha indicada e a de cima**.

### E3 — O jogo que lembra (33 min · slides 15 a 22)

#### Atividade 3 — O jogo que lembra (AT03 · 30 min · slides 15 a 21)

| | |
|---|---|
| **O que vai ser ensinado** | Gravar uma lista de objetos num arquivo e carregar de volta |
| **Ferramenta** | Visual Studio, com o projeto `AT03_JogoSalvo` |
| **O que esperar do aluno** | Ver a fase subir a cada abertura e explicar de onde veio o número |

1. **Ele esquece, passo 1 (4 min · slide 16).** Executem **duas** vezes. Bia na fase 4, nas duas. "Ela jogou duas vezes. Cadê a primeira?"
2. **Onde o arquivo mora (slide 17).** Um minuto, antes de gravar. O programa executa em `bin\Debug\net10.0`. Três `../` chegam à pasta do projeto. O caminho já está pronto no código.

<img src="../img/tres_pastas.png" alt="As pastas AT03_JogoSalvo, bin, Debug e net10.0, e três setas para subir até a pasta do projeto" width="460">

3. **Gravar, passo 2 (8 min · slide 18).** Digite junto. O `JsonSerializer` cuida do **texto**; o `File`, do **arquivo**. Execute: a tela é igual. "Então não aconteceu nada?" Olhem o Gerenciador de Soluções.

<img src="../img/ida_e_volta.png" alt="Gravar: objetos, texto, arquivo. Carregar: arquivo, texto, objetos" width="520">

4. **Um dado por linha, passo 3 (4 min · slide 19).** O `formato` vai junto no `Serialize`. Peça para apontarem, no arquivo, uma lista, um objeto, um texto e um número.
5. **Carregar, passo 4 (10 min · slide 20).** Aqui muita gente se perde: **apagar** as quatro linhas que criam a lista. Se ficarem as duas coisas, aparece CS0128, porque `saves` foi criada duas vezes. Depois do `?? `, explique só isto: "se não vier nada, use uma lista vazia". Execute **três vezes** e ouça a turma: 5, 6, 7.
6. **Mexa no arquivo, passo 5 (4 min · slide 21).** O quarto jogador entra à mão. Quem esquecer a vírgula já sabe olhar o risquinho. Depois, a fase 99: o programa aceita. "Isso é hackear o save." Um arquivo aberto não protege nada.

<img src="../img/vs_arquivo_no_projeto.png" alt="O saves.json aberto e, à direita, marcado no Gerenciador de Soluções" width="520">

**Fechamento: dois programas, um arquivo (3 min · slide 22).** Abra o `Exemplo_LeiturasDaPrensa`. Quem gravou o `leituras.json` foi o sensor, com outro programa. O nosso lê, pergunta com o `Where` da Aula 10 e responde com o `resumo.json`.

```text
Leituras: 6
09:00  83 °C, acima de 80
11:00  86 °C, acima de 80
```

#### Erros que vão aparecer

| O que aparece | Causa | Pergunta |
|---|---|---|
| CS0103, `JsonSerializer` não existe | Faltou o `using System.Text.Json;` | "O que tem na primeira linha do seu arquivo?" |
| CS0128, `saves` já foi definida | Não apagou as quatro linhas | "Quantas vezes você criou a lista?" |
| `FileNotFoundException` | Apagou o arquivo ou errou o caminho | "O `saves.json` está no Gerenciador?" |
| `JsonException` | O arquivo foi mexido à mão | "Que linha ele diz? E a de cima?" |
| `JsonException`, `could not be converted` | `Deserialize<JogoSalvo>`, sem a lista | "O arquivo começa com `[` ou com `{`?" |
| Avisos CS8600 e CS8602 | Faltou o `??` | "E se não vier nada?" |

### Intervalo (15 min · slide 23)

### E4 — O save estragado (30 min · slides 24 a 31)

#### Atividade 4 — O save estragado (AT04 · 28 min · slides 24 a 30)

| | |
|---|---|
| **O que vai ser ensinado** | Tratar o erro sem perder os dados; descobrir por que um dado não volta |
| **Ferramenta** | Visual Studio, no projeto da AT03, com os dois arquivos da pasta `exemplos` |
| **O que esperar do aluno** | Ler a exceção; perceber que o próprio programa apagou os dados; achar o construtor |

1. **Parte A, estrague (6 min · slide 25).** Colar o arquivo sem a vírgula é mais seguro do que apagar no olho: todo mundo vê a mesma tela. Leia a exceção com a turma. Três palavras bastam: `JsonException`, `LineNumber` e o número. O computador conta do **zero**: 8 é a linha 9.

<img src="../img/vs_excecao_json.png" alt="O Visual Studio parado no Deserialize, com a janela da exceção: JsonException, LineNumber 8" width="560">

2. **Parte B, trate (12 min · slides 26 e 27).** Eles leram `try` e `catch` na Aula 3. Hoje, escrevem. Digite junto o bloco. Execute: o programa não caiu. **Faça uma pausa e festeje pouco.** Então: "abram o `saves.json`". Só tem `[]`. Silêncio na sala. **É o melhor momento da aula:** o programa que não cai apagou o jogo de todo mundo. Deixe a turma dizer onde pôr a cópia.
3. **Parte C, as moedas (10 min · slides 28 a 30).** A propriedade e o método são rápidos. Execute três vezes: 10, 10, 10. No arquivo, elas estão. **Não conte.** Pergunte: "quem monta o objeto quando o arquivo é lido?". Espere. Só depois mostre a figura.

<img src="../img/o_que_volta.png" alt="O construtor recebe jogador, fase e zerado. As moedas não têm lugar e voltam como zero" width="520">

**A regra do dia (2 min · slide 31).** A turma diz, e você escreve no quadro: **volta do arquivo o que o construtor recebe**.

#### Erros que vão aparecer

| O que aparece | Causa | Pergunta |
|---|---|---|
| CS0136, `saves` não pode ser declarado | O `List<JogoSalvo>` ficou dentro do `try` também | "Fora do `try` ela nasce. Dentro, ela recebe" |
| CS0246, `JsonException` | Falta o `using` | "Ela mora no mesmo lugar do `JsonSerializer`" |
| As moedas continuam em 10 | Pôs no construtor e não guardou | "O construtor recebeu. E depois?" |
| `InvalidOperationException`, `deserialization constructor` | O parâmetro se chama `m` ou `valor` | "O nome dele é o da propriedade?" |
| CS7036, falta um argumento | Ficou um `new JogoSalvo(...)` antigo | "Quem ainda cria jogo na mão?" |

### E5 — A oficina não esquece, em dupla (88 min · slides 32 a 47)

#### Antes do desafio (8 min · slides 32 a 36)

1. **O pedido (2 min · slide 32).** "Concluí a ordem 108 ontem. Hoje ela voltou." É a quinta de seis aulas da SA2.
2. **Do treino para a oficina (2 min · slide 33).** A turma completa a coluna da oficina antes de você ler.
3. **A ordem vira ficha (2 min · slide 34).** Por que não gravar a ordem direto? Dentro dela mora um `Equipamento`, que é **abstrato**: não existe `new Equipamento`. E a máquina já está no cadastro. Para o arquivo, vai o **nome** dela.

<img src="../img/ordem_vira_ficha.png" alt="A ordem, com o objeto e as regras, vira a ficha, só com dados, e vai para o arquivo. Na volta, é refeita pelos próprios métodos" width="540">

4. **Quem cuida do arquivo e quem digita (2 min · slides 35 e 36).** Uma classe só, a `ArquivoDeOrdens`. O começo e o fim dela estão prontos; faltam o `Gravar` e o `Carregar`. Hoje a **Pessoa 1** digita as Partes A e C; a **Pessoa 2**, as Partes B e D.

#### Atividade 5 — A oficina não esquece (AT05 · 80 min · slides 37 a 47)

| | |
|---|---|
| **O que vai ser ensinado** | Gravar e carregar objetos que têm regras; proteger os dados |
| **Ferramenta** | Visual Studio, Terminal e GitHub |
| **O que esperar do aluno** | A mesma tela com o `Program.cs` 54 linhas menor; a 108 concluída depois de fechar; a cópia do arquivo com erro |

| Quando | Parte | O que fazer |
|---|---|---|
| 0 a 6 min | Preparação: `git pull`, executar e guardar a tela no Bloco de Notas (slide 38) | A tela guardada é o gabarito da Parte B. Sem internet: **plano B** (abaixo) |
| 6 a 26 min | A — gravar (slides 39 e 40) | Commit e `git push` da Pessoa 1. Quem não tiver o `Gravar` aos 18 min recebe a AT07 |
| 26 a 48 min | B — carregar (slide 41) | **Troca de computador.** É a parte mais importante: não encurte |
| 48 a 64 min | C — o fim do turno, com o T2 e o T3 (slides 42 e 43) | **Troca de computador.** |
| 64 a 80 min | D — o arquivo com erro e o T4 (slides 44 e 45) | **Troca de computador.** É a AT04 de novo |

**Comece a conferir (slide 46) aos 45 min,** pela dupla mais adiantada. São cerca de 4 min por dupla. Pergunte sempre a quem **não** digitou aquela parte.

**A pasta `Arquivos` entra dentro do projeto.** Ela vai ao lado de `Maquinas` e `Ordens`. Se a dupla copiou a pasta de fora, `AT05_Arquivos`, o código compila do mesmo jeito, mas fica escondido uma gaveta abaixo. Arrume antes do commit.

**O `Gravar` são três linhas,** e cada uma é um passo do quadro: as fichas, o texto, o arquivo. A primeira usa o `Select` da Aula 10.

**Antes de apagar 55 linhas, respire.** O commit da Parte A é a rede de segurança: "se der errado, onde está a versão boa?". Quem estiver com medo comenta o bloco primeiro, compara as telas e só depois apaga.

**O T1 parece que não aconteceu nada.** É isso mesmo. Peça a prova: "mudem um tempo no `ordens.json` e executem". A tela muda. Depois, desfaçam.

**O `RefazerOrdem` já está pronto, e vale ler.** A ordem nasce de novo, recebe os serviços, é iniciada e concluída **pelos métodos dela**. Ninguém muda o status por fora. Pergunte: "por que ele não escreve o status direto?". Porque o `private set` não deixa, e ainda bem.

**O T2 é o ponto alto.** Digitam 108, fecham, abrem de novo: de 310 para **270** no cartão X, e de 325 para **285** no Y. Peça para a dupla ler o número em voz alta.

**No T3, a frase é deles.** Quem recusa é a regra que a própria dupla escreveu na Aula 4.

**No T4, o susto da AT04 volta, com dado de trabalho.** Quem esquecer o `GuardarCopia` perde o arquivo. Por isso o passo 1 manda guardar uma cópia na área de trabalho. Pergunte: "o que você diria ao supervisor?".

**O `git pull` recusado.** Acontece quando alguém executou, concluiu uma ordem de teste e não gravou. `git restore ordens.json` e `git pull`. Diga em voz alta o que o `restore` faz: **joga fora** o que mudou naquele arquivo.

#### Plano B, sem internet ou sem conta (PEN-10)

A dupla trabalha num computador só, o que tiver a versão da Aula 10. Para o histórico mostrar as duas pessoas, quem senta para digitar põe o próprio nome **neste repositório**, antes do commit:

```text
> git config user.name "Nome de quem digita"
> git config user.email "email-de-quem-digita@example.com"
```

O envio fica para o começo da Aula 12.

**Trio:** a terceira pessoa digita a Parte C, no computador dela, depois de um `git pull`.

**Dupla sem projeto, ou que não terminou a Aula 10:** entregue o `PontoDePartida_Aula10`, numa pasta nova. Antes da Parte A: `git init`, `dotnet new gitignore`, um commit do que recebeu e o primeiro envio (Guia do Git, seções 21 e 22). O que falta da Aula 10 vira estudo, com o caderno dela.

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Não sei começar o `Gravar`" | "Qual é a primeira caixa do quadro? E o que vai dentro dela?" |
| "`ArquivoDeOrdens` não existe" | "Em que gaveta ela está? O `Program.cs` sabe?" |
| "O arquivo saiu numa linha só" | "O `formato` foi junto?" |
| "O arquivo saiu com `\u00F3`" | "O `formato` foi junto?" |
| "`Could not be converted`, no Status" | "Quem gravou usou o `formato`. E quem leu?" |
| "`ordem101` não existe mais" | "Quem ainda chama pelo nome? A lista não resolve?" |
| "Concluí a 108 e a tela não mudou" | "Em que momento a pergunta aparece? E se você abrir de novo?" |
| "`Sequence contains no matching element`" | "Esse número está na lista? E o nome da máquina?" |
| "Sumiram as ordens" | "Abra o `ordens.json`. E a cópia?" |
| "O `git pull` foi recusado" | "Que arquivo ele cita? Você quer guardar aquela mudança?" |

**O envio recusado.** `git pull --no-edit` e depois `git push`. Guia do Git, seção 38.

O histórico esperado, com duas pessoas fictícias:

```text
> git log --oneline
152e9e7 Arquivo com erro não derruba o programa
c13e801 Conclusão da ordem antes de fechar
a956873 Ordens carregadas do arquivo
a00576e Ordens gravadas em JSON
af1299b A pergunta da outra dupla
```

**A ficha da dupla (BE-CS03).** Enquanto circula, anote **fatos**, sem nível. O fato novo de hoje: o que a dupla fez quando as ordens sumiram no T4. Alguém culpou o outro ou foram juntos atrás da cópia? (Critérios, seção 6.)

**Quem não vai terminar.** As Partes A e B são o essencial: sem elas, a Aula 12 trava. A Parte C pode ser terminada em casa. A Parte D pode ser feita nos primeiros minutos da Aula 12, com o seu gabarito aberto.

**Quem terminar antes** conclui a 107 e prevê o que muda, ou faz a AT06, individualmente (slide 47).

### E6 — Passa ou não passa? e o fechamento (22 min · slides 48 a 52)

1. **Passa ou não passa? (5 min · slide 48).** Um JSON por vez. Conte 5 segundos. No "já", polegar para cima ou para baixo. Uma pessoa diz **a regra**. São seis, cerca de 45 segundos cada.

| O JSON | Passa? | A regra |
|---|---|---|
| `{ "Time": "Azul", "Gols": 3 }` | Sim | |
| `{ "Time": Azul, "Gols": 3 }` | Não | Texto vai entre aspas |
| `[ 7, 8, 10 ]` | Sim | Uma lista de números também é JSON |
| `{ 'Time': 'Azul' }` | Não | As aspas são duplas |
| `{ "Nota": 8,5 }` | Não | Número quebrado usa ponto |
| `{ "Zerado": False }` | Não | É `false`, com minúscula |

2. **O que fica de hoje (4 min · slide 49).** A turma completa cada linha antes de você ler.
3. **O semáforo da aula e da dupla (6 min · slide 50).** Individual, no papel, **sem mostrar para o colega**. As frases 4 a 6 são as das últimas aulas. Recolha.
4. **A próxima aula (4 min · slide 51).** É a **entrega da SA2**. Chega um equipamento surpresa, e a oficina precisa receber sem mexer no que já funciona. Cada dupla apresenta. Quem ficou com algum "ainda não" nas Aulas 7 a 11 tem a Aula 12 para recuperar. **Não conte** qual é o equipamento.
5. **Antes de sair (3 min · slide 52).** Os quatro commits enviados? O `ordens.json` foi junto? Conta fechada no navegador **e** no Windows (Guia do Git, seção 27).

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O `saves.json` não aparece no Gerenciador de Soluções | A janela ainda não atualizou, ou o programa parou antes de gravar | Clicar em **Atualizar**; executar de novo e ler a tela |
| O Visual Studio avisa que o arquivo mudou fora do editor | O programa gravou por cima do arquivo aberto | Responder **Sim**, para recarregar. É o esperado |
| Editou o arquivo, executou, e a mudança sumiu | O programa ainda estava aberto e gravou depois | Fechar a janela do programa **antes** de editar |
| A pasta tem `saves.json` também dentro de `bin` | Um caminho com menos `../` | Conferir o caminho; apagar o arquivo que está em `bin` |
| O programa pede uma ordem, a pessoa aperta só Enter, e ele cai | `Convert.ToInt32` não converte um texto vazio (`FormatException`) | Digitar 0. Quem quiser tratar usa outro `catch` |
| O Visual Studio pergunta se quer continuar com a última compilação | Há um erro no código | Responder **Não** e ler a **Lista de Erros** |
| O Visual Studio completa o código sozinho, em cinza | É a sugestão automática | Ignorar e continuar digitando; **Esc** tira a sugestão |
| O `ordens_com_erro.json` foi no commit | Não apagaram a cópia antes do `git add .` | Apagar e fazer outro commit. Não atrapalha |
| Conflito no `ordens.json` | As duas pessoas concluíram ordens e gravaram | Escolher a versão certa com a dupla (Guia do Git, seções 41 e 42). Lembrar: uma pessoa por vez |
| O commit saiu com o nome de outra pessoa | O `user.name` do computador é de quem usou antes | `git config user.name "..."`, **dentro** da pasta do projeto. Vale do próximo commit em diante |
| O computador não abre o GitHub | Rede da escola ou bloqueio | Plano B |

---

## 5. Registro depois da aula

- Anote na tabela dos Critérios, seção 9: quais itens V1 a V8 ficaram "sim" em cada dupla.
- Anote N1 a N6 de cada pessoa e quem ainda não entregou a BE-NP1b.
- Conte os vermelhos das frases 1 a 3: a Aula 12 começa pela frase com mais vermelhos.
- Junte as cinco folhas de semáforo e as fichas das duplas (Aulas 7 a 11). A inteligência emocional (BE-CS03) recebe nível na Aula 12: cada pessoa precisa ter fatos anotados.
- Separe quem precisa de recuperação e em qual critério: na Aula 12 há um tempo para isso.
- Anote os tempos reais das Partes A e B da AT05: são os que mais podem variar.
- Anote quantos descobriram sozinhos que o construtor não recebia as moedas.
