# Guia do docente — tutorial para aplicar a Aula 17 (BE-A017) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_017.md`;
> - critérios, lista de verificação e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_017.md`;
> - plano B: `Plano_B/LEIA-ME.md`;
> - guia do Visual Studio, o mesmo de Lógica: seções 2 a 7, 9, 11 e 19;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (53 slides).
>
> **Sobre as telas.** São capturas reais, feitas em 27/12/2026 com o Visual Studio 2026, o Terminal do Windows, o Microsoft Edge e o Insomnia **sem conta**. Nelas a porta é **5080**. Na sala, cada projeto recebe a sua.

---

## 1. A sequência didática da aula

**Duas frases para repetir o dia todo:**

- antes do intervalo: "**o framework cuida do pedido; você cuida da resposta**";
- depois do intervalo: "**cria, roda, instala**".

**É a primeira vez que a turma escreve um servidor.** Nas Aulas 13 a 16, ele veio pronto. Por isso o ritmo é: você faz, para, e só depois a turma faz. No fim, cada pessoa faz tudo de novo **sozinha**, e isso é avaliado.

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 35 | 1-7 | Dúvida da Aula 16; **Atividade 1** — As três fichas na mesa | Conferir uma fonte e comparar | Fichas da BE-NP2a, navegador | O "lado a lado" e um voto provisório |
| E2 | 20 | 8-11 | **Atividade 2** — Quem cuida disso? | O que o *framework* já faz | Kit de cartões | O porquê de cada cartão |
| E3 | 45 | 12-23 | **Atividade 3** — O primeiro servidor | Criar, ligar, ler quatro linhas | **Visual Studio**, Terminal | O navegador mostra a frase da pessoa |
| — | 15 | 24 | Intervalo | — | — | — |
| E4 | 35 | 25-30 | **Atividade 4** — Os endereços do time | Devolver uma lista em JSON | Visual Studio, Insomnia | A previsão escrita **antes** do teste |
| E5 | 30 | 31-40 | **Atividade 5** — A peça de fora | Instalar e usar um pacote | **Terminal**, NuGet | A linha nova no `.csproj` |
| E6 | 45 | 41-47 | **Atividade 6** — Do zero, sem ajuda | Fazer os três sozinho | Tudo o que foi usado | Um projeto novo, da pessoa |
| E7 | 15 | 48-53 | O palpite, a preparação, a Aula 18, fechamento | Conferir antes de começar | Papel | Semáforo e folha da AT06 |

Soma: 35 + 20 + 45 + 35 + 30 + 45 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

---

## 2. O assunto em uma página, para entrar em aula com segurança

**O que é o ASP.NET Core?** É o *framework* do .NET para fazer sites e APIs. Ele já vem com o .NET SDK: não há nada a mais para baixar. Dentro dele vem também o servidor, chamado **Kestrel**. É ele que "ouve" a porta. A turma não precisa do nome.

<img src="../img/do_pedido_a_resposta.png" alt="O cliente manda GET /placar. O framework recebe, acha a linha, chama o código da pessoa e embala a resposta" width="520">

| A dúvida | Em uma frase |
|---|---|
| *Framework* ou biblioteca? | A biblioteca, você chama. O *framework* chama você |
| Por que `var` nas duas primeiras linhas? | O tipo tem nome comprido, e o lado direito já diz qual é (Aula 10) |
| O que é `args`? | Textos que alguém pode passar ao ligar o programa. Aqui fica como está |
| De onde vem a porta? | Foi sorteada na criação. Está em `Properties\launchSettings.json` |
| O que é `Sdk="Microsoft.NET.Sdk.Web"`? | A linha do `.csproj` que diz "este projeto é web" |

**Por que este jeito de escrever?** Um `MapGet` por endereço é a forma mais curta. A Microsoft a chama de *Minimal APIs*. Cabe numa tela, e dá para entender todas as linhas no primeiro dia. Quando o projeto da oficina crescer, na SA4, o código é separado em partes (Aula 23).

**Por que o pacote Humanizer?** É pequeno, gratuito, em português, e o resultado se **vê**: `3 dias atrás`. E ele traz uma dependência, que é o assunto do Plano de Curso (1.4.3, p. 48).

**As perguntas que costumam aparecer, e até onde ir hoje:**

| Se perguntarem... | Responda em uma frase | Quando volta |
|---|---|---|
| "Meu colega consegue abrir o meu site?" | "Não. `localhost` é sempre o próprio computador." | Aula 50 |
| "Posso pôr na internet?" | "Hoje, não. Publicar pede preparo e segurança." | Aula 50 |
| "Fechei e os dados voltaram. Onde eles ficam?" | "Na memória. Para guardar, precisa de um banco." | Aulas 24 e 30 |
| "Como recebo dados no `POST`?" | "Com `MapPost`. É a parte da próxima situação." | Aula 21 |
| "Para que serve o `appsettings.json`?" | "Guarda configurações. Hoje não mexemos." | SA4 |
| "Qual é o melhor *framework*?" | "Que linha do seu quadro responde isso?" | Aula 18 |

---

## 3. Antes da aula

### Alguns dias antes

- [ ] Olhar o registro da Aula 16 (Critérios da Aula 16, seções 5 e 6) e decidir:

| O que olhar | O que muda na E1 |
|---|---|
| Semáforo: a frase com mais vermelhos | É a pergunta da abertura. O slide 3 tem as quatro: use **só uma** |
| AT06 da Aula 16, item R1 | Um terço ou mais errou? Troque o slide 3 pelos três endereços ruins (Critérios da Aula 16, seção 5) |
| Ficha da autonomia: quem não tem nenhum fato anotado | É a primeira pessoa que você observa hoje |
| BE-NP2a: quem marcou "falta mais de uma" | Conversa em particular **antes** da aula |

- [ ] Abrir de novo as páginas dos cinco *frameworks* (`../../Aula_014/Atividades/Roteiro_BE-NP2a.md`). O Django e o Rails lançam versões ao longo do ano. Os dados de 27/12/2026 estão no Gabarito, seção 1.

### Um dia antes, num computador do laboratório (PEN-05)

- [ ] **O modelo web existe?** Visual Studio, **Criar um projeto**, pesquisar `ASP.NET Core Vazio`. Não apareceu? Falta a carga de trabalho de web. Peça à TI, ou use o plano B, seção 1.
- [ ] **O NuGet responde?** Num projeto de teste, o comando da AT05. Deu `NU1301`? A rede bloqueia: prepare a pasta `Pacotes` (plano B, seção 2).
- [ ] **O Humanizer fala português?** Apareceu `3 days ago`? O Windows está em inglês: plano B, seção 3.
- [ ] Ensaiar com o relógio: criar o projeto (3 min), instalar o pacote (3 min), a demonstração (2 min).

### Para imprimir

| O que | Quantos | Observação |
|---|---|---|
| Caderno, páginas 1 a 3 | 1 por dupla | A lista das atividades e a AT01 |
| Caderno, página 4 | 1 por grupo | AT02 |
| Caderno, páginas 5 a 11 | 1 por aluno | AT03, AT04 e AT05 |
| Caderno, páginas 12 e 13 | 1 por aluno, **frente e verso** | AT06: você recolhe |
| Caderno, página 14 | Algumas | AT07, para quem terminar antes |
| Caderno, página 15 | Algumas | AT08, apoio: no lugar da AT04 |
| Caderno, página 16 | 1 por aluno | Fechamento: você recolhe |
| `Kit_Quem_Cuida_Disso_AT02.pdf` | 1 por grupo, 2 folhas | O tabuleiro fica inteiro. Os doze cartões são recortados e podem ser reaproveitados |
| Critérios, seções 3 a 7 | 1, para você | Lista, casos de dúvida e registro |

- [ ] Preparar para a turma um `.zip` com a pasta `Codigo_Fonte`. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas** estão lá. Entregue o `Apresentacao.pdf` **depois da aula**.

### No dia, antes de os alunos chegarem (10 min)

- [ ] Abrir o Visual Studio no computador do projetor, com a letra do editor grande. Deixar a `Demonstracao_QuemChama` numa segunda janela, **desligada**.
- [ ] Escrever no quadro **"o framework cuida do ______; você cuida da ______"**. A turma completa no fim da E2.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial, fazer as AT03 a AT06 e ensaiar | 1 h 45 | 30 min |
| Conferir o laboratório (modelo web, NuGet, idioma) | 20 min | 10 min |
| Imprimir e recortar os kits | 20 min | 5 min |
| Depois da aula: o registro e quem faltou conferir | cerca de 2 min por aluno | o mesmo |

---

## 4. As ferramentas, passo a passo

Faça estes nove passos uma vez antes da aula. São os das AT03, AT04 e AT05.

**1. Conferir o ambiente.** No Terminal, `dotnet --version`. O número começa com 10.

<img src="../img/terminal_ambiente.png" alt="O Terminal com dotnet --version e a resposta 10.0.100" width="520">

**2. Escolher o modelo.** **Criar um projeto**, pesquisar (1), escolher **ASP.NET Core Vazio** (2), **Próximo** (3). Há nomes parecidos: *Aplicativo Aspire Vazio* é outro.

<img src="../img/vs_criar_modelo.png" alt="A janela Criar um novo projeto, com três marcas: a pesquisa, o modelo ASP.NET Core Vazio e o botão Próximo" width="480">

**3. Nome e pasta.** O nome (1), a pasta `BE\Aula17` (2) e a caixa **"Colocar a solução e o projeto no mesmo diretório"** (3), marcada.

<img src="../img/vs_criar_nome.png" alt="A janela Configurar seu novo projeto, com três marcas: nome, local e a caixa mesmo diretório" width="480">

> **Por que marcar a caixa?** Sem ela, nascem duas pastas com o mesmo nome, uma dentro da outra. Na AT05, metade da turma abriria o Terminal na errada.

**4. Informações adicionais.** .NET 10.0 (1). **Desmarque** "Configurar para HTTPS" (2). **Criar**.

<img src="../img/vs_criar_sem_https.png" alt="A janela Informações adicionais, com duas marcas: a versão .NET 10.0 e a caixa Configurar para HTTPS, desmarcada" width="480">

**5. Ligar.** **Ctrl + F5**, ou o botão *Iniciar Sem Depurar*, o triângulo vazado:

<img src="../img/vs_botao_executar.png" alt="A barra do Visual Studio, com uma marca no botão Iniciar Sem Depurar" width="420">

Abrem a janela preta e o navegador. Na janela, ache a porta (1):

<img src="../img/janela_do_servidor.png" alt="A janela do servidor, com uma marca em Now listening on: http://localhost:5080" width="520">

**6. Mudar e ligar de novo.** Feche a janela preta, mude, salve, **Ctrl + F5**.

> **O que o teste mostrou:** pelo botão do Visual Studio, o segundo clique com a janela aberta **trocou** o servidor antigo pelo novo, sozinho. Pelo Terminal, não: aparece "O arquivo é bloqueado por". **Ensine a fechar sempre.** Serve para os dois.

**7. Copiar a classe.** Botão direito no nome do projeto, **Abrir Pasta no Explorador de Arquivos**. Copie `Jogador.cs` para lá. Ele aparece sozinho no Gerenciador de Soluções. O conteúdo de `Elenco.txt` vai para o `Program.cs`, embaixo da linha do `Build`.

**8. Instalar o pacote.** Na mesma pasta, botão direito num espaço vazio, **Abrir no Terminal**:

<img src="../img/terminal_instalar.png" alt="O Terminal com dotnet add package Humanizer.Core.pt-BR, até a linha que termina em restaurado" width="520">

Dois cliques no nome do projeto mostram a linha nova:

<img src="../img/vs_pacote_no_csproj.png" alt="O arquivo .csproj com a linha PackageReference, Humanizer.Core.pt-BR, versão 3.0.10" width="460">

**9. Ver a dependência.** `dotnet list package --include-transitive`. *Transitivo* quer dizer "veio por causa de outro".

<img src="../img/terminal_lista.png" alt="O Terminal com a lista de pacotes: Humanizer.Core.pt-BR, pedido, e Humanizer.Core, transitivo" width="520">

**Pela janela do Visual Studio** também dá para instalar (Guia do Visual Studio, seção 19). Esse caminho **não** foi testado com este pacote.

---

## 5. Passo a passo da aula

### E1 — As três fichas na mesa (35 min · slides 1 a 7)

1. **O caminho de hoje (1 min · slides 1 e 2).** Avise já: a última atividade é individual e avaliada.
2. **Uma pergunta que ficou (4 min · slide 3).** Diga a **cor** da frase que teve mais vermelhos na Aula 16.

#### Atividade 1 — As três fichas na mesa (AT01 · 30 min · slides 4 a 7)

| | |
|---|---|
| **O que vai ser ensinado** | Conferir uma fonte; comparar com os mesmos critérios; separar fato de opinião |
| **Ferramenta** | As fichas da BE-NP2a, navegador, caderno |
| **O que esperar do aluno** | A ficha do colega conferida; o "lado a lado"; um voto com motivo |

1. **Conferir (12 min · slide 5).** Cada um confere a ficha do **outro** e abre um endereço de cada. Passe em todas as mesas com a lista N1 a N6 (Critérios, seção 4).
2. **Lado a lado (12 min · slide 6).** Poucas palavras. "Não informado" vale. Os 4 minutos finais são do voto.
3. **Conferência (6 min · slide 7).** Fato ou opinião? Depois, ouça três votos: "que linha do quadro diz isso?".

**Alguém não trouxe nada?** Trabalha com a ficha do colega e preenche o "lado a lado" junto. Combine o que falta em particular, no intervalo. **Não diga qual é o melhor *framework*.** O voto é provisório.

### E2 — Quem cuida disso? (20 min · slides 8 a 11)

#### O docente explica — O ginásio (4 min · slide 8)

"Para jogar um campeonato, o que o time precisa construir?" Nada. A quadra, o juiz e a tabela já existem. *Framework* é uma base pronta para construir programas.

#### Atividade 2 — Quem cuida disso? (AT02 · 16 min · slides 9 a 11)

| | |
|---|---|
| **O que vai ser ensinado** | O que todo servidor precisa fazer; o que já vem pronto; o que é de quem programa |
| **Ferramenta** | `Kit_Quem_Cuida_Disso_AT02`, tesoura |
| **O que esperar do aluno** | Doze cartões separados, com um porquê para cada um |

<img src="img/kit_tabuleiro.png" alt="O tabuleiro do kit, com os lados Já vem pronto e É com você" width="420">

1. **Montar (11 min · slide 10).** **Não diga quantos vão de cada lado.** Circule e pergunte:

| Você vê | Pergunte |
|---|---|
| O cartão do 404 em "É com você" | "O 404 da loja de jogos é diferente do nosso?" |
| "Transformar uma lista em JSON" parado no meio | "Deixe onde o grupo achar melhor. Daqui a pouco, o computador responde" |
| "O placar: 3 a 1" em "Já vem pronto" | "Como o *framework* saberia o placar?" |
| Uma pessoa decide sozinha | "Quem lê o próximo? E quem dá o porquê?" |

2. **Conferir (5 min · slide 11).** São sete e cinco. Qual deu mais discussão? A turma completa a frase do quadro.

### E3 — O primeiro servidor (45 min · slides 12 a 23)

#### Atividade 3 — O primeiro servidor (AT03 · 45 min)

| | |
|---|---|
| **O que vai ser ensinado** | Conferir o ambiente; criar e ligar um projeto web; ler as quatro linhas; criar um endereço |
| **Ferramenta** | Visual Studio 2026, Terminal, navegador |
| **O que esperar do aluno** | A janela preta ligada; o palpite antes da explicação; um endereço só da pessoa |

**O docente mostra (5 min · slides 12 a 16).** Crie um projeto no projetor, do começo ao Hello World. A turma só olha, de mãos fora do teclado. Diga três vezes: "mesmo diretório, marcada; HTTPS, desmarcada".

| Quando | Parte | O que olhar |
|---|---|---|
| 5 a 8 min | A · slide 13 | O número começa com 10? Quem tem outro forma dupla |
| 8 a 15 min | B · slides 14 a 16 | As duas caixas certas. A pasta é a `BE\Aula17`? |
| 15 a 20 min | C · slide 17 | Todos com a janela preta e o Hello World. Comemore. Cada um anota a **sua** porta |
| 20 a 30 min | D · slides 18 a 20 | 3 min de palpite em silêncio. Só depois o slide 19 |
| 30 a 40 min | E · slide 21 | A frase, o `/placar`, um endereço da pessoa |
| 40 a 45 min | Conferência · slides 22 e 23 | Feche a janela preta: cadê o servidor? |

- **O slide 20** lê a linha do `MapGet` como uma frase. A seta é a da Aula 10: lá ela recebia um jogador; aqui, os parênteses vão vazios.
- **Os cinco erros de sempre:** esqueceu o `;`; escreveu depois do `app.Run()`; esqueceu o `() =>`; não salvou; não ligou de novo. As mensagens estão no Gabarito, seção 3.
- **Alguém está sem projeto quando faltam 15 minutos para o intervalo?** Entregue a pasta pronta do plano B. Ninguém perde a AT04. A pessoa cria o dela na AT06, com você por perto.

**Conferência (5 min).** "Quem espera os pedidos quando o programa fecha?" Ninguém. No slide 23, conte os passos com o dedo: "em qual nasceria um 404?" No 2.

**Intervalo (slide 24).** Entregue o `Material_Teorico.pdf` e, a quem precisar, a AT08.

### E4 — Os endereços do time (35 min · slides 25 a 30)

#### Atividade 4 — Os endereços do time (AT04 · 35 min)

| | |
|---|---|
| **O que vai ser ensinado** | Devolver uma lista do C\#; o que o *framework* faz sem ninguém pedir |
| **Ferramenta** | O projeto da AT03, a pasta `AT04_ParaCopiar`, navegador e Insomnia |
| **O que esperar do aluno** | A previsão antes do teste; a lista em JSON; seis testes conferidos |

1. **Abertura (5 min · slides 25 e 26).** Mostre onde fica a pasta do projeto. "Já viram uma classe assim?" Sim: é a mesma de sempre.
2. **Parte A (10 min · slide 26).** Copiar a classe e colar a lista. `CS0246` no `Jogador`? O arquivo foi para outra pasta.
3. **Parte B (8 min · slides 27 e 28).** **Peça a previsão antes de ligar.** Ouça duas. O susto do JSON é o melhor momento da aula: "na Aula 11, você chamou o conversor. Hoje, quem chamou?".
4. **Parte C (9 min · slide 29).** No Insomnia, os seis testes. O `Content-Type` está na aba **Headers** da **resposta**, à direita.

<img src="img/tela_03_metodo_errado.png" alt="O Insomnia com POST em /placar e a resposta 405 Method Not Allowed" width="520">

5. **Conferência (3 min · slide 30).** "Quantas linhas suas para o 405 existir?" Nenhuma. Volte aos cartões da AT02: era este o lado "já vem pronto".

**Quem terminou antes** faz a AT07: uma linha, e o servidor entrega a página do time.

<img src="img/nav_time_html.png" alt="O navegador em /time.html, com o escudo, o placar e a tabela de jogadores" width="340">

### E5 — A peça de fora (30 min · slides 31 a 40)

#### Atividade 5 — A peça de fora (AT05 · 29 min, depois de 1 min no slide 31)

| | |
|---|---|
| **O que vai ser ensinado** | Escolher, instalar e usar um pacote; onde o projeto anota; o que é uma dependência |
| **Ferramenta** | Página do NuGet, Terminal, Visual Studio |
| **O que esperar do aluno** | Quatro perguntas respondidas **antes** de instalar; a linha nova no `.csproj` |

1. **"Você conta assim para um amigo?" (1 min · slide 31).** `24/12/2026 00:00:00`. Ninguém fala assim.
2. **Quatro perguntas (5 min · slides 32 e 33).** São as da Aula 13 de Lógica. **Ninguém instala antes de responder.**
3. **Parte B (3 min).** A data e o endereço `/ultimo-jogo`, ainda sem o pacote. É o "antes".
4. **Parte C (8 min · slides 34 a 36).** Faça o comando uma vez no projetor. Depois a turma. Quase todo erro é a **pasta**: "o que o Terminal mostra antes do sinal `>`?".
5. **Parte D (7 min · slide 37).** `using Humanizer;` na primeira linha e `.Humanize()` dentro das chaves. Teste com `-1` e `-400`.
6. **Conferência (6 min · slides 38 a 40).** Dois minutos para cada slide.

#### Demonstração — Quem chama quem? (2 min · slide 40)

O projeto é o `Demonstracao_QuemChama`, na porta 5080. **Feche antes a janela preta do seu projeto**, se ele usa a mesma porta.

| Você faz | A turma vê | Pergunte |
|---|---|---|
| Liga com Ctrl + F5 | "Vou ligar. Daqui em diante, quem manda é o framework." E nenhuma linha `>>>` | "O código do `/placar` já rodou?" Não |
| Abre `/placar` | Uma linha `>>>` | "Quem chamou: eu ou ele?" |
| Atualiza três vezes | Mais três linhas | "E se ninguém abrir?" Nunca roda |
| Aperta Ctrl + C na janela | "Esta linha só aparece quando o servidor desliga." | "Por que o que está depois do `Run` não funciona?" |

<img src="img/quem_chama.png" alt="A janela do servidor: a cada pedido, a linha O framework chamou o meu código" width="520">

**Está atrasado?** Mostre só o slide 40. A demonstração pode ser lida nele.

### E6 — Do zero, sem ajuda (45 min · slides 41 a 47)

#### Atividade 6 — Do zero, sem ajuda (AT06 · 45 min)

| | |
|---|---|
| **O que é avaliado** | BE-SA3-CR02: criar, rodar e instalar um pacote, sem ajuda |
| **Ferramenta** | Visual Studio, Terminal, navegador; pode consultar o caderno, o material e o próprio projeto |
| **O que esperar do aluno** | Um projeto **novo**, de um jogo ou esporte de que a pessoa gosta |

1. **Enunciado (3 min · slides 41 a 43).** Leia junto. Diga o porquê de não valer colega nem assistente de IA: "quero saber o que **você** já faz".
2. **Sozinho (32 min · slide 44, projetado o tempo todo).**

| Quando | O que fazer |
|---|---|
| 0 a 10 min | Não ajude em nada, só observe. Comece por quem não tem nenhum fato anotado (BE-CS04) |
| 10 min | Todos já criaram? Quem ainda está escolhendo o tema recebe uma sugestão sua: vôlei, skate, corrida, construção |
| 10 a 32 min | Confira quem chama: 90 segundos por pessoa (Critérios, seção 3) |
| 20 min | Projete o slide 45 por um minuto, se muita gente travou |

3. **Git (5 min · slide 46).** Só para quem já foi conferido. Não entra no critério.
4. **Conferência (5 min · slide 47).** Cada um mostra o projeto para a pessoa do lado. Você confere quem falta.

**Como responder a quem trava, sem dar o comando:**

| A pessoa diz | Você pergunta |
|---|---|
| "Não funciona" | "O que aparece? Leia a última linha para mim" |
| "Deu 404" | "O endereço está igual? A linha está antes do `Run`?" |
| "Não acha o projeto" | "Em que pasta o Terminal está?" |
| "Humanizer está vermelho" | "Você instalou **neste** projeto?" |

Precisou dizer o comando? Diga, e anote no V6. **Ninguém fica 20 minutos parado.** Quem ficar com "ainda não" refaz só o que faltou (Critérios, seção 5).

**Menos computadores do que pessoas?** Duas rodadas de 18 minutos, usando também o tempo do Git: enquanto metade programa, a outra planeja os endereços e o código no papel. Ou use a AT06 em duas metades: criar e rodar hoje, instalar no começo da Aula 18. Anote o que foi feito.

### E7 — Fechamento (15 min · slides 48 a 53)

1. **O palpite (2 min · slide 48).** Quatro linhas. "Por que cabe em tão pouco?" Porque o *framework* faz o resto: são os sete cartões da AT02.
2. **Preparar antes (3 min · slide 49).** No jogo, na oficina, no código. "O que você vai conferir antes de começar um projeto?"
3. **Onde estamos (2 min · slide 50).** O que viram hoje muda o voto? Lembre: ninguém testou os outros dois *frameworks* no computador.
4. **A próxima aula (3 min · slide 51).** Parecer e prova prática. Diga o que trazer e o que reler. **Não prometa nota nem peso** (PEN-04).
5. **Antes de sair (5 min · slides 52 e 53).** Semáforo, folha da AT06, servidores desligados. As folhas da AT01 **voltam com a dupla**.

---

## 6. Registro depois da aula

- **BE-SA3-CR02:** passe V1 a V6 para o registro (Critérios, seção 7). Quem ficou sem conferir: V2, V4 e V5 pelos arquivos; V3 no começo da Aula 18.
- **Recuperação:** combine com cada "ainda não" um horário **antes da Aula 19**, quando o projeto da oficina começa.
- **Ficha da autonomia:** é a hora de juntar os fatos das Aulas 13 a 17. O nível é dado na Aula 18.
- **BE-NP2a:** quem ainda deve fichas precisa delas na Aula 18. Sem elas, não há parecer.
- **Fechamento:** conte os vermelhos por frase. A Aula 18 começa pela que mais teve.
- **Tempos reais:** anote quanto durou criar o projeto (AT03), instalar o pacote (AT05) e quantas pessoas você conferiu na AT06. São os que mais podem variar.

---

## 7. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O modelo **ASP.NET Core Vazio** não aparece | Filtros ligados, ou falta a parte de web | "Limpar tudo" nos filtros. Se não resolver: plano B, seção 1 |
| `dotnet` não é reconhecido no Terminal | O .NET SDK não está instalado naquela máquina | Trocar de computador; avisar a TI |
| Apareceram dois endereços, um com `https` | O HTTPS ficou marcado | Usar o que começa com `http:`. Ou criar de novo |
| `address already in use` | Outra janela preta usa a porta | Fechar a outra |
| "O arquivo é bloqueado por" | Compilou com o servidor ligado | Fechar a janela preta |
| O navegador mostra a frase antiga | Não salvou, ou o servidor é o antigo | Ctrl + S, fechar, Ctrl + F5 |
| "Não foi possível localizar um projeto" | O Terminal está em outra pasta | Abrir na pasta que tem o `.csproj` |
| `NU1301` | Sem internet, ou o NuGet está bloqueado | Plano B, seção 2 |
| `3 days ago` | O Windows está em inglês | Plano B, seção 3 |
| Um projeto sem HTTPS preocupa a TI | Ele só atende o próprio computador | Mostrar `localhost` na janela preta: nada vai para a rede |

**Sem internet:** criar, ligar e testar funciona. Só a AT05 e o item V5 dependem dela, ou da pasta `Pacotes`. Na AT01, a dupla confere as fichas sem abrir as fontes, e você confere as fontes depois.

**Sem computadores:** a AT01 e a AT02 são em papel. As AT03 a AT05 podem ser feitas no projetor, com uma pessoa por vez no teclado e a turma ditando. **A AT06 não dá para trocar por papel:** o critério pede o projeto funcionando. Ela passa para a próxima aula com computador.
