# Guia do docente — tutorial para aplicar a Aula 9 (BE-A009) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_009.md`;
> - lista V1 a V8, ficha da dupla, BE-NP1b e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_009.md`;
> - guias das ferramentas, os mesmos de Lógica: Visual Studio, seções 9, 10, 21 e 23; Git, seções 20 a 23, 27 e 38; draw.io, seções 7 a 9;
> - prender uma linha com triângulo no draw.io: Material Teórico da Aula 8, seção 11;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (54 slides).
>
> **Sobre as telas.** As imagens do Visual Studio e do draw.io são capturas reais de 25/12/2026. As saídas do console e do Git aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 22 | 1-7 | **Atividade 1** — A fila de if | O problema de perguntar o tipo | Papel; **Visual Studio** | Achar quem foi esquecido no `else` |
| E2 | 20 | 8-14 | **Atividade 2** — O mesmo pedido; demonstração | Um pedido, muitas respostas; a palavra polimorfismo | **Cartas de papel**; Visual Studio | Dizer que o pedido não mudou |
| E3 | 43 | 15-23 | **Atividade 3** — Todos atacam | `abstract` no método, `override`; o `virtual` | **Visual Studio** | O ataque do arqueiro sem ajuda |
| — | 15 | 24 | Intervalo | — | — | — |
| E4 | 32 | 25-33 | **Atividade 4** — A sala do barril; demonstração | Família ou habilidade; a interface | **Placas de papel**; **Visual Studio** | A classe `Porta` sem ajuda |
| E5 | 85 | 34-49 | **Atividade 5** — Façam a sua inspeção, em dupla | O polimorfismo no projeto de verdade | **Visual Studio**; **draw.io**; **Terminal**; **GitHub** | Oito linhas em um `foreach` só |
| E6 | 23 | 50-54 | A atividade para casa e o fechamento | Resumo; semáforo da aula e da dupla | Projetor; papel | Sair com o tema da BE-NP1b escolhido |

Soma: 22 + 20 + 43 + 32 + 85 + 23 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Duas frases para repetir o dia todo:** "quem pede não precisa saber quem responde" e "é um ou sabe?".

**O caminho da aula.** Cada ideia aparece no papel, no treino e só depois na oficina:

| Etapa | O que entra de novo | Onde volta no desafio |
|---|---|---|
| AT01 | A fila de `if` esquece alguém calada | Por que não perguntar "é prensa ou é torno?" |
| AT02 | Um pedido, muitas respostas | O relatório que só diz "façam a sua inspeção" |
| AT03 | A promessa e a resposta | Parte A: `Equipamento` promete, `Prensa` e `Torno` respondem |
| AT04 | O contrato | Parte B: o quadro de ferramentas, que não é equipamento |

**O que não entra hoje:** escolher na lista só quem está acima do limite. É a pergunta da Aula 10, com o LINQ. Se perguntarem por `is`, por dois contratos ou por interface com chaves, o Gabarito, seção 9, tem a resposta curta e testada.

---

## 2. Antes da aula

### Um dia antes

A Aula 10 é no dia seguinte ao da Aula 9 no cronograma. Imprima e teste **antes das duas**.

- [ ] Contar os vermelhos das frases 1 a 3 do semáforo da Aula 8 e escolher a pergunta da abertura (Critérios, seção 2).
- [ ] Fazer a AT03, a AT04 e a AT05 num computador do laboratório, do começo ao fim (PEN-05). **Teste o Renomear em cima do nome do método** (Ctrl + R, Ctrl + R): o atalho pode mudar conforme o perfil de teclado.
- [ ] Imprimir `../Atividades/Cartas_AT02.pdf`, 1 página A4 por grupo de quatro. São oito cartas: sete papéis e uma em branco. Corte e embaralhe.
- [ ] Imprimir `../Atividades/Placas_AT04.pdf`, 1 página A4 por dupla. Corte ao meio: **É UM** e **SABE**. Se guardou as placas É UM da Aula 8, elas servem.
- [ ] Imprimir, por aluno: a AT01, a AT02, a AT03, a AT04, o fechamento e o `Roteiro_BE-NP1b.pdf`. Por dupla: a AT05. Separe algumas cópias da AT06 e da AT07.
- [ ] Combinar com a coordenação o horário de laboratório ou biblioteca para quem precisa de computador na BE-NP1b.
- [ ] Compactar `Codigo_Fonte` e a pasta `Atividades/drawio` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas** estão só lá. Entregue o `Material_Teorico.pdf` **depois da AT02** e o `Apresentacao.pdf` **depois da aula**.

<img src="../Atividades/img/cartas_at02.png" alt="As oito cartas da AT02: goleira, guitarrista, cozinheiro, streamer, bombeira, motorista de ônibus, mágico e uma em branco" width="430">

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: copiar `AT01_AFilaDeIf`, `AT03_TodosAtacam`, `Exemplo_TreinoDoTime`, `Exemplo_NaTomada` e `NP1b_CadaUmDoSeuJeito` para uma pasta sua, abrir o Visual Studio e aumentar a fonte (**Ctrl** e a roda do mouse).
- [ ] Deixar `PontoDePartida_Aula8/SA1_CadastroDaOficina` num pen drive ou na pasta da rede, para a dupla que está sem projeto.
- [ ] Deixar `Gabaritos/Codigo/Turno_X` e `Turno_Y` numa pasta sua, **fechados**.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT03, a AT04 e a AT05 | 2h30 | 30 min |
| Imprimir e cortar as cartas e as placas; imprimir o caderno | 20 min | 5 min |
| Depois da aula: semáforo, ficha da dupla e registro | cerca de 3 min por dupla | o mesmo |

---

## 3. Passo a passo da aula

### E1 — A arqueira que faz magia (22 min · slides 1 a 7)

1. **O caminho de hoje (2 min · slides 1 e 2).** Leitura rápida. A lista de equipamentos já existe. Hoje ela aprende a pedir.
2. **A frase com mais vermelhos (3 min · slide 3).** Uma pergunta, uma resposta curta. Anote no quadro quem ainda tem o diagrama da Aula 8 para terminar.

#### Atividade 1 — A fila de if (AT01 · 15 min · slides 4 a 6)

| | |
|---|---|
| **O que vai ser ensinado** | Nada novo: ler uma fila de `if` e ver o que ela esconde |
| **Ferramenta** | Papel por 7 minutos; depois, o Visual Studio |
| **O que esperar do aluno** | A tabela preenchida antes de executar |

1. **Papel (7 min · slide 5).** **Não vale nota.** Silêncio. Passe pelas mesas sem corrigir.
2. **Tela (4 min · slide 6).** Cada um abre `AT01_AFilaDeIf` e executa. A Nina, que é arqueira, cria uma barreira de magia.
3. **Conversa (4 min).** Conte as mãos e use a tabela da seção 3 dos Critérios.

| Pergunta | Resposta | O erro mais comum |
|---|---|---|
| Tabela | Nina: flecha certeira; barreira de magia | Inventar uma defesa de arqueira |
| 3 | Não avisou | "Avisou, porque apareceu errado" |
| 4 | Dois métodos; com dez ações, dez | "Um" |
| 5 | O próprio arqueiro | "O programador". Peça: "e qual classe?" |

**Não deixe consertar com mais um `else if`.** Alguém vai querer. Diga: "e quando chegar a curandeira?".

**A ponte (2 min · slide 7).** Mostre o desenho da fila crescendo: uma para cada ação. O esquecido está em vermelho.

<img src="../img/fila_de_if.png" alt="A fila de if em Atacar e em Defender. No Defender, o arqueiro caiu no else e cria uma barreira de magia" width="500">

### E2 — O mesmo pedido (20 min · slides 8 a 14)

#### Atividade 2 — O mesmo pedido (AT02 · 14 min · slides 8 a 11)

| | |
|---|---|
| **O que vai ser ensinado** | Quem pede não precisa saber quem vai responder |
| **Ferramenta** | Oito cartas por grupo. Sem computador |
| **O que esperar do aluno** | Uma frase curta, no jeito do papel que tirou |

1. **Cartas (2 min · slides 8 e 9).** Grupos de quatro. Cada um pega uma carta e **não mostra**.
2. **Três rodadas (8 min · slide 10).** Fale o pedido uma vez só, para a sala toda, com voz de técnico: **"Comece o trabalho!"**. Trinta segundos para escrever. Uma pessoa por vez lê, e o grupo adivinha. Depois, cartas novas. Os outros pedidos: **"Se proteja!"** e **"Comemore!"**. São cerca de 2 min e 40 s por rodada.
3. **A carta em branco.** Na terceira rodada, ela tem que entrar. Quem pegar inventa um papel.
4. **Fechamento (4 min · slide 11).** As três perguntas. A do meio vale a aula: "entrou um papel que nem existia. **Eu mudei o pedido?**".

| O que costuma acontecer | O que perguntar |
|---|---|
| "Não sei o que uma bombeira faz primeiro" | "O que você faria, se fosse?" |
| A pessoa diz o nome do papel | "Agora sem dizer quem é" |
| O grupo pede a resposta certa | "Quem sabe a resposta aqui? Eu ou você?" |

**O nome (2 min · slide 12).** Um pedido, muitas formas de responder: **polimorfismo**. Escreva a palavra no quadro uma vez e siga. A ideia já está na mesa deles.

**Demonstração — O treino do time (4 min · slides 13 e 14).** Abra o `Exemplo_TreinoDoTime` e execute. Mostre só o `foreach`: "onde o programa pergunta a posição do jogador?" Não pergunta. Abra a `Jogador.cs` e a `Goleiro.cs`, lado a lado, sem explicar as palavras: "alguém prometeu, alguém respondeu". As palavras são da AT03.

```text
TREINEM!
- Caio defende 20 pênaltis
- Duda cabeceia 25 bolas para longe
- Bia chuta 40 vezes a gol
- Rafa chuta 25 vezes a gol
```

### E3 — Todos atacam (43 min · slides 15 a 23)

#### Atividade 3 — Todos atacam, cada um do seu jeito (AT03 · 40 min, mais 3 de conversa · slides 15 a 23)

| | |
|---|---|
| **O que vai ser ensinado** | Prometer na base com `abstract` e responder na derivada com `override` |
| **Ferramenta** | Visual Studio, com o projeto `AT03_TodosAtacam` |
| **O que esperar do aluno** | Usar a Lista de Erros como lista de tarefas; escrever o ataque do arqueiro sem ajuda |

1. **A promessa, passos 1 e 2 (10 min · slides 16 e 17).** No passo 1, todos pedem o ataque, e o programa não compila: o `Personagem` não sabe atacar. "Mas o guerreiro sabe?" Ainda não, e o `foreach` só enxerga o que a base promete. No passo 2, escreva a promessa junto: **ponto e vírgula, sem chaves**. Execute.

<img src="../img/vs_tres_devem.png" alt="O Visual Studio com o Guerreiro sublinhado e três erros CS0534 na Lista de Erros: Arqueiro, Guerreiro e Mago" width="540">

**Pare aqui.** "Isto é um erro ou uma lista de tarefas?" São três nomes devendo uma resposta. Compare com a AT01: lá, ninguém avisou.

2. **As respostas, passos 3 a 5 (14 min · slides 18 e 19).** O guerreiro, juntos. Execute: são dois erros. O mago, com perguntas: "que método do mago gasta mana?". O arqueiro é deles: **não ajude nos primeiros 4 minutos** e conte quantos conseguem.
3. **Quem escolhe a resposta é o objeto (3 min · slide 20).** Aponte para o `foreach`: a variável é um `Personagem`. "Como o programa sabe que é a bola de fogo?" O objeto nasceu com `new Mago` e continua mago, em qualquer lista.

<img src="../img/quem_escolhe.png" alt="A variável é um Personagem e diz o que dá para pedir. O objeto é um Mago e diz como fazer" width="500">

4. **O tipo novo, passo 6 (8 min · slide 21).** A curandeira não ataca: cura. É a resposta **dela** para o mesmo pedido. A pergunta do fim: "que linha do `foreach` você mudou?". Nenhuma. Espere a turma dizer.
5. **Quebrar de propósito, passos 7 e 8 (5 min · slide 22).** Apagam só a palavra `override`. O aviso amarelo diz a palavra que falta. No passo 8, volte à Nina da AT01.
6. **O `virtual` (3 min · slide 23).** Só você digita. Na `Personagem`, um `Defender` com `virtual` e a resposta padrão; no `Guerreiro`, o `override`. Execute: só a Bruna responde diferente. "`abstract` obriga. `virtual` deixa escolher."

#### Erros que vão aparecer

| O que aparece | Causa | Pergunta |
|---|---|---|
| CS0534 | Alguém ainda não respondeu, ou o nome está diferente | "Que nome a mensagem diz?" |
| Aviso CS0114 | Falta a palavra `override` | "Leia o aviso até o fim. Ele diz a palavra" |
| CS0115 | `override` num nome que a base não prometeu | "Está escrito igual nos dois lugares?" |
| CS0500 | Pôs chaves na promessa | "A base sabe como atacar?" |
| CS1002, `; esperado` | Faltou o ponto e vírgula da promessa | "Como termina uma promessa?" |
| CS0508 | A resposta não é um texto | "O que a base prometeu entregar?" |

### Intervalo (15 min · slide 24)

### E4 — A sala do barril (32 min · slides 25 a 33)

#### Atividade 4 — A sala do barril (AT04 · 28 min · slides 25 a 31)

| | |
|---|---|
| **O que vai ser ensinado** | Decidir entre a família e a habilidade; escrever e cumprir uma interface |
| **Ferramenta** | Placas de papel; Visual Studio, no projeto da AT03 |
| **O que esperar do aluno** | Levantar SABE para o pato e o avião; escrever a `Porta` sem ajuda |

1. **Parte A, as placas (6 min · slides 26 e 27).** Leia o par, conte 10 segundos e diga "já!". Um par explica. São cerca de 45 segundos por par, e o resto é para o desenho do slide 27.

| Par | Resposta | O que costuma acontecer |
|---|---|---|
| 1, guerreiro e mago | É um | Fácil: é da AT03 |
| 2, celular e violão | Sabe | "São instrumentos". "Todo celular é um instrumento?" |
| 3, gato e cachorro | É um | Fácil |
| 4, pato e avião | Sabe | O melhor da rodada. Deixe rir |
| 5, prensa e torno | É um | É a Aula 8 |
| 6, prensa e quadro de ferramentas | Sabe | Silêncio. Guarde: é a Parte B da AT05 |

<img src="../img/familia_ou_habilidade.png" alt="É UM junta a mesma família e pede classe base. SABE junta a mesma habilidade e pede interface" width="500">

2. **O contrato (dentro da Parte B · slide 28).** Um contrato diz **o que**, e não diz **como**. Quem assina se compromete.
3. **Parte B, itens 1 a 3 (6 min · slide 29).** O item 1 é só para pensar: barril que ataca. A interface nasce com **Adicionar > Classe** e a troca de uma palavra. No item 3, a `Personagem` assina, e nada reclama: ela já tinha as duas coisas.
4. **Itens 4 e 5 (8 min · slide 30).** O barril assina vazio. São dois erros, um para cada item do contrato. Agora ele cumpre. **Sem `override`:** não há resposta da base para trocar.

<img src="../img/vs_contrato_vazio.png" alt="O Visual Studio com a classe Barril vazia, IAtingivel sublinhado e dois erros CS0535" width="540">

5. **Itens 6 a 8 (8 min · slide 31).** A explosão. A `Porta` é deles: conte quantos conseguem sozinhos. A pergunta 8 fecha: a lista só enxerga o que está no contrato.

#### Erros que vão aparecer

| O que aparece | Causa | Pergunta |
|---|---|---|
| CS0535 | Assinou e não escreveu tudo | "O que a mensagem diz que falta?" |
| CS0737 | Faltou `public` no método | "O contrato é público. E o seu método?" |
| CS0115 | Pôs `override` no barril | "Que resposta da base você está trocando?" |
| CS1503, no `Add` | A classe não assinou | "Leia a primeira linha da classe" |
| CS0246 | Faltou o `using` da pasta `Cenario` | "Em que pasta está o contrato?" |

**Classe abstrata ou interface? (4 min · slides 32 e 33).** A tabela, em 2 minutos: uma frase para cada lado. Depois, a demonstração.

**Demonstração — Na tomada.** Abra o `Exemplo_NaTomada` e execute. Celular, patinete e controle não são parentes, mas todos recarregam. "O controle nem tem o dado `Bateria`. Ele quebrou o contrato?" Não: o contrato só pede o nome e os minutos.

```text
NA TOMADA
- Celular da Bia: faltam 45 min
- Patinete do Téo: faltam 200 min
- Controle do videogame: faltam 90 min
```

### E5 — Façam a sua inspeção, em dupla (85 min · slides 34 a 49)

#### Antes do desafio (9 min · slides 34 a 38)

1. **O pedido do supervisor (3 min · slides 34 e 35).** "Quero um relatório só, com tudo o que passa por inspeção de manhã." É a terceira de seis aulas da SA2.
2. **Do treino para a oficina (2 min · slide 36).** A turma completa a coluna da oficina antes de você ler.
3. **Apagar também é programar (2 min · slide 37).** A dupla vai apagar duas tabelas que fez na Aula 8. Está tudo no Git: nada se perde. As tabelas serviram para mostrar o problema.
4. **Os papéis invertem (2 min · slide 38).** Hoje a **Pessoa 1** digita as Partes A e D; a **Pessoa 2**, as Partes B e C. As duas começam com `git pull`.

#### Atividade 5 — Façam a sua inspeção (AT05 · 76 min · slides 39 a 49)

| | |
|---|---|
| **O que vai ser ensinado** | Trocar a fila de tipos por um pedido só, num programa que já funciona |
| **Ferramenta** | Visual Studio, draw.io, Terminal e GitHub |
| **O que esperar do aluno** | Um `Program.cs` menor no fim da Parte A; oito linhas na B; o relatório intacto na C; o diagrama versão 4 |

| Quando | Parte | O que fazer |
|---|---|---|
| 0 a 6 min | Preparação: `git pull`, executar e anotar as linhas do `Program.cs` | Quem tem envio da Aula 8 para terminar resolve agora. Sem internet: **plano B** (abaixo) |
| 6 a 30 min | A — um pedido só (slides 40 e 41) | É a AT03 de novo. Quem não tiver a promessa e as duas respostas aos 18 min recebe a AT07. Commit e `git push` da Pessoa 1 |
| 30 a 52 min | B — o quadro de ferramentas (slides 42 a 44) | **Troca de computador.** A Pessoa 2 começa com `git pull`. É a AT04 de novo: a `Porta` aberta ao lado é o modelo |
| 52 a 62 min | C — a segunda medida (slide 45) | Os blocos são colados. O que a dupla escreve é a medida e o `||` |
| 62 a 76 min | D — o diagrama, versão 4 (slides 46 e 47) | **Troca de computador.** Quem não terminar traz na Aula 10 |

**Comece a conferir (slide 48) aos 45 min,** pela dupla mais adiantada. São cerca de 4 min por dupla. Pergunte sempre a quem **não** digitou aquela parte.

**A Parte A tem três momentos.** Renomear, e a tela não muda. Prometer, e aparecem dois erros e dois avisos: a palavra que falta está no aviso. Fazer o relatório, e só então apagar as tabelas antigas. **Nessa ordem:** quem apaga primeiro fica sem ter com o que comparar.

**O item 6 da Parte A** é o que mais embaralha. As listas `prensas` e `tornos` só existiam para as tabelas. Sem as tabelas, sobra uma lista só. Se a dupla se perder, deixe as três listas e siga: a tela é a mesma, e a limpeza pode ser feita na conferência.

**Mostre a contagem.** O nosso `Program.cs` foi de 166 para 144 linhas, e o programa diz mais do que antes. O commit apaga 40 linhas e escreve 24.

**A pergunta do item 2 da Parte B** é o coração do dia: "todo quadro de ferramentas é um equipamento?". A tentação é grande, porque herdar já traria o `Nome` pronto. Pergunte: "e que ano vocês vão pôr no quadro?".

**A classe `Equipamento` assina, e nada mais.** Alguns alunos procuram o que falta escrever. Não falta nada: a promessa `abstract` já cumpre o contrato, e quem responde são as derivadas.

**Os testes T2 e T3 não compilam, e é bom.** O quadro não vai para a manutenção. O compilador recusou uma ideia errada antes de o programa existir.

**A Parte C prova a aula.** Entrou uma medida em cada máquina. O `foreach` não mudou, a `Equipamento` não mudou, o contrato não mudou. A PRENSA-11 estava no limite da temperatura, e a vibração a denunciou.

**Duas ferramentas a menos no quadro.** Uma conversa de um minuto: onde elas podem estar? Uma ferramenta esquecida dentro da máquina é perigo. O programa conta; quem procura, antes de ligar, é uma pessoa, com o procedimento da empresa.

**No diagrama, um clique só.** Para duplicar a linha, clicar **uma vez** nela e teclar **Ctrl + D**. Com o segundo clique, o draw.io escolhe a caixa inteira, e a cópia é da caixa. **Ctrl + Z** e tentar de novo.

<img src="../Atividades/img/tela_01_linha_nova.png" alt="A caixa Equipamento com a linha nova escolhida embaixo, em itálico, e as bolinhas azuis em volta dela" width="330">

#### Plano B, sem internet ou sem conta (PEN-10)

A dupla trabalha num computador só, o que tiver a versão da Aula 8. Para o histórico mostrar as duas pessoas, quem senta para digitar põe o próprio nome **neste repositório**, antes do commit:

```text
> git config user.name "Nome de quem digita"
> git config user.email "email-de-quem-digita@example.com"
```

O envio fica para o começo da Aula 10.

**Trio:** a terceira pessoa digita a Parte C, no computador dela, depois de um `git pull`.

**Dupla sem projeto, ou que não terminou a Aula 8:** entregue o `PontoDePartida_Aula8`, numa pasta nova. Antes da Parte A: `git init`, `dotnet new gitignore`, um commit do que recebeu e o primeiro envio (Guia do Git, seções 21 e 22). O que falta da Aula 8 vira estudo, com o caderno dela.

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Quero pôr um `if` para saber se é torno" | "E se você só pedir a inspeção?" |
| "Apareceram dois erros e dois avisos" | "Leia o aviso até o fim. Que palavra ele pede?" |
| "Apaguei as tabelas, e sumiu tudo" | "O relatório novo já estava pronto?" |
| "O quadro não entra na lista de equipamentos" | "Ele é um equipamento?" |
| "`Inspecoes` ficou sublinhado de vermelho" | "A pasta e o `namespace` têm o mesmo nome?" |
| "O barril não tinha `override`. O quadro tem?" | "Ele está trocando a resposta de quem?" |
| "O `foreach` reclama do `quadro01`" | "Que tipo está escrito antes do `item`?" |
| "Colei o bloco, e apareceu erro" | "O bloco diz o lugar dele. Está nesse lugar?" |
| "O colega enviou, e aqui não mudou nada" | "O que a gente digita para trazer?" |
| "`[rejected]`" | "Tem alguma coisa lá que falta aqui?" |

**O envio recusado.** `git pull --no-edit` e depois `git push`. Guia do Git, seção 38.

O histórico esperado, com duas pessoas fictícias:

```text
> git log --oneline
fa67cf9 Diagrama de classes, versão 4
f8b686a A inspeção confere duas medidas
640417d O quadro de ferramentas entra na inspeção
32c959c Cada equipamento faz a sua inspeção
41513f5 Diagrama de classes, versão 3
```

**A ficha da dupla (BE-CS03).** Enquanto circula, anote **fatos**, sem nível. O fato novo de hoje: como a dupla conversou antes de apagar o que uma das pessoas escreveu (Critérios, seção 6).

**Quem não vai terminar.** As Partes A e B prontas já são o polimorfismo e a interface inteiros. A Parte C leva 10 minutos no começo de outra aula. A Parte D fica para a Aula 10.

**Quem terminar antes** faz a AT06, individualmente (slide 49). O item 5 traz de volta o `virtual`.

### E6 — A atividade para casa e o fechamento (23 min · slides 50 a 54)

1. **A atividade para casa (7 min · slide 50).** Entregue o roteiro da **BE-NP1b**. Execute o `NP1b_CadaUmDoSeuJeito` (1 min): o Skatista é o modelo. Leia com a turma: três tipos, tema do aluno, um dado próprio em cada um, meia página de explicação. São **5 horas**, com entrega na Aula 11. Dê 2 minutos para cada um escrever o tema e ouça três. **Personagem inventado, e não um colega:** diga isso em voz alta. **Pergunte, sem expor ninguém, quem precisa de computador:** peça para falar com você no fim da aula e informe o horário combinado com a coordenação.
2. **O que fica de hoje (4 min · slide 51).** A turma completa cada linha antes de você ler.
3. **O semáforo da aula e da dupla (6 min · slide 52).** Individual, no papel, **sem mostrar para o colega**. As frases 4 a 6 são as das últimas aulas. Recolha.
4. **Próxima aula (3 min · slide 53).** O relatório mostra tudo. O supervisor quer só o que está acima do limite, do pior para o melhor. Com o que a turma sabe, daria um `foreach` com `if` para cada pergunta. É a Aula 10, amanhã no cronograma. Lembre quem ficou com o diagrama para terminar.
5. **Antes de sair (3 min · slide 54).** Todos os commits enviados? Conta fechada no navegador **e** no Windows (Guia do Git, seção 27).

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O **Ctrl + R, Ctrl + R** não faz nada | O perfil de teclado é outro, ou o cursor não está no nome | Botão direito no nome e **Renomear** |
| O Visual Studio pergunta se quer continuar com a última compilação | Há um erro no código | Responder **Não** e ler a **Lista de Erros** |
| A tela não mudou depois de um erro | A última versão boa foi executada | O mesmo: ler a **Lista de Erros** |
| O arquivo novo veio com `internal class` | É o modelo do Visual Studio | Trocar por `public class` ou `public interface` |
| A pasta `Inspecoes` foi criada com outro nome, e os `using` não batem | O `namespace` segue o nome da pasta no momento em que o arquivo nasce | Renomear a pasta e o `namespace`, para ficarem iguais |
| O `git pull` diz que há mudanças locais que seriam perdidas | A pessoa mexeu no projeto em casa e não gravou | `git add .`, `git commit` e depois `git pull --no-edit`. Se der conflito, Guia do Git, seções 41 e 42 |
| O commit saiu com o nome de outra pessoa | O `user.name` do computador é de quem usou antes | `git config user.name "..."`, **dentro** da pasta do projeto. Vale do próximo commit em diante |
| A ligação do draw.io não gruda | Soltou antes de a borda ficar azul | Repetir, soltando em cima do **nome** da caixa |
| O **Ctrl + D** duplicou a caixa inteira | Foram dois cliques, e a caixa ficou escolhida | **Ctrl + Z**, clicar fora e clicar **uma vez** na linha |
| Os acentos do bloco copiado saíram trocados | O arquivo foi aberto num programa antigo | Abrir de novo com o Bloco de Notas |
| O computador não abre o GitHub | Rede da escola ou bloqueio | Plano B |

---

## 5. Registro depois da aula

- Anote na tabela dos Critérios, seção 10: quais itens V1 a V8 ficaram "sim" em cada dupla e se o diagrama ficou para a Aula 10.
- Anote o tema de cada um na BE-NP1b e quem precisa de computador. Confirme o horário com a coordenação.
- Conte os vermelhos das frases 1 a 3: a Aula 10 começa pela frase com mais vermelhos. Ela é no dia seguinte: conte ainda hoje.
- Leia as três folhas da mesma pessoa (Aulas 7, 8 e 9). Quem marcou "ainda não" três vezes na mesma frase merece uma conversa em separado.
- Anote quantos escreveram o ataque do arqueiro e a `Porta` sozinhos.
- Anote os tempos reais das Partes A e B da AT05: são os que mais podem variar.
- Guarde as cartas e as placas para a próxima turma.
