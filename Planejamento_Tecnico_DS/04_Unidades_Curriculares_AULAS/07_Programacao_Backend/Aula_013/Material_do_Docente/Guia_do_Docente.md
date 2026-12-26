# Guia do docente — tutorial para aplicar a Aula 13 (BE-A013) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_013.md`;
> - critérios, fichas e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_013.md`;
> - guia da ferramenta, o mesmo de Lógica: Visual Studio, seções 9 e 10;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (53 slides).
>
> **Sobre as telas.** As imagens do navegador são capturas reais, feitas em 26/12/2026 com o Microsoft Edge em português. No Google Chrome, as abas têm nomes parecidos e a ordem pode mudar. As saídas da janela do servidor aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

**Duas perguntas para repetir o dia todo:** "quem pediu?" e "quem respondeu?".

**Hoje ninguém digita C\#.** Os dois servidores vêm prontos. O primeiro que a turma cria é o da Aula 17.

**A mesma história aparece quatro vezes, cada vez mais perto da profissão:**

| O que acontece | Na lanchonete (AT03) | No campeonato (AT04) | Na oficina (AT05) |
|---|---|---|---|
| Um pedido, uma resposta | Rodada 1 | `GET /api/jogos` | O clique na ordem 108 |
| Uma visita, vários pedidos | Rodada 2, o combo | Seis linhas na janela preta | Três linhas |
| "Não temos" | Rodada 3, a pizza | `/ranking`, código 404 | `/ordens/999`, código 404 |
| Ninguém responde | Rodada 4 | Janela preta fechada | — |
| Quem decide é o servidor | Rodada 5, o preço riscado | O 9 a 1 que volta | A ordem 111 concluída |

A quarta vez é o mapa da AT01, no fim: a pessoa junta tudo sozinha.

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 30 | 1-10 | Devolutiva da SA2; **Atividade 1**, Parte A — O meu palpite; **Atividade 2** — O que ficou do primeiro semestre | Nada novo: a turma mostra o que já sabe | Papel | Um desenho com setas; seis respostas sem medo de "não lembro" |
| E2 | 30 | 11-17 | **Atividade 3** — Na lanchonete | Quem pede, quem leva e quem responde | Kit de papel | Dizer a diferença entre "não temos" e "ninguém respondeu" |
| E3 | 55 | 18-29 | Demonstração; **Atividade 4** — O site do campeonato por dentro | Os pedidos de verdade; o que é cópia e o que vale | **Visual Studio**; **navegador, F12** | Prever antes de testar; responder com o que está na tela |
| — | 15 | 30 | Intervalo | — | — | — |
| E4 | 20 | 31-36 | A turma vira linha do tempo | De onde isso veio; o que é um ambiente de desenvolvimento web | Cartões | Explicar por que um cartão vem depois do outro |
| E5 | 30 | 37-41 | **Atividade 5** — A oficina no navegador | O trabalho do navegador e o do servidor | **Visual Studio**; **navegador, F12** | As ordens da dupla num site; três porquês escritos |
| E6 | 15 | 42-43 | **Atividade 1**, Parte B — O que eu sei agora | Juntar tudo num mapa | Papel | Os seis passos em ordem, com os nomes certos |
| E7 | 35 | 44-50 | **Atividade 6** — A pergunta da pesquisa | Fazer uma pergunta que dá para pesquisar | Papel | Quatro critérios, cada um com o seu fato |
| E8 | 10 | 51-53 | Fechamento | — | Papel | Semáforo e "como eu resolvi quando travei" |

Soma: 30 + 30 + 55 + 20 + 30 + 15 + 35 + 10 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

---

## 2. O assunto em uma página, para entrar em aula com segurança

**O que é cada coisa.**

- **Cliente** é quem pede. Costuma ser o navegador, mas um aplicativo ou um jogo também pedem.
- **Servidor** é o **programa** que responde. A palavra também é usada para o computador onde ele roda. Hoje, os dois lados estão no mesmo computador, em `localhost`.
- **HTTP** é o conjunto de regras do pedido e da resposta. Não é um programa nem um cabo.
- **Back-end** é o que roda do lado do servidor.

**As perguntas que costumam aparecer, e até onde ir hoje:**

| Se perguntarem... | Responda em uma frase | Quando volta |
|---|---|---|
| "O que é aquele código no `Program.cs`?" | "É o C# de sempre, com um pacote que atende pedidos. Cada `MapGet` é um endereço que ele conhece." | Aula 17 |
| "Dá para mandar dados, e não só pedir?" | "Dá. Hoje usamos só o GET." | Aula 14 |
| "Quais são os outros códigos?" | "Existem famílias: 2 deu certo, 4 o pedido tem problema, 5 o servidor tem problema." | Aula 15 |
| "Dá para o servidor avisar todo mundo sozinho?" | "Dá, com outra técnica. Hoje, a página só muda quando alguém pede." | Aula 43 |
| "Como ele sabe se a pessoa pode mudar?" | "Ele pergunta quem é. Ainda não fizemos isso." | Aulas 48 e 49 |
| "Meu celular abre esse site?" | "Não. Estes dois só atendem o próprio computador." | Aula 50 |
| "E o banco de dados?" | "No lugar do arquivo. O caminho do pedido é o mesmo." | SA4 |
| "É a mesma coisa que hackear, mudar no F12?" | "Não. Você mudou a **sua cópia** da página, no seu computador. O F5 mostra que nada mudou no servidor." | — |

**Dois cuidados com as palavras:**

- Diga "**o servidor respondeu que não tem**", e não "o servidor deu erro", no 404. Quem errou o endereço foi quem pediu.
- O F12 do Edge em português escreve **"solicitação"**. É a mesma coisa que requisição e que pedido. Diga isso uma vez, na demonstração.

**Um combinado sobre o F12.** Ele é uma ferramenta de estudo e de trabalho. Hoje a turma usa nos **dois sites da aula**. Em site dos outros, ver é livre; usar uma tela mudada para enganar alguém, não.

---

## 3. Antes da aula

### Nas férias, ou na semana anterior

- [ ] **Preencher a devolutiva de cada pessoa:** `../Avaliacao/Devolutiva_Individual_SA2.pdf`, só a **página 1**. A página 2 é para você. Use o registro da Aula 12 (Critérios da Aula 12, seção 8). Escreva um acerto que merece ser repetido e um próximo passo por critério em aberto.
- [ ] Separar quem ainda tem critério aberto e trazer o roteiro de recuperação da Aula 12, com a data combinada.
- [ ] Combinar com cada aluno que precisa de adequação (Plano de Aula, seção B). A lanchonete é em pé e a linha do tempo também: pergunte **em particular** quem prefere o papel de observação ou ficar sentado.
- [ ] Olhar as páginas de fechamento da Aula 12: a linha "vou fazer diferente" ajuda a pensar nas duplas novas.

### Um dia antes, num computador do laboratório (PEN-05)

- [ ] Copiar `Codigo_Fonte/AT04_SiteDoCampeonato` para `BE\Aula13`, abrir o `.csproj` e executar com **Ctrl + F5**. Anote as respostas destas três perguntas:

| Confira | Se não der certo |
|---|---|
| A janela preta abriu e mostra `Endereço: http://localhost:5080`? | Veja a seção 7: falta a parte de web do Visual Studio, ou use o Terminal |
| O navegador abriu sozinho? | Não foi testado aqui. Se não abrir, a turma digita `localhost:5080`. Diga isso antes da Parte A |
| Apareceu um aviso do Windows pedindo permissão de rede? | Não deveria: o servidor atende só o próprio computador. Se aparecer, clique em **Cancelar**: o site continua funcionando |

- [ ] Fazer o mesmo com `AT05_OficinaNaWeb`, em `localhost:5090`, **sem fechar** o primeiro.
- [ ] Apertar **F12** no navegador que a turma usa. Algumas escolas bloqueiam as ferramentas do desenvolvedor. Se estiver bloqueado, peça a liberação à TI ou use o plano B da seção 7.
- [ ] Digitar `curl.exe --version` no Terminal, para a AT07.
- [ ] Ensaiar a demonstração da E3 com o relógio (8 min) e a troca do placar no F12 (seção 4, passo 5).

### Para imprimir

| O que | Quantos | Observação |
|---|---|---|
| Caderno, páginas 1 a 5 | 1 por aluno | Páginas 2 e 3: AT01, uma folha só, frente e verso. Páginas 4 e 5: AT02, outra folha, porque você recolhe |
| Caderno, páginas 6 e 7 | 1 por grupo de quatro | AT03 |
| Caderno, páginas 8 a 12 | 1 por dupla | AT04 e AT05 |
| Caderno, páginas 13 e 14 | 1 por dupla **nova** | AT06: é a primeira folha da pesquisa |
| Caderno, página 15 | Algumas | AT07, para quem terminar antes |
| Caderno, página 16 | Algumas | AT08, apoio, no lugar das páginas 8 a 10 |
| Caderno, página 17 | 1 por aluno | Fechamento |
| `Kit_da_Lanchonete_AT03.pdf` | 1 por grupo, 3 folhas | Se puder, recorte a primeira vez; depois, reaproveite |
| `Cartoes_da_Linha_do_Tempo.pdf` | 1 para a turma, 7 folhas | Uma folha por cartão. A última tem os seis anos: recorte e **guarde separado** |
| Critérios, seções 1, 5 e 7 | 1, para você | Diagnóstica, ficha da autonomia e registro |

<img src="img/kit_da_lanchonete.png" alt="A primeira folha do kit: os quatro papéis, o cardápio do cliente, a lista da cozinha e as cinco rodadas" width="300">

- [ ] Conferir as anotações dos slides: as **respostas** estão só lá. Entregue o `Apresentacao.pdf` **depois da aula**.
- [ ] Preparar para a turma um `.zip` com `AT04_SiteDoCampeonato` e `AT05_OficinaNaWeb`. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Pedir para cada dupla trazer, ou baixar do repositório, o `ordens.json` da oficina. Quem não tiver usa o que vem pronto.

### No dia, antes de os alunos chegarem (10 min)

- [ ] Deixar o site do campeonato pronto para executar no computador do projetor, com a letra grande: **Ctrl** e a roda do mouse, no navegador e na janela preta.
- [ ] Abrir um espaço no fundo da sala para a fila da linha do tempo.
- [ ] Escrever no quadro **"quem pediu? quem respondeu?"** e, embaixo, a regra dos três: o material, a tela, uma pessoa.
- [ ] Deixar as devolutivas viradas para baixo, na ordem das mesas.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial, fazer a AT04 e a AT05 e ensaiar a demonstração | 1 h 40 | 30 min |
| Preencher as devolutivas da SA2 | cerca de 6 min por aluno | o mesmo |
| Imprimir e recortar o kit e os cartões | 35 min | 10 min |
| Depois da aula: a AT01, a AT02 e o registro | cerca de 3 min por aluno | o mesmo |

---

## 4. O F12, passo a passo

Faça estes seis passos uma vez antes da aula. São os mesmos da AT04.

**1. Abrir.** Com a página do campeonato na tela, aperte **F12**. Em alguns notebooks é **Fn + F12**. Outro caminho: **Ctrl + Shift + I**. O painel aparece do lado direito ou embaixo. Se ficar estreito, arraste a divisória.

**2. A aba Rede.** Clique em **Rede**, a do desenho de Wi-Fi. A lista está **vazia**: o F12 só anota o que passa depois que ele abre. Aperte **F5**.

<img src="img/tela_09_seis_de_perto.png" alt="O F12 na aba Rede com seis linhas: localhost, estilo.css, verde.svg, roxo.svg, azul.svg e laranja.svg. Todas têm status 200" width="520">

São **seis linhas**, as mesmas seis da janela preta. A ordem dos escudos muda a cada vez: o navegador pede os quatro quase juntos.

**3. Um pedido por dentro.** Digite `localhost:5080/api/jogos`, aperte F5 e clique em `jogos`. Abra **Cabeçalhos**:

<img src="img/tela_10_cabecalhos_de_perto.png" alt="A aba Cabeçalhos do pedido jogos. 3: URL da solicitação. 4: método de solicitação, GET. 5: código do status, 200 OK" width="520">

O endereço (3) e o método (4) **foram** no pedido. O código (5) **veio** na resposta.

**4. A aba Resposta.** Volte para `localhost:5080`, F5, clique em `localhost` e em **Resposta**. É o HTML, do jeito que chegou. Não há nenhuma palavra do C#.

<img src="img/tela_04_resposta.png" alt="A aba Resposta do pedido localhost: o HTML da página do campeonato, sem nenhuma palavra do C\#" width="520">

**5. Mudar o placar, só na tela.** É o passo em que mais gente se perde:

- Clique na **seta do canto** do F12 (o primeiro desenho da barra) e depois no `2` do placar. A aba **Elementos** abre com a linha `<b>2</b>` marcada.
- Dê **dois cliques no 2** que está dentro da linha, escreva `9` e aperte **Enter**.
- Se a linha inteira virou uma caixa de texto, a pessoa clicou fora do número: **Esc** e tentar de novo.

<img src="img/tela_06_nove_a_um.png" alt="A página do campeonato com o placar 9 a 1 e o F12 na aba Elementos, com a linha b 9 b marcada" width="520">

Aperte **F5**: volta para 2 a 1. Pode aparecer uma linha `GET /estilo.css` a mais na janela preta: foi o F12, que pediu o estilo para mostrar ao lado.

**6. Com o servidor desligado.** Feche a janela preta e aperte F5. A página que aparece é **do navegador**. Na aba Rede, a linha fica vermelha e **sem código**.

<img src="img/tela_07_desligado.png" alt="A página Hum, não consigo chegar a esta página, e o F12 com a linha localhost em vermelho, sem número na coluna Status" width="520">

> Nessa tela, a lista também mostra duas linhas `data:image`, com 200. São desenhos da própria página de erro do navegador, e não uma resposta do servidor. Se alguém apontar para o 200, olhe a coluna **Nome** com a turma.

---

## 5. Passo a passo da aula

### E1 — De volta (30 min · slides 1 a 10)

1. **O caminho de hoje (4 min · slides 1 e 2).** Leia a pergunta da capa: "digitei um endereço e apertei Enter. O que aconteceu até a página aparecer?". **Não responda.** Conte que o segundo semestre é o da web e que as duplas da SA2 continuam juntas até a oficina.
2. **A devolutiva da SA2 (6 min · slide 3).** Entregue as folhas viradas para baixo, de mesa em mesa. Três minutos de leitura em silêncio. Cada um escolhe o que vai fazer primeiro. Quem tem critério aberto combina a data com você, em voz baixa. **Não fale de nota**: a menção segue o Regimento (PEN-04).

#### Atividade 1, Parte A — O meu palpite (AT01 · 5 min · slides 4 e 5)

| | |
|---|---|
| **O que vai ser ensinado** | Nada ainda. A turma mostra a ideia que já tem |
| **Ferramenta** | Papel e lápis |
| **O que esperar do aluno** | Um desenho com setas, sem apagar |

Passe pelas mesas sem comentar. Repare em três coisas: há outro computador do outro lado? Há uma seta de volta? Alguém escreveu "programa"? **A folha fica com a pessoa:** a Parte B está no verso.

> "Não sei desenhar isso." — "Desenhe o que você acha. No fim do dia você vai corrigir, e não eu."

#### Atividade 2 — O que ficou do primeiro semestre (AT02 · 15 min · slides 6 a 10)

| | |
|---|---|
| **O que vai ser ensinado** | Nada novo: é um treino leve |
| **Ferramenta** | Papel, com o computador fechado |
| **O que esperar do aluno** | Seis respostas; "não lembro" vale |

- **10 min em silêncio (slide 7).** Diga: "não vale nota. Vale para o treino das próximas semanas".
- **5 min de conferência (slides 8 a 10).** Uma pessoa responde, você pergunta "por quê?" e segue. As respostas estão nas anotações e no Gabarito, seção 2.
- **Não reabra o assunto agora**, mesmo que muita gente erre. O que faltou volta em aquecimentos de 5 minutos (Critérios, seção 1).
- **Recolha as folhas da AT02.** Na linha do fim, elas dizem quem não tem computador ou internet fora da escola.

### E2 — Na lanchonete (30 min · slides 11 a 17)

#### Atividade 3 — Na lanchonete (AT03 · 30 min)

| | |
|---|---|
| **O que vai ser ensinado** | Quem pede, quem leva, quem responde; "não temos" × "ninguém respondeu"; quem decide o preço |
| **Ferramenta** | Kit de papel |
| **O que esperar do aluno** | Pedir só pelo papel, trocar de função e anotar uma linha por rodada |

1. **Os papéis (4 min · slides 11 e 12).** Grupos de quatro. Cada grupo recorta os papéis de pedido e as bandejas. A regra que vale: **cliente e cozinha não se falam**.
    - Sobrou gente? Em grupo de três, quem é garçom também anota. Em grupo de cinco, dois observam: um lê a rodada, o outro anota.
2. **As cinco rodadas (16 min · slide 13).** Você marca o tempo: 3 minutos cada, com 1 de sobra. Os papéis giram a cada rodada.

| Rodada | O que fazer | O que não pode faltar |
|---|---|---|
| 1 | Deixar o grupo se acertar | O papel com "Para", "Ação" e "O quê" preenchidos |
| 2 | Perguntar: "quantos papéis saíram?" | **Três** papéis. Se saiu um só, refaça: é um por coisa |
| 3 | Ouvir a resposta da cozinha | "Não temos isso", dito ou escrito |
| 4 | **Garantir o silêncio** | A cozinha de costas, sem gesto, por uns 20 segundos |
| 5 | Ver o cliente riscar o cardápio **dele** | A cozinha cobra pela lista **dela**: R$ 20 |

3. **De volta à web (8 min · slides 14 a 16).** Três minutos sobre as rodadas 3 e 4, com dois grupos falando. Dois sobre o preço riscado. Três para ligar os traços no caderno e conferir.

> **Onde a turma se engana:** liga o garçom ao HTTP. "O garçom **leva**. E o jeito de escrever o papel, que toda cozinha entende?" Esse é o HTTP.

4. **Os nomes certos (2 min · slide 17).** Cinco palavras no caderno. **Entregue agora** o `Material_Teorico.pdf`.

<img src="../img/lanchonete.png" alt="A lanchonete e a web: cliente e navegador, garçom e rede, cozinha e servidor. O papel do pedido é a requisição, e a bandeja é a resposta" width="520">

### E3 — Os dois lados (55 min · slides 18 a 29)

#### O docente demonstra — Um pedido de verdade (8 min · slides 18 a 22)

1. **As duas janelas (1 min · slide 18).** Execute o site com **Ctrl + F5**. Ponha as janelas lado a lado: **Windows + seta**. Diga só: "a preta é um programa em C\#, e fechar a janela desliga o servidor". **Não responda** por que há tantas linhas.
2. **O F12 (3 min · slide 19).** `localhost:5080/api/jogos`, **F12**, **Rede**, **F5**. Diga: "aqui, 'solicitação' é o nosso pedido".
3. **Um pedido por dentro (2 min · slide 20).** Os três dados. "O que foi? O que voltou?"
4. **O endereço, por partes (1 min · slide 21).** Aponte `localhost` (qual computador) e `:5080` (qual programa).
5. **A regra dos três (1 min · slide 22).** Leia, aponte para o quadro e avise: "quando me chamarem, eu vou perguntar o que vocês já tentaram".

**Desligue o servidor** e feche o F12: a Parte A começa com o palpite.

#### Atividade 4 — O site do campeonato por dentro (AT04 · 42 min · slides 23 a 26)

| | |
|---|---|
| **O que vai ser ensinado** | Uma página faz vários pedidos; o que cada código conta; o que é cópia e o que vale para todos |
| **Ferramenta** | Visual Studio (só para executar e editar o `jogos.json`) e o navegador com F12 |
| **O que esperar do aluno** | O palpite **antes** do teste, e a resposta tirada da tela |

| Quando | Parte | O que olhar |
|---|---|---|
| 0 a 10 min | A — Quantos pedidos cabem numa página? | Todas as duplas com a janela preta aberta? Só depois, confira o palpite |
| 10 a 22 min | B — Um pedido por dentro | Quem ainda não achou a aba Rede? É o ponto que mais trava |
| 22 a 42 min | C — Quatro experiências | Palpite escrito? Se não, a dupla volta ao papel |

**Trocar quem usa o mouse** a cada parte. Avise.

**As perguntas que ajudam, sem dar a resposta:**

| O que você vê | A pergunta |
|---|---|
| "Deram 12 linhas, e não 6" | "Quantas vezes a página abriu? O Visual Studio abriu uma. E vocês?" |
| "Deu erro, apareceu 404" | "Quem escreveu essa página? Leia a última linha dela." |
| Chamou você no servidor desligado: "não funciona mais" | "Cadê a janela preta?" |
| "Mudei para 9 e o Azul está ganhando!" | "Peça para a dupla do lado abrir a página dela. E agora?" |
| Trocou o 5 no `jogos.json` e não mudou | "Você salvou? O navegador pediu de novo?" |
| Apareceu "Deu erro no servidor", 500 | "A página diz uma linha do arquivo. Olhe essa e a de cima." |

**A janela do servidor na Parte A** (a hora e a ordem dos escudos mudam):

```text
    Hora      Pedido                        Resposta
  1 16:51:09  GET /                         200
  2 16:51:09  GET /estilo.css               200
  3 16:51:09  GET /escudos/azul.svg         200
  4 16:51:09  GET /escudos/verde.svg        200
  5 16:51:09  GET /escudos/laranja.svg      200
  6 16:51:09  GET /escudos/roxo.svg         200
```

**Quem precisar de apoio** recebe a AT08 no lugar das páginas 8 a 10: as mesmas telas e experiências, com respostas para escolher. **Quem terminar antes** faz a AT07 (slide 26), com o site ligado. No Terminal, é `curl.exe`: sem o `.exe`, o Windows PowerShell chama outro comando.

**A ficha da autonomia.** Enquanto circula, anote o que viu (Critérios, seção 5): "abriu o Material Teórico na seção 7", "leu a janela preta antes de chamar". Sem nível, sem adjetivo.

**Conferência (5 min · slides 27 a 29).** Uma pergunta por slide:

- Quem mandou o navegador pedir os escudos? *(A própria página.)*
- Veio um código. O servidor está ligado? *(Está: alguém respondeu.)*
- Num jogo on-line, onde ficam as suas moedas? *(No servidor.)*

<img src="../img/quem_respondeu.png" alt="À esquerda, o servidor ligado respondeu 404. À direita, o servidor desligado: ninguém respondeu e não há código" width="520">

**Intervalo (slide 30).** Aproveite para separar os cartões da linha do tempo e olhar as folhas da AT02: é a hora de montar as **duplas novas** (Critérios, seção 1).

### E4 — De onde isso veio (20 min · slides 31 a 36)

**A turma vira linha do tempo (10 min · slides 31 a 33).**

1. Seis grupos, um cartão para cada, **sem os anos**.
2. **4 min:** uma pessoa de cada grupo leva o cartão para a frente. A fila vai do mais antigo ao mais novo. Quem ficou sentado orienta.
3. **2 min:** alguém discorda? Precisa dizer **por quê**: "a página montada na hora precisa de um servidor antes".
4. **2 min:** entregue os seis anos. A fila se corrige.
5. **2 min:** slides 32 e 33. As datas não são para decorar. O que fica é: **entregar** páginas prontas, **montar** na hora, **dar só os dados**.

**O engano comum:** "As regras por escrito" antes de "Nasce a web". "O futebol começou com um livro de regras?"

**O ambiente e as características (10 min · slides 34 a 36).** São conhecimentos do Plano de Curso (1, 1.1 e 1.3, p. 48). Não leia a lista: para cada característica, peça **a prova** que a turma viu.

| Característica | A prova |
|---|---|
| Roda no servidor | A aba Resposta não tem C\# |
| Trabalha a pedido | A janela parada, sem F5 |
| Atende muita gente | O `jogos.json` mudado, e todos veem |
| Guarda e confere | O 9 que voltou para 2 |
| Fala um combinado | A página e o `/api/jogos` |

O slide 36 responde à pergunta que ficou da Aula 12: o painel em outra cidade pede o **JSON**.

### E5 — A oficina no navegador (30 min · slides 37 a 41)

#### Atividade 5 — A oficina no navegador (AT05 · 30 min)

| | |
|---|---|
| **O que vai ser ensinado** | Separar o trabalho do navegador do trabalho do servidor |
| **Ferramenta** | `AT05_OficinaNaWeb`, o `ordens.json` da dupla e o F12 |
| **O que esperar do aluno** | As próprias ordens num site e três porquês |

1. **Parte A (10 min · slide 38).** A dupla copia o `ordens.json` por cima do que veio e executa. É um momento bom: o trabalho do primeiro semestre aparece num site. Deixe a turma olhar.
    - Faltam **390 min** no arquivo pronto e no cartão X; **375** no cartão Y.
    - Veio 500 com o arquivo da dupla? Use o pronto e siga. A página diz a linha do problema: guarde para depois da aula.
2. **Parte B (10 min · slide 39).** N ou S, oito tarefas. **O valor está no porquê.** Se a dupla marcou certo e escreveu "porque sim", pergunte: "e se fosse no outro lado, o que daria errado?".
    - A tarefa 3 (somar) divide a sala. Aceite o N com argumento e pergunte: "se alguém mudar os números no F12, qual soma vale?".
3. **Parte C (6 min · slide 40).** Mudar a ordem 111 para `"Concluida"` no `ordens.json`, salvar e F5. **390 vira 270**; no cartão Y, **375 vira 285**.
4. **Os porquês (4 min · slide 41).** Três duplas leem os seus **antes** de você mostrar a tabela.

> "Precisa executar de novo?" Não. O servidor lê o arquivo a cada pedido.

### E6 — O mapa completo (15 min · slides 42 e 43)

#### Atividade 1, Parte B — O que eu sei agora (10 min + 5 min)

É a **evidência principal** da aula: mostra se a pessoa explica o caminho sozinha.

- **10 min, individual, sem consulta.** Não ajude. Quem travou escreve o que sabe e passa para o próximo passo. Anote quem parou, e em qual número.
- Quem escreve com dificuldade explica **falando**, apontando o mapa, para você.
- **5 min de correção,** com caneta de outra cor. Uma pessoa por passo. Depois, dois ou três contam **o que mudou** entre a Parte A e a B.
- **Recolha a folha.**

<img src="../img/caminho_do_pedido.png" alt="O mapa completo: 1, digito o endereço; 2, o navegador faz o pedido; 3, a rede leva; 4, o programa lê os dados e monta; 5, a resposta volta com um código; 6, o navegador desenha e pede o que falta" width="520">

### E7 — A pergunta da pesquisa (35 min · slides 44 a 50)

1. **O problema (2 min · slides 44 e 45).** Leia o contexto da Horizonte: a equipe programa em C\#, os servidores são Windows, e o sistema precisa durar anos. Mostre as seis aulas e o que é entregue no fim: um **parecer**, em que a dupla recomenda e explica. Os cinco critérios da SA3 estão nos Critérios, seção 6, com palavras simples.
2. **As duplas novas.** Leia os nomes no fim da E6, enquanto recolhe as folhas. Não explique o motivo. Se alguém pedir para trocar, combine em particular.
3. **A chuteira (3 min · slides 47 e 48).** "Qual é a melhor chuteira?" Deixe a turma discordar um pouco. Depois: "melhor **para quem**?" O slide 48 mostra como um fato vira critério.

#### Atividade 6 — A pergunta da pesquisa (AT06 · 25 min + 5 min)

| | |
|---|---|
| **O que vai ser ensinado** | Fazer uma pergunta com três partes; tirar um critério de um fato; escolher em quem acreditar |
| **Ferramenta** | Papel; Material Teórico, seções 10 e 12 |
| **O que esperar do aluno** | Quatro critérios com fato e uma pergunta escrita |

| Quando | O que fazer |
|---|---|
| Fatos, 3 min | Slide 49 na tela até o fim. Avise a cada mudança de parte |
| Já sabemos, falta descobrir, 5 min | "O que vocês já sabem de C\#?" |
| **Critérios, 7 min** | **Passe em todas as duplas.** "Por causa de qual fato?" |
| Pergunta, 5 min | Aponte as três partes: as opções, para quem e onde, os critérios |
| Fontes, 5 min | P, C ou N. O slide 50 só depois que marcarem |
| Partilha, 5 min | Duas duplas leem a pergunta. A turma procura as três partes |

> Se a turma atrasar, deixe as **fontes** para casa. Não corte os critérios.

**"Mas o curso é de C\#. A resposta já não está dada?"** É uma boa pergunta, e merece uma resposta honesta: "o curso segue com ASP.NET Core nos dois casos. Na pesquisa, você pode recomendar outro, se os argumentos sustentarem. No trabalho, você vai precisar convencer com fatos". (Plano de Ensino, BE-SA3, seção 17.)

**Não diga qual é o seu preferido.** Parte da turma pode parar de pesquisar.

**Conte que há uma pesquisa em casa** (BE-NP2a, 5 h), entregue na Aula 14 e conferida na Aula 17. Quem marcou que não tem computador ou internet conversa com você depois da aula.

### E8 — Fechamento (10 min · slides 51 a 53)

1. **Cinco perguntas (4 min · slide 51).** Uma pessoa por pergunta. Volte à da capa: "digitei um endereço e apertei Enter. E agora, você sabe?".
2. **Antes de sair (4 min · slide 52).** Semáforo, individual. A linha "hoje eu travei e resolvi com..." é a primeira informação sobre a autonomia. Recolha os fechamentos e confira se recolheu a AT01. **A AT06 fica com a dupla.** Janelas pretas fechadas.
3. **Na próxima aula (2 min · slide 53).** "Hoje só pedimos para **ver**. E para criar, trocar e apagar?"

---

## 6. Registro depois da aula

- **AT01, Parte B:** quem tem os seis passos em ordem e usa os nomes certos? Marque no registro (Critérios, seção 7). Se **um terço ou mais** da turma parou no mesmo passo, a Aula 14 começa por ele.
- **AT02:** conte os acertos **por questão**, e não por pessoa. Metade ou mais errou? O assunto vira aquecimento de 5 minutos, na aula que a tabela dos Critérios (seção 1) indica.
- **Pesquisa em casa:** faça a lista de quem não tem computador ou internet. Antes da Aula 14, combine com a escola um horário no laboratório ou na biblioteca, ou prepare as páginas oficiais impressas. O registro das horas não presenciais ainda depende da escola (PEN-09).
- **Ficha da autonomia:** guarde. São seis aulas de fatos até o nível, na Aula 18.
- **Fechamento:** conte os vermelhos por frase e leia as dúvidas.
- **Devolutivas da SA2:** anote as datas combinadas com quem tem critério aberto.
- **Tempos reais:** anote quanto durou a Parte C da AT04 e a AT06. São os que mais podem variar.
- **O que não funcionou no laboratório** (navegador que não abre, F12 bloqueado): registre e avise a TI. Todas as aulas até o fim da unidade usam as duas coisas.

---

## 7. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| A janela preta abre, e o navegador não | Configuração do navegador ou do Visual Studio | Abrir o navegador e digitar `localhost:5080` |
| "Este servidor já está ligado em outra janela" | O programa foi executado duas vezes | Fechar a **outra** janela preta e executar de novo |
| O Visual Studio não abre o projeto, ou pede para instalar algo | Falta a parte de web do Visual Studio ("Desenvolvimento ASP.NET e Web") | Pedir à TI. Enquanto isso, usar o Terminal: abra na pasta do projeto e digite `dotnet run`. Para desligar, **Ctrl + C** |
| "Hum... Não consigo chegar a esta página", fora da experiência 2 | A janela preta foi fechada, ou a porta está errada | Executar de novo. Campeonato: **5080**. Oficina: **5090** |
| Digitou `localhost:5080`, e o navegador fez uma busca na internet | O endereço foi digitado com espaço ou na caixa de busca | Digitar `http://localhost:5080` |
| O endereço virou `https://` e não abre | O navegador forçou a versão segura | Digitar com `http://`. Estes sites não usam `https` |
| O F12 não abre | Tecla de função do notebook, ou bloqueio da escola | **Fn + F12**, **Ctrl + Shift + I** ou o menu dos três pontos, em **Mais ferramentas**. Bloqueado: plano B |
| A lista da aba Rede está vazia | O F12 foi aberto depois do pedido | **F5** |
| Aparece uma linha `favicon.ico` | O navegador procura, sozinho, o desenho da aba | Está certo. O servidor responde e não anota |
| Chegaram linhas que a dupla não pediu | Outra aba aberta no mesmo endereço, ou o F12 pedindo o estilo | Fechar as outras abas e contar depois de um F5 |
| Página "Deu erro no servidor", 500 | Erro de digitação no `jogos.json` ou no `ordens.json` | A página diz a linha. Olhar essa e a de cima |
| Os minutos da oficina não são 390 nem 375 | A dupla concluiu outras ordens na SA2 | Está certo. Conferir pela diferença: ao concluir a 111, cai 120 (X) ou 90 (Y) |
| O projeto abre com muitos erros, ou não executa | Ele foi aberto de dentro do `.zip`, sem extrair | Extrair a pasta para `BE\Aula13` e abrir de lá |

**Plano B, sem F12.** A janela preta mostra quase tudo: a contagem, os endereços e os códigos. As Partes A e B usam a janela preta e as telas impressas no caderno. Na Parte C, faça a experiência 3 **no projetor**, com o seu computador.

**Plano B, sem projeto nos computadores.** Uma dupla por vez no computador do projetor, e a turma anota. **Sem internet:** nada muda. Os dois sites rodam no próprio computador.
