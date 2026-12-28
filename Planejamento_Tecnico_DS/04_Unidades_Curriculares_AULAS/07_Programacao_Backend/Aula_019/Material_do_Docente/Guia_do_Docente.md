
# Guia do docente — tutorial para aplicar a Aula 19 (BE-A019) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_019.md`;
> - critérios, listas de verificação e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_019.md`;
> - ficha das 16 aulas da SA4: `../Avaliacao/Acompanhamento_SA4.md`;
> - plano B: `Plano_B/LEIA-ME.md`;
> - guias do Visual Studio e do Git, os mesmos de Lógica;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (53 slides).
>
> **Sobre as telas.** São capturas reais, feitas em 28/12/2026 com o Visual Studio 2026, o Terminal do Windows e o Microsoft Edge. Nelas a porta é **5080**. Na sala, cada projeto recebe a sua.

---

## 1. A sequência didática da aula

**Duas frases para repetir o dia todo:**

- antes do intervalo: "**primeiro o combinado, depois o código**";
- depois do intervalo: "**uma coisa, um controller**".

**Hoje começa o projeto da UC.** São 16 aulas, da 19 à 34, em dupla. Por isso a primeira metade é **sem computador**: a dupla escreve o que a API vai responder e em que ordem vai fazer. Na segunda metade, cada um cria uma API com você, com o campeonato, e só depois a dupla cria a da oficina.

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 20 | 1-7 | O projeto, as etapas, os critérios, as duplas | O que será entregue e como será avaliado | Caderno, página 2 | Saber o que é cobrado, desde o começo |
| E2 | 20 | 8-12 | **Atividade 1** — Cada um por si | Por que combinar antes; entra, faz, sai | Papel | Ver que dois certos podem não funcionar juntos |
| E3 | 40 | 13-19 | **Atividade 2** — A tabela de rotas | Entrada, processamento e saída de cada rota | Papel | Oito rotas escritas **antes** do código |
| E4 | 20 | 20-26 | **Atividade 3** — O quadro do projeto | Dividir, pôr em ordem, dizer quando está pronto | Kit de cartões | Dois cartões em FAZENDO, com nome |
| — | 15 | 26 | Intervalo | — | — | — |
| E5 | 45 | 27-38 | **Atividade 4** — A primeira rota | Projeto com *controllers*; o endereço é uma soma | **Visual Studio**, navegador | A lista e o líder no navegador |
| E6 | 65 | 39-48 | **Atividade 5** — A API da oficina nasce | O mesmo, em dupla, no GitHub | Visual Studio, Terminal, **GitHub** | A API nos dois computadores |
| E7 | 15 | 49-53 | O combinado, a organização, a Aula 20, fechamento | Planejar o próprio trabalho | Papel | Um cartão, uma ação e um lugar |

Soma: 20 + 20 + 40 + 20 + 45 + 65 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Como formar as duplas.** Decida **antes** da aula. São 16 aulas juntas:

- olhe o BE-SA3-CR02 (criar, rodar, instalar): junte quem já faz com quem ainda está pegando, mas sem um abismo entre os dois;
- olhe a ficha da autonomia: evite dois que só chamam o docente;
- veja quem falta muito. Um trio protege melhor essa pessoa;
- número ímpar: um trio, com três papéis (seção 5, E6);
- não peça que a turma escolha na hora: alguém sempre sobra.

---

## 2. O assunto em uma página, para entrar em aula com segurança

**O que é uma tabela de rotas?** É o combinado entre quem faz a API e quem usa. Cada linha diz o método, o endereço, o que entra, o que a API faz e o que sai. **Rota** é a dupla método + endereço. É como o mapa de botões de um jogo: quem fez o jogo e quem joga leram o mesmo mapa.

**O que é um *controller*?** É uma classe que atende os pedidos de **uma** coisa. Na Aula 17, cada endereço era uma linha no `Program.cs`. Com três, ótimo. Com oito, e com conferências, vira bagunça. Agora, os times ficam no `TimesController`; as ordens, no `OrdensController`.

<img src="../img/controller_por_partes.png" alt="O TimesController por partes: o endereço da classe, a lista, o HttpGet e o método que devolve a lista" width="520">

| A dúvida | Em uma frase |
|---|---|
| O que são os colchetes `[ ]` em cima da classe? | Etiquetas que o *framework* lê. O nome é **atributo** |
| `[ApiController]` faz o quê? | Avisa: "esta classe atende uma API". Na Aula 21, ajuda a conferir os dados que chegam |
| `: ControllerBase` faz o quê? | É herança, da Aula 6. Traz pronto o que todo *controller* precisa. A Aula 20 usa o primeiro presente: o 404 |
| Quem acha a minha classe? | O `app.MapControllers()`, no `Program.cs`. Ele procura todas |
| O nome do método aparece no endereço? | Não. `Listar` e `Lider` são para quem lê o código |

**O endereço é uma soma.** O pedaço da classe mais o pedaço do método:

<img src="../img/endereco_montado.png" alt="api/times, da classe, mais lider, do método, dá /api/times/lider" width="520">

**Por que deixar o estilo da Aula 17?** Ele não está errado. A Microsoft mantém os dois. O projeto da oficina vai ter muitas rotas, regras e testes, e o *controller* já separa cada coisa no seu lugar. A partir da Aula 23, essa separação cresce.

**As perguntas que costumam aparecer, e até onde ir hoje:**

| Se perguntarem... | Responda em uma frase | Quando volta |
|---|---|---|
| "Por que `/api` no começo?" | "Separa os dados das páginas do site. É costume, e aqui virou regra nossa." | — |
| "Por que a lista fica dentro do *controller*?" | "É provisório. Hoje queremos só ver a rota responder." | Aulas 21 e 24 |
| "E o `POST`?" | "Está na nossa tabela. Primeiro, listar: sem isso, não dá para ver se funcionou." | Aula 21 |
| "Como peço uma máquina só?" | "É um número no caminho. É a próxima aula." | Aula 20 |
| "Por que não usar `[controller]` no endereço?" | "Funciona. Escrito por extenso, dá para ler e achar." | Material Teórico, seção 12 |
| "O nome disso é kanban?" | "É. O quadro com A FAZER, FAZENDO e FEITO." | Todo o projeto |
| "O projeto vale quanto?" | "Os critérios estão na página 2. O valor segue as regras da escola." (PEN-04) | — |

---

## 3. Antes da aula

### Alguns dias antes

- [ ] Fechar a SA3 (Critérios da Aula 18, seções 7 a 9) e decidir:

| O que olhar | O que muda na Aula 19 |
|---|---|
| Semáforo da Aula 18: a frase com mais vermelhos | É a pergunta da abertura. O slide 3 tem as quatro: use **só uma** |
| `Devolutiva_Individual_SA3` | Preencher e levar: é entregue hoje, em mãos |
| BE-SA3-CR02 com "ainda não" | Recuperar **antes** de hoje. Não deu? Essa pessoa é a Pessoa 1 da AT05, com você por perto |
| **Um terço ou mais** com o CR02 aberto | A AT05 começa junta: todos criam o projeto ao mesmo tempo, com você no projetor. Corte a Parte D |
| BE-SA3-CR05 (autonomia), níveis 1 e 2 | Observar nas Aulas 19 a 21 |

- [ ] **Formar as duplas** (seção 1) e escrever a lista.
- [ ] **Contas no GitHub (PEN-10):** quem ainda não tem? Combine antes. Hoje o repositório é privado, e a Pessoa 2 precisa aceitar um convite.

### Um dia antes, num computador do laboratório (PEN-05)

- [ ] **O modelo existe?** Visual Studio, **Criar um projeto**, pesquisar `API Web do ASP.NET Core`. Não apareceu? Plano B, seção 1.
- [ ] **As caixas estão lá?** Na tela "Informações adicionais", ache **"Usar controles"**, **"Habilitar o suporte a OpenAPI"** e **"Configurar para HTTPS"**.
- [ ] **O GitHub abre e aceita o `push`?** Teste com a sua conta. Bloqueado? Plano B, seção 3.
- [ ] Ensaiar com o relógio: criar o projeto (3 min), a classe e o *controller* (8 min), do `git init` ao `push` (5 min).

### Para imprimir

| O que | Quantos | Observação |
|---|---|---|
| Caderno, páginas 1 a 3 | 1 por aluno | A lista, o projeto em uma página e a AT01 |
| Caderno, páginas 4 a 7 | 1 por dupla | AT02 e AT03. Ficam com a dupla até o fim do projeto |
| Caderno, páginas 8 a 10 | 1 por aluno | AT04 |
| Caderno, páginas 11 a 14 | 1 por dupla | AT05 |
| Caderno, página 15 | Algumas | AT06, para quem terminar antes |
| Caderno, página 16 | Algumas | AT07, apoio: no lugar das Partes C e D da AT04 |
| Caderno, página 17 | 1 por aluno | Fechamento: você recolhe |
| `Kit_do_Quadro_AT03.pdf` | 1 por dupla, 2 folhas | A folha dos títulos vira o quadro. A dos cartões é recortada |
| Critérios, seções 3 a 6 | 1, para você | As listas T e G, a rubrica e o registro |
| `Acompanhamento_SA4.pdf` | Folha 1, uma por aluno; folha 2, uma por dupla; folha 3, algumas | Serve até a Aula 34 |

<img src="img/kit_cartoes.png" alt="A folha com os doze cartões do kit da AT03, para recortar" width="400">

- [ ] Preparar para a turma um `.zip` com a pasta `Codigo_Fonte`. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas** estão lá. Entregue o `Apresentacao.pdf` **depois da aula**.

### No dia, antes de os alunos chegarem (10 min)

- [ ] Abrir o Visual Studio no computador do projetor, com a letra do editor grande. Deixar os computadores da turma **desligados ou fechados** até o intervalo.
- [ ] Escrever no quadro **"primeiro o ______, depois o ______"**. A turma completa no fim da E2.
- [ ] Deixar um canto do quadro livre para "___ de ___ duplas". O número da AT01 volta no fim da aula.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial, fazer as AT02 a AT05 e ensaiar | 2 h | 35 min |
| Fechar a SA3: devolutivas e duplas | cerca de 3 min por aluno | o mesmo |
| Conferir o laboratório (modelo, GitHub) | 20 min | 10 min |
| Imprimir e recortar os kits | 20 min | 5 min |
| Depois da aula: o registro e as peças pelo site | cerca de 3 min por dupla | o mesmo |

---

## 4. As ferramentas, passo a passo

Faça estes nove passos uma vez antes da aula. São os das AT04 e AT05.

**1. Escolher o modelo.** **Criar um projeto**, pesquisar `API Web do ASP.NET Core` e escolher o que tem **esse** nome, em C#. O vizinho termina em *(native AOT)*: é outro, e não traz *controllers*.

<img src="../img/vs_criar_modelo.png" alt="A janela Criar um novo projeto, com o modelo API Web do ASP.NET Core escolhido" width="480">

**2. Nome e pasta.** `ApiDoCampeonato`, na pasta `BE\Aula19`, com a caixa **"Colocar a solução e o projeto no mesmo diretório"** marcada, como na Aula 17.

<img src="../img/vs_criar_nome.png" alt="A janela Configurar seu novo projeto, com o nome, o local e a caixa mesmo diretório" width="480">

**3. As três caixas.** É a tela mais importante do dia:

| Caixa | Como deixar | Se esquecer |
|---|---|---|
| Configurar para HTTPS | **Desmarcada** | Aparecem dois endereços. Usar o que começa com `http:` |
| Habilitar o suporte a OpenAPI | **Desmarcada** | O projeto pede um pacote da internet. Sem rede, não compila |
| **Usar controles** | **Marcada** (já vem) | A pasta `Controllers` não aparece. Criar de novo |

<img src="../img/vs_criar_opcoes.png" alt="A janela Informações adicionais, com HTTPS e OpenAPI desmarcados e Usar controles marcado" width="480">

> "Controles" é a tradução do Visual Studio para *controllers*. Avise a turma: é a mesma coisa.

**4. Ligar.** **Ctrl + F5**. Abre a janela preta, e **o navegador não abre**. É assim neste modelo. A porta está na janela:

<img src="../img/janela_do_servidor.png" alt="A janela do servidor, com o endereço http://localhost:5080" width="520">

**5. Ver o exemplo que vem pronto.** No navegador, `localhost:PORTA/weatherforecast`. É a previsão do tempo, com números sorteados:

<img src="../img/nav_previsao.png" alt="O navegador em /weatherforecast, com uma lista de previsões em JSON" width="520">

**6. Limpar e arrumar as pastas.** Feche a janela preta. Apague os **dois** arquivos do exemplo: `WeatherForecast.cs` e `Controllers\WeatherForecastController.cs`. Depois, botão direito **no projeto**, **Adicionar**, **Nova Pasta**: `Modelos`.

<img src="../img/pastas.png" alt="As pastas do projeto da oficina: Controllers, com o EquipamentosController; Modelos, com o Equipamento; Program.cs; e os papéis do projeto" width="480">

> O desenho é da API da **oficina**, a da AT05. A do campeonato é igual, com outros nomes e sem os papéis. Ele está no lugar de uma foto do Gerenciador de Soluções, que não foi capturada nesta versão.

**7. A classe e o *controller*.** Botão direito em `Controllers`, **Adicionar**, **Classe**: `TimesController.cs`. **Não use "Controlador..."**: abre um assistente que não ajuda hoje. O Visual Studio cria a classe **sem** `public`: é preciso escrever.

**8. Testar.** `localhost:PORTA/api/times` e, depois, `/api/times/lider`:

<img src="../img/nav_times.png" alt="O navegador em /api/times, com os quatro times em JSON" width="520">

<img src="img/nav_lider.png" alt="O navegador em /api/times/lider, com o time Laranja, 9 pontos" width="520">

**9. Do projeto ao GitHub.** Na pasta que tem o `.csproj`, nesta ordem:

```text
git init
dotnet new gitignore
git add .
git status
git commit -m "Primeira rota: GET /api/equipamentos"
git remote add origin (o endereço do repositório vazio)
git branch -M main
git push -u origin main
```

**Pare no `git status`.** São dez arquivos, e nenhum em `bin` ou `obj`. Apareceram? O `gitignore` ficou para depois do `add`: Gabarito, seção 5.

---

## 5. Passo a passo da aula

### E1 — O projeto (20 min · slides 1 a 7)

1. **O caminho de hoje (1 min · slides 1 e 2).** Avise: computador, só depois do intervalo. A frase do dia explica por quê.
2. **Uma pergunta que ficou, e a devolutiva (4 min · slide 3).** Diga a **cor** da frase que teve mais vermelhos na Aula 18. Enquanto as duplas conversam, entregue a `Devolutiva_Individual_SA3` a cada pessoa, sem ler em voz alta.
3. **A API da oficina (3 min · slide 4).** "Quem usa a API nunca vê o nosso código. O que essa pessoa precisa saber?" Não responda: volta no slide 11.
4. **Quatro etapas (2 min · slide 5).** Só a primeira importa hoje. "Nada é jogado fora: o projeto que nasce hoje é o que vocês apresentam na Aula 34."
5. **Como vamos saber se está pronto (4 min · slide 6).** São os oito critérios, na página 2 do caderno. Pare em dois: o 5 (outra dupla roda só com o README) e o 8 (a organização conta).
6. **As duplas (3 min · slide 7).** Leia a lista. Dê um minuto para os dois escreverem os nomes na página 2 e combinarem **como avisam** se um faltar.

Sobram 3 minutos para trocar de lugar. Eles sempre são gastos.

### E2 — Cada um por si (20 min · slides 8 a 12)

#### Atividade 1 — Cada um por si (AT01 · 20 min)

| | |
|---|---|
| **O que vai ser ensinado** | Por que o combinado vem antes; entrada, processamento e saída |
| **Ferramenta** | Papel e caneta |
| **O que esperar do aluno** | Três pedidos escritos sozinho; a diferença com o colega, letra por letra |

1. **Sozinho, em silêncio (4 min · slide 9).** "É com `/api` ou sem?" Responda: "do seu jeito". A graça está na diferença.
2. **Comparar (5 min · slide 10)** e **a turma (6 min).** Quantas duplas ficaram iguais nas três? Escreva no canto do quadro: "___ de ___". Peça a três pessoas o endereço das partidas de sábado e anote um embaixo do outro. **Os três podem estar certos.**
3. **O combinado (5 min · slides 11 e 12).** "A tela pede um, a API atende outro. O que volta?" 404. Quem errou? Ninguém. Faltou o combinado. O slide 12 mostra o molde: entra, a API faz, sai. A turma completa a frase do quadro.

### E3 — A tabela de rotas da oficina (40 min · slides 13 a 19)

#### Atividade 2 — A tabela de rotas da oficina (AT02 · 40 min)

| | |
|---|---|
| **O que vai ser ensinado** | Definir entrada, processamento e saída de cada rota (BE-CT06, PC p. 48) |
| **Ferramenta** | Caderno, páginas 4 a 6; a AT06 da Aula 16, para quem fez |
| **O que esperar do aluno** | Seis linhas escritas pela dupla, com o código para quando dá errado |

1. **O supervisor e as regras (5 min · slides 14 e 15).** Alguém lê a fala em voz alta. Leia com a turma as duas linhas prontas da tabela: são o modelo.
2. **Escrever (20 min · slide 16, projetado o tempo todo).** Avise com 10 minutos. Circule:

| Você vê | Pergunte |
|---|---|
| `GET /api/ordens/abertas` | "É uma ou são algumas? E amanhã, as concluídas?" |
| `POST /api/fecharOrdem` | "Que palavra é um verbo? Quem diz a ação?" |
| Concluir só com o status | "Releia o supervisor. O que ele disse sobre concluir?" |
| "Sai: 200" em todas as linhas | "E se a 12 não existir?" |
| O operador manda o número da ordem | "Quem dá o número?" |

3. **Trocar com outra dupla (10 min · slides 17 e 18).** Quem confere **não corrige**: escreve a linha que precisa de atenção. É a revisão do *pull request*, no papel. Termine com a pergunta do slide 18: nenhuma ordem aberta é erro? Mãos levantadas, **antes** de explicar.
4. **A tabela da turma (5 min · slide 19).** **Só projete agora.** Cada dupla corrige a sua com outra cor. Apareceu uma solução boa e diferente? Diga em voz alta: "também funciona. Combinado é combinado".

### E4 — O quadro do projeto (20 min · slides 20 a 26)

#### Atividade 3 — O quadro do projeto (AT03 · 20 min)

| | |
|---|---|
| **O que vai ser ensinado** | Pôr as tarefas em ordem; dizer quando uma tarefa está pronta; assumir a sua |
| **Ferramenta** | `Kit_do_Quadro_AT03`, tesoura |
| **O que esperar do aluno** | Doze cartões em ordem, três "pronto quando" escritos, dois cartões com nome |

<img src="img/kit_titulos.png" alt="A folha dos títulos, que vira o quadro da dupla: a fazer, fazendo e feito" width="300">

1. **O quadro e o "pronto quando" (4 min · slides 21 e 22).** Compare com a lista de missões de um jogo: só uma por vez. "Pronto quando a rota funcionar": dá para conferir só olhando? Não.
2. **Arrumar (9 min · slide 23).** Ouça a pergunta que importa: "**este precisa de outro pronto?**". É um fato para a ficha (BE-CS01).
3. **O calendário (4 min · slide 24).** Só depois que arrumaram. Quem pôs diferente? Por quê?
4. **E se atrasar? (3 min · slide 25).** Cada dupla mostra os cartões que foram para FAZENDO, com nome. "Atrasar acontece. Avisar e replanejar é o que conta."

**Os cartões ficam com a dupla.** Depois do intervalo, viram o arquivo `QUADRO.md`.

**Intervalo (slide 26).** Entregue o `Material_Teorico.pdf` e, a quem precisar, a AT07.

### E5 — A primeira rota do campeonato (45 min · slides 27 a 38)

#### Atividade 4 — A primeira rota do campeonato (AT04 · 45 min)

| | |
|---|---|
| **O que vai ser ensinado** | Criar um projeto com *controllers*; escrever a primeira rota; montar o endereço |
| **Ferramenta** | Visual Studio 2026, navegador, a pasta `AT04_ParaCopiar` |
| **O que esperar do aluno** | O palpite do endereço antes do teste; a rota do líder feita sem ajuda |

**Você faz no projetor, e a turma faz junto.** Pare no fim de cada parte e espere.

| Quando | Parte | O que olhar |
|---|---|---|
| 0 a 10 min | A · slides 28 a 30 | O modelo certo. **As três caixas** (slide 30): espere todos chegarem nessa tela |
| 10 a 16 min | B · slide 31 | A janela preta ligada, a previsão no navegador. Depois, **dois** arquivos apagados |
| 16 a 32 min | C · slides 32 a 35 | `public` nas duas classes. O palpite **antes** de ligar. A lista na tela de todos |
| 32 a 40 min | D · slide 36 | Individual. Quem lidera? |
| 40 a 45 min | Conferência · slides 37 e 38 | Que endereço nasce? Onde nasce um 404? |

- **Parte B é um respiro:** todo mundo vê uma API funcionando antes de escrever uma linha.
- **Na Parte C, pare antes de ligar** e ouça os palpites. "`/api/Listar`" é a melhor resposta errada do dia: o nome do método não entra no endereço.
- **Deu 404?** Faça sempre as mesmas duas perguntas: "a classe é `public`?" e "o `[Route]` está igual ao que você digitou?".
- **Na Parte D, quase todo erro ensina.** `"/lider"`, com barra, muda o endereço para `/lider`. `OrderBy` mostra o Roxo, que tem 1 ponto. Deixe a pessoa ver e corrigir.
- **Quem travou na Parte C** passa para a AT07: o código está quase pronto, e ela só escolhe quatro linhas. A Parte D é feita depois, com você ao lado.
- **Quem terminou** escreve o arquivo `.http` e faz a AT06.

<img src="img/nav_partidas.png" alt="O navegador em /api/partidas, com três partidas em JSON" width="520">

**Aos 40 minutos, alguém ainda sem lista?** Projete o slide 35, resolva junto e siga. Na AT05, a pessoa faz de novo, com a dupla.

### E6 — A API da oficina nasce (65 min · slides 39 a 48)

#### Atividade 5 — A API da oficina nasce (AT05 · 65 min)

| | |
|---|---|
| **O que vai ser ensinado** | Fazer de novo, com menos ajuda; dividir o trabalho; pôr o projeto no GitHub |
| **Ferramenta** | Visual Studio, Terminal, GitHub, a pasta `AT05_ParaCopiar` |
| **O que esperar do aluno** | A lista G1 a G6 conferida: a primeira peça do portfólio |

1. **Combinar (3 min · slide 40).** Quem é a Pessoa 1? Na Aula 20, trocam. **Trio:** a terceira pessoa também clona, e o cartão dela é o `QUADRO.md`.
2. **Parte A (22 min · slides 41 a 43).** **Um computador, os dois juntos.** A classe não vem pronta: eles olham a linha `new Equipamento(1, "PRENSA-02", "Prensa", 2015)` e descobrem os quatro dados. A pasta é `BE`, e não `BE\Aula19`: este projeto vive até a Aula 34.

<img src="img/nav_equipamentos.png" alt="O navegador em /api/equipamentos, com as seis máquinas em JSON" width="520">

3. **Parte B (14 min · slides 44 e 45).** Aqui os dois se separam. A Pessoa 1 vai para o Git; a Pessoa 2 escreve os papéis. **Observe:** os dois estão trabalhando?
4. **Parte C (12 min · slide 46).** A Pessoa 2 clona e liga a API **só com o README**. A Pessoa 1 fica de boca fechada. O que ela teve vontade de dizer é o que falta escrever. É o ensaio do critério 5.
5. **Parte D (6 min · slides 47 e 48).** Os cartões mudam de lugar. O que não ficou pronto ganha dono e data.
6. **Conferência (8 min, e durante a Parte D).** Uns 2 minutos por dupla, com a lista G1 a G6. Peça que **a Pessoa 2 mostre a API** e **a Pessoa 1 explique a tabela**.

| Quando | Se a dupla ainda está... | Faça |
|---|---|---|
| 25 min | sem a lista na tela | Sente com ela. Compare com o projeto do campeonato, linha por linha |
| 40 min | sem o `push` | Guia do Git, seção 28, com a mensagem na mão |
| 50 min | sem o `clone` | Deixe a Parte C para o começo da Aula 20 e escreva o novo plano |

**Mais de seis duplas?** Não dá para conferir todas em 14 minutos. Confira G1 e G3 na sala, e o resto pelo site, depois. Peça o convite ao repositório.

> **O repositório é privado.** Só a dupla e quem ela convida enxergam. Não peça que mudem para público.

### E7 — Fechamento (15 min · slides 49 a 53)

1. **O combinado (2 min · slide 49).** Aponte o número da AT01 no canto do quadro. "E agora? Quantas duplas têm o mesmo endereço?" Todas. O que mudou: o combinado, antes do código.
2. **Organizar o próprio trabalho (3 min · slide 50).** "Vou estudar" não é plano. Um cartão, uma ação, um lugar.
3. **A próxima aula (3 min · slide 51).** As ordens de serviço entram. **A Pessoa 2 digita.** Por isso, o `git pull` precisa estar feito nos dois.
4. **Antes de sair (7 min · slides 52 e 53).** Fechamento individual, 5 minutos. Servidores desligados. Conta do GitHub fechada no computador da escola (Guia do Git, seção 27). As folhas da AT02 e os cartões **vão com a dupla**.

---

## 6. Registro depois da aula

- **As peças G1 a G6:** passe para o registro (Critérios, seção 6) e para o `Acompanhamento_SA4`, folha 2. Confira pelo site o que não deu tempo.
- **Autogestão (BE-SA4-CR08):** escreva dois ou três fatos na folha 1, só de quem você viu de perto. **Sem nível hoje.**
- **Novos planos:** copie para a folha 3. São a primeira pergunta da Aula 20.
- **SA3 ainda aberta:** marque a data com cada pessoa.
- **Fechamento:** conte os vermelhos por frase e quantos acertaram os tornos. A Aula 20 começa por aí.
- **Quem faltou:** a dupla mostra o projeto no começo da Aula 20. A pessoa clona e faz a AT04 com a AT07 ao lado.
- **Tempos reais:** anote quanto duraram a AT02, a Parte A da AT04 e o `push` da AT05. São os que mais podem variar.

---

## 7. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O modelo **API Web do ASP.NET Core** não aparece | Filtros ligados, ou falta a parte de web | "Limpar tudo" nos filtros. Se não resolver: plano B, seção 1 |
| Não há pasta `Controllers` | "Usar controles" ficou desmarcada | Criar de novo: 2 minutos |
| O projeto novo não compila, e fala em `OpenApi` | A caixa ficou marcada, e a rede bloqueia o NuGet | Criar de novo, desmarcada |
| O navegador não abre sozinho | É assim neste modelo | Escrever o endereço, com a porta da janela preta |
| Erro 404 em `localhost:PORTA`, sem mais nada | Não há rota para `/` | Escrever `/api/times` |
| `address already in use` | Outra janela preta do mesmo projeto | Fechar a outra |
| "O arquivo é bloqueado por" | Compilou com o servidor ligado | Fechar a janela preta |
| O convite não chegou | O nome de usuário saiu errado, ou o e-mail foi para o lixo eletrônico | Abrir `github.com/notifications` com a conta da Pessoa 2 |
| O `push` vai para a conta de outro aluno | Ficou guardada a conta de quem usou antes | Guia do Git, seção 27 |
| O `git pull` abre um editor com uma mensagem | Os dois enviaram, e o Git vai juntar | Salvar e fechar. Ou `git pull --no-edit` |
| Uma rota sem HTTPS preocupa a TI | A API só atende o próprio computador | Mostrar `localhost` na janela preta: nada vai para a rede |

**Sem internet:** as AT01 a AT04 funcionam inteiras. Na AT05, só o GitHub depende dela: use a pasta no lugar da nuvem (plano B, seção 3).

**Sem computadores:** as etapas E1 a E4 são em papel, e ocupam 100 minutos. A AT04 pode ser feita no projetor, com uma pessoa por vez no teclado e a turma ditando. **A AT05 passa para a próxima aula com computador:** o projeto precisa nascer de verdade.

**Ainda não testado:** o tempo com uma turma real; o Visual Studio Community (as telas são da edição instalada na preparação); a rede da escola; o botão "Enviar solicitação" do arquivo `.http`.
