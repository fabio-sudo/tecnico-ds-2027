# Gabarito — Aula 13 (BE-A013) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As telas abaixo são **reais**. Os dois servidores e os programas da AT02 foram compilados e executados em 26/12/2026, com o .NET SDK 10.0.100, o Microsoft Edge em português e o `curl` do Windows (`_fontes/codigo_be_a013.py testar`).
>
> - Os servidores responderam aos pedidos certos, ao endereço que não existe, ao arquivo com erro e ao programa ligado duas vezes. A AT05 foi testada com o `ordens.json` do cartão X e com o do cartão Y.
> - No Visual Studio 2026, o site foi executado com **Ctrl + F5**, e a janela do servidor abriu. **Não foi testado:** se o Visual Studio abre o navegador sozinho nos computadores da escola. Confira na preparação (Guia do Docente, seção 3).

---

## 1. AT01 — O mapa do pedido

**Parte A não se corrige.** Leia para saber de onde a turma parte. O que costuma aparecer:

| No desenho | O que isso mostra | O que fazer |
|---|---|---|
| "O site vem do Google" ou "da nuvem" | A pessoa não vê um computador do outro lado | Guarde para a AT03: a cozinha existe |
| Só o monitor, com "carregando" | O caminho é invisível para ela | O F12 vai mostrar |
| Satélite, cabo, roteador | Conhece a rede, falta o **programa** | "E quando chega lá, quem responde?" |
| Computador → servidor → computador | Já tem a ideia da ida e da volta | Pergunte quantas vezes isso acontece por página |

**Parte B.** Nas caixas de cima: `localhost:5080` (ou o endereço de qualquer site) · **navegador** (ou cliente) · **GET /** (o pedido, a requisição) · **servidor** (o programa) · **os dados** (`jogos.json`) · **200 e a página** (a resposta). O número 6: volta ao passo **2**.

| Passo | Resposta esperada | Aceite também |
|---|---|---|
| 1 | Digito o endereço | "Clico num link" |
| 2 | O navegador faz o pedido | "Manda a requisição", "manda o GET" |
| 3 | A rede leva até o servidor | "Chega no servidor", "o garçom leva" |
| 4 | O programa lê os dados e monta a resposta | "A cozinha prepara", "o C\# roda" |
| 5 | A resposta volta, com um código | "Volta a página", "volta o 200" |
| 6 | O navegador desenha; se falta algo, pede de novo | "Aparece na tela" (pergunte: e as imagens?) |

Pronto para a Aula 14 quem tem **os seis passos em ordem** e usa **pedido, servidor e resposta**. O mapa completo está na figura `../../img/caminho_do_pedido.png`.

## 2. AT02 — O que ficou do primeiro semestre

| | Resposta | O que a questão mostra | Se muita gente errou |
|---|---|---|---|
| 1 | `Bia 2, Caio 0`. **Dois** objetos | Cada objeto guarda os seus dados | Refaça no quadro, com dois quadrados (Aula 1) |
| 2 | **Não compila.** O `private set` só deixa a própria classe mudar o `Gols` | Encapsulamento | Volta natural na SA4, nas regras da API |
| 3 | Não precisa perguntar o **tipo** ("você é goleira?"). Cada objeto sabe treinar | Polimorfismo | Aula 9, `seis_sinais` da Aula 12 |
| 4 | **Quais jogadores fizeram mais de um gol?** | Ler uma consulta | Aula 10. É muito usada na SA4 |
| 5 | Falta a **vírgula** depois de `"Azul"`; falta `"Verde"` entre **aspas** | A sintaxe do JSON | **Reforce logo:** o JSON aparece em todas as aulas da SA3 |
| 6 | `git pull` (1), `git add .` (2), `git commit` (3), `git push` (4) | O ciclo de todo dia | Aula 17: o primeiro projeto web vai para o repositório |

A tela da questão 1:

```text
Bia 2, Caio 0
```

A mensagem da questão 2, para mostrar se alguém duvidar: `error CS0272: A propriedade ou o indexador "Jogador.Gols" não pode ser usado neste contexto porque o acessador set é inacessível`.

**Questão 1, "Bia 2, Caio 2":** a pessoa pensa que a classe guarda um gol só para todos. É o engano mais importante de achar hoje.

**Como usar o resultado.** Não some pontos. Conte **quantas pessoas** acertaram cada questão e anote na ficha (Critérios e Instrumentos, seção 1). Metade ou mais errou? O assunto volta como aquecimento de 5 minutos, na aula que a mesma tabela indica. Poucas erraram? Conversa individual na AT05.

**As duplas novas** (Critérios e Instrumentos, seção 1): uma pessoa que foi bem nas questões 1 a 4 com uma que ainda não foi, sem dizer isso à turma. Olhe também quem **não tem computador fora da escola**: a pesquisa não presencial (BE-NP2a) precisa de um plano para essa pessoa.

## 3. AT03 — Na lanchonete

| Rodada | Papéis | O que voltou | A cozinha trabalhou? |
|---|---|---|---|
| 1. O pedido certo | 1 | "Aqui está", com o X-salada | Sim |
| 2. O combo | **3** | Três bandejas, uma por papel | Sim, três vezes |
| 3. Fora do cardápio | 1 | **"Não temos isso"** | **Sim**: leu, procurou e respondeu |
| 4. A cozinha fechou | 1 | **Nada** | Não |
| 5. O preço riscado | 1 | "Aqui está": a conta é **R$ 20** | Sim, com a lista **dela** |

1. **Rodadas 3 e 4.** Na 3 veio uma resposta: o cliente sabe o motivo e pode pedir outra coisa. Na 4 não veio nada: ele não sabe se demora, se ouviram, se fechou.
2. **R$ 20.** O cliente riscou a **cópia** dele. O preço que vale é o da lista da cozinha.
3. **Nada.** Ela só trabalha quando chega um papel.

**De volta à web:** Cliente → Navegador · Papel do pedido → Requisição · Garçom → Rede · O jeito combinado de preencher o papel → HTTP · Cozinha → Servidor · Lista da cozinha → Os dados · Bandeja → Resposta.

> O engano mais comum é ligar **Garçom → HTTP**. O garçom **leva**: é a rede. O HTTP é o **combinado** de como o papel é preenchido ("Para", "Ação", "O quê"), que qualquer cozinha entende.

## 4. AT04 — O site do campeonato por dentro

#### Parte A

3 e 4. **Seis** pedidos. A janela do servidor (as horas mudam, e a ordem das linhas 2 a 6 também pode mudar):

```text
    Hora      Pedido                        Resposta
  1 16:51:09  GET /                         200
  2 16:51:09  GET /estilo.css               200
  3 16:51:09  GET /escudos/azul.svg         200
  4 16:51:09  GET /escudos/verde.svg        200
  5 16:51:09  GET /escudos/laranja.svg      200
  6 16:51:09  GET /escudos/roxo.svg         200
```

`/` é a página, com os textos e os placares · `estilo.css` são as cores e os tamanhos · os quatro `.svg` são os escudos.

5. **Seis** linhas novas. Depois de fechar a aba, **nenhuma**. 6. "...quando alguém pede" (ou "quando chega um pedido").

> **Apareceram 12 linhas logo no começo?** A página abriu duas vezes: o Visual Studio abriu uma, e a pessoa digitou o endereço em outra aba. Está certo; conte de 6 em 6.

#### Parte B

1. **JSON.** Um **programa**.

3. e 4.

| O que o F12 chama de | Está escrito | Quer dizer |
|---|---|---|
| URL da solicitação | `http://localhost:5080/api/jogos` | O endereço do que eu pedi |
| Método de solicitação | `GET` | A ação: quero ver |
| Código do status | `200 OK` | Deu certo |

| Regras da conversa | Computador | Programa | O que eu quero |
|---|---|---|---|
| `http://` | `localhost` | `:5080` | `/api/jogos` |

5. **Nenhuma.** O C\# ficou no **servidor**; o que veio foi o resultado, em HTML. (Aceite "ficou na janela preta" e "ficou na cozinha".)

> Na lista aparece também o **`favicon.ico`**: é o navegador procurando, por conta própria, o desenho da aba. O nosso servidor responde e não anota, para a contagem não confundir. Quem perceber merece um elogio.

#### Parte C

| Experiência | O que apareceu | Na janela preta? | Código | Quem escreveu |
|---|---|---|---|---|
| 1. `/ranking` | "Não temos essa página" | **Sim** | **404** | O **servidor** |
| 2. Desligado | "Hum... Não consigo chegar a esta página" (Edge) | Não: ela nem existe | **Nenhum** | O **navegador** |

A experiência 1 é a rodada **3**. A 2 é a rodada **4**.

A linha que a experiência 1 deixa na janela do servidor:

```text
  8 16:51:09  GET /ranking                  404
```

**3.** Em outro computador: **2 a 1**. Depois do F5, volta para **2 a 1**: o navegador pediu a página de novo, e o servidor mandou a dele. Quem mudou foi só a **cópia** que estava na tela.

> Pode aparecer uma linha `GET /estilo.css` a mais na janela preta quando a aba Elementos abre: o F12 pediu o estilo para mostrar ao lado.

**4.** Mostrou **5 a 1**, sem executar de novo: o servidor lê o `jogos.json` a cada pedido.

Frase: "...muda **só para mim, até o F5**. O que muda para todo mundo está **no servidor**."

**Apareceu "Deu erro no servidor", com o código 500?** O `jogos.json` ficou com um erro de digitação. A própria página diz a linha:

```text
  <p>O pedido chegou, mas o jogos.json tem um erro na linha 5.</p>
```

Peça para olhar a linha indicada **e a de cima**. O código 500 é assunto da Aula 15; hoje basta: "o servidor respondeu, e o problema é dele".

## 5. AT05 — A oficina no navegador

#### Parte A

| Pergunta | Arquivo pronto, ou cartão X | Cartão Y |
|---|---|---|
| Quantos minutos faltam? | **390** | **375** |
| Quantos pedidos a página fez? | **3**: a página, o estilo e a engrenagem | 3 |
| Endereço da ordem 108 | `localhost:5090/ordens/108` | igual |
| `/ordens/999` | **404** | 404 |
| `/api/ordens` | As ordens em **JSON**: o conteúdo do `ordens.json` | igual |

A janela do servidor da oficina:

```text
  1 16:51:10  GET /                         200
  2 16:51:10  GET /estilo.css               200
  3 16:51:10  GET /engrenagem.svg           200
  4 16:51:10  GET /ordens/111               200
  5 16:51:10  GET /ordens/999               404
```

**A dupla usou o próprio arquivo e veio 500?** O arquivo tem um erro de digitação ou um dado que a classe não conhece. Troque pelo pronto e siga; depois da aula, compare os dois.

#### Parte B

| | A tarefa | | Por quê |
|---|---|---|---|
| 1 | Desenhar a tabela | **N** | Cada pessoa tem uma tela |
| 2 | Ler o `ordens.json` | **S** | O arquivo está no servidor; o navegador nem enxerga |
| 3 | Somar os minutos | **S** | O número já vem pronto na página: veja na aba Resposta |
| 4 | Fazer o pedido do clique | **N** | Quem pede é o cliente |
| 5 | Decidir que a 999 não existe | **S** | Só ele tem a lista |
| 6 | Letra maior | **N** | Muda só a tela daquela pessoa (Ctrl e +) |
| 7 | Guardar que a 111 terminou | **S** | Precisa valer para todos e continuar amanhã |
| 8 | Conferir quem pode mudar | **S** | No navegador, qualquer um risca o próprio cardápio |

**A tarefa 3 gera boa conversa.** O navegador **também** sabe somar, e às vezes soma. Se alguém defender o N com um argumento ("ele tem os números na tela"), aceite e pergunte: "e se a pessoa mudar os números no F12, qual soma vale?".

#### Parte C

**No `ordens.json` do servidor.** É o único lugar de onde os três recebem os dados.

| | Antes | Depois |
|---|---|---|
| Arquivo pronto, ou cartão X (a 111 tem 120 min) | 390 | **270** |
| Cartão Y (a 111 tem 90 min) | 375 | **285** |

Carla precisa **pedir de novo**: F5. O servidor não avisa ninguém por conta própria. (Aviso automático existe: é a Aula 43. Hoje, não abra o assunto.)

"O que mudou com o servidor na frente?" Boas respostas: qualquer navegador vê as ordens; ninguém precisa instalar o programa; todos veem os mesmos dados.

## 6. AT06 — A pergunta da pesquisa

**1. Os fatos.** Ajudam a **escolher** a ferramenta: **B** (precisa responder a página e dados), **C** (equipe em C\#, servidores Windows) e **D** (suporte por anos). O **A** explica por que mudar, e não qual escolher.

**2. Exemplos.** *Já sabemos:* o que é um framework; que a equipe usa C\#; o que é JSON. *Precisamos descobrir:* que linguagem cada um usa; se roda em Windows; até quando tem suporte; se é bom para fazer API; se é pago.

**3. Critérios possíveis.** Qualquer critério ligado a um fato vale:

| O que comparar | Fato | Que resposta procurar |
|---|---|---|
| Linguagem | C | A equipe já conhece, ou precisa aprender do zero? |
| Roda em Windows Server | C | A documentação oficial explica como? |
| Tempo de suporte | D | Até que data a versão atual recebe correção? |
| Facilidade para fazer API em JSON | B | Já vem pronto, ou precisa instalar algo? |
| Documentação em português | C | A equipe consegue ler sozinha? |
| Custo | sem fato escrito | Aceite se a dupla **disser** que supõe: "a empresa quer saber quanto custa" |

**"É famoso", "é o mais usado", "é bonito":** pergunte "por causa de qual fato?". Popularidade pode entrar se virar algo que se mede e que ajuda a Horizonte ("é fácil contratar quem sabe?").

**4. Uma pergunta boa:** *Entre o ASP.NET Core e dois destes (Django, Laravel, Spring Boot, Rails), qual é o melhor para uma empresa que já programa em C\#, tem servidores Windows e precisa mostrar as ordens no navegador e em outras telas, considerando linguagem, suporte por vários anos, facilidade para fazer API e documentação?*

Falta alguma parte? Devolva com a pergunta: "melhor **para quem**?" ou "vai comparar **o quê**?". **Não corrija a redação:** quem escreve é a dupla.

**5. As fontes.**

| Onde achei | | Por quê |
|---|---|---|
| Documentação oficial do Django | **P** | Quem faz a ferramenta diz o que ela faz |
| Vídeo "Os 10 melhores" | **C** | Serve para conhecer nomes; não diz para quem é melhor |
| Datas de suporte, na página da Microsoft | **P** | É quem dá o suporte. Para data, é a melhor fonte |
| Assistente de inteligência artificial | **C** | Pode errar datas e inventar endereço. Confirme na fonte |
| "Laravel não presta, use Rails" | **N** | Opinião sem explicação |

## 7. AT07 — A resposta por escrito

2. **`HTTP/1.1`**: a versão das regras. **`200`**: o código. **`OK`**: o código em palavras.

3. A primeira linha é `HTTP/1.1 404 Not Found`. **Veio** uma página junto, a mesma do navegador:

```text
HTTP/1.1 404 Not Found
Content-Length: 451
Content-Type: text/html; charset=utf-8
```

4. **Não**, nesta janela: as duas linhas são iguais, `GET /ranking`. (Quem fez o `-v` vai notar que o `curl` se apresenta, em `User-Agent`. É um cabeçalho, assunto da Aula 15.)

5. No pedido a `/estilo.css`, por exemplo:

```text
> GET /estilo.css HTTP/1.1
```

```text
< HTTP/1.1 200 OK
```

6. **Nenhum código.** O `curl` diz que não conseguiu conectar. O número de milissegundos muda:

```text
curl: (7) Failed to connect to localhost:5080 after 36 ms: Could not connect to server
```

## 8. AT08 — Apoio

Janela preta: **o servidor** · **6 pedidos** · `estilo.css`: **as cores e os tamanhos** · `azul.svg`: **uma imagem** · F5: **vieram todos de novo**.

`/api/jogos`: **JSON** · Método **GET** · Código **200** · `localhost`: **qual computador**; `:5080`: **qual programa**; `/api/jogos`: **o que eu quero**.

Experiência 1: **404**, **o servidor**. Experiência 2: **nenhum código**, **o navegador**. Experiência 3: **voltou para 2**. Experiência 4: **ficou 5**.

O C\# roda no **servidor**. O que eu mudo no **navegador** só muda para mim. Os dados de verdade ficam no **servidor**.

## 9. A linha do tempo (E4)

| Ano | Cartão |
|---|---|
| 1990 | Nasce a web |
| 1993 | Livre para todos |
| 1995 | A página montada na hora |
| 1997 | As regras por escrito |
| 2005 | O que se repete já vem pronto |
| 2016 | O nosso candidato |

**Erro comum:** pôr "As regras por escrito" antes de "Nasce a web". Pergunte se o futebol começou com um livro de regras. Primeiro as pessoas jogaram; depois, combinaram por escrito.

## 10. Material Teórico, seção 15

1. Digito → o navegador pede → a rede leva → o servidor lê os dados e monta → a resposta volta com um código → o navegador desenha (e pede o que falta).
2. **22**: a página, o estilo e 20 fotos.
3. **Está ligado.** Veio um código: alguém respondeu. O endereço certo é `/api/jogos`.
4. Se o servidor está ligado. Depois, se a porta está certa.
5. O celular tem uma **cópia**. O número que vale está no servidor, e ele conferiu.
6. Somar os pontos: **servidor**. Letra: **navegador**. Guardar o resultado: **servidor**. Desenhar o escudo: **navegador**.
7. Para dizer **qual programa** daquele computador deve atender.
8. Porque outro programa precisa dos **dados**, e não do desenho.
9. Exemplo: *Entre o console A, o B e o C* (as opções), *qual é o melhor para a sala de convivência, com 40 pessoas usando no intervalo* (para quem e onde), *considerando jogos para quatro pessoas, preço e resistência* (os critérios)?
10. Ainda não. Falta a **fonte** (quem contou, quando) e falta dizer **por que isso importa** para a empresa.
