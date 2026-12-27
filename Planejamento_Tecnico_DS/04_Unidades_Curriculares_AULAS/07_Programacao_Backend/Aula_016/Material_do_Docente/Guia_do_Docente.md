# Guia do docente — tutorial para aplicar a Aula 16 (BE-A016) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_016.md`;
> - critérios, fichas e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_016.md`;
> - guia do Visual Studio, o mesmo de Lógica: seção 10;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (48 slides).
>
> **Sobre as telas.** São capturas reais, feitas em 27/12/2026 com o Insomnia 13.5.0, **sem conta**, no tema claro, e com o Microsoft Edge. O Insomnia só existe em inglês e se atualiza sozinho: um botão pode mudar de lugar. As linhas da janela do servidor aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

**Duas frases para repetir o dia todo:**

- antes do intervalo: "**o endereço diz a coisa; o método diz a ação**";
- depois do intervalo: "**o dado é o mesmo; só muda a roupa**".

**Hoje ninguém digita C\#.** A API vem pronta, com **duas portas** para o mesmo cadastro: a antiga, mal desenhada, e a nova, no estilo REST. Ninguém recebe a lista dos endereços novos. A turma descobre.

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-6 | Dúvida da Aula 15; **Atividade 1** — O que este endereço faz? | Um endereço pode esconder ou enganar | Papel | Palpite com nota; um endereço que dá medo |
| E2 | 30 | 7-14 | Exposição; **Atividade 2** — Monte o pedido | *Web service*, recurso, REST | Kit de cartões | Descobrir por que os cartões pretos sobram |
| E3 | 50 | 15-22 | Demonstração; **Atividade 3** — Conserte os endereços | Corrigir rotas e provar no teste | **Insomnia** | O endereço escrito **antes** do teste |
| — | 15 | 23 | Intervalo | — | — | — |
| E4 | 35 | 24-30 | Exposição; **Atividade 4** — O mesmo time, em duas roupas | JSON × XML | **Insomnia** | Seis dados copiados dos dois lados |
| E5 | 40 | 31-37 | Exposição; **Atividade 5** — Conserte o XML | As quatro regras do XML | **Insomnia** | Ler a mensagem antes de mexer |
| E6 | 30 | 38-41 | **Atividade 6** — As rotas da oficina | Aplicar tudo num sistema novo | Papel | Quatro rotas, entrada e saída, um XML |
| E7 | 10 | 42-43 | Exposição: REST × SOAP | Reconhecer um SOAP | Projetor | Dizer onde está a ação em cada um |
| E8 | 15 | 44-48 | O combinado da equipe; a pesquisa; fechamento | Seguir um padrão | Papel | Semáforo e "como eu resolvi quando travei" |

Soma: 15 + 30 + 50 + 35 + 40 + 30 + 10 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

---

## 2. O assunto em uma página, para entrar em aula com segurança

**Web service, API, REST: qual é a diferença?** *Web service* é qualquer serviço que um programa oferece a outros, pela rede. REST é **um jeito de desenhar** esse serviço. A nossa API é um *web service* no estilo REST. A turma só precisa disso.

**As peças do endereço.**

<img src="../img/pecas_do_endereco.png" alt="As peças do pedido: a ação, a coisa, qual, as coisas de dentro e o filtro" width="520">

| A dúvida | Em uma frase |
|---|---|
| Caminho ou filtro? | O caminho diz **qual** coisa. O filtro diz **só algumas** |
| Plural ou singular? | O REST não obriga. O costume é o plural, e o importante é não misturar |
| `PUT` ou `PATCH`? | `PUT` troca a ficha inteira. `PATCH` muda um pedaço (Aula 14) |
| `/times/1/jogadores` ou `/jogadores?time=Azul`? | As duas estão certas. Quem desenha escolhe e avisa a equipe |

**Por que um `GET` não pode apagar.** A norma do HTTP chama o `GET` de método **seguro** (RFC 9110, seção 9.2.1): quem pede só quer ver. Buscadores, miniaturas de mensagens e navegadores confiam nisso e abrem links **sozinhos**. Um link que apaga vai ser aberto por um deles.

**JSON e XML.** Os dois guardam o mesmo dado. Três diferenças bastam para hoje: o XML repete o nome ao fechar; no XML tudo é texto; e a lista é feita de tags repetidas. Nenhum é melhor. **Quem decide é o sistema do outro lado.**

**SOAP.** O Plano de Curso o cita nas recomendações (PC p. 51). A BE-SA3 (seção 17) pede para **só comparar com REST, sem desenvolver**. São 10 minutos.

**As perguntas que costumam aparecer, e até onde ir hoje:**

| Se perguntarem... | Responda em uma frase | Quando volta |
|---|---|---|
| "Quem obriga a usar REST?" | "Ninguém. É um combinado que quase todo mundo segue, e por isso dá para adivinhar." | Aula 19 |
| "E o `login`? É uma ação!" | "Boa. Nem tudo cabe perfeito. Muita gente trata como criar uma *sessão*." | Aulas 48 e 49 |
| "Por que tem `/api` na frente?" | "Para separar o que é para programas do que é página." | Aula 19 |
| "XML não é a mesma coisa que HTML?" | "São parecidos. No HTML, os nomes das tags já existem. No XML, você inventa." | Front-End |
| "Dá para escrever o XML em C\#?" | "Dá. O C\# lê e escreve XML para você." | Aula 42 |
| "Por que não usam só JSON?" | "Porque o outro sistema já existe e só entende XML." | Aula 42 |

---

## 3. Antes da aula

### Alguns dias antes

- [ ] Olhar o registro da Aula 15 (Critérios da Aula 15, seções 3, 6 e 7) e decidir:

| O que olhar | O que muda na E1 |
|---|---|
| Semáforo: a frase com mais vermelhos | É a pergunta de 2 minutos. O slide 3 tem as quatro: use **só uma** |
| AT06 da Aula 15, situação b (o 422) | Um terço ou mais errou? Troque o slide 3 por três códigos novos e a mão levantada (3 min) e pule o item 4 da AT01 |
| BE-NP2a: quem ainda não começou | Conversa em particular **antes** da aula. A entrega é na Aula 17 |

### Um dia antes, num computador do laboratório (PEN-05)

- [ ] **O Insomnia abre sem conta?** É o mesmo da Aula 15: *Continue* e *Use local Scratch Pad*. Não abriu? Plano B, seção 7.
- [ ] **A API liga?** Copiar `Codigo_Fonte/AT03_DuasPortas` para `BE\Aula16`, abrir o `.csproj` e executar com **Ctrl + F5**. A janela preta mostra `Endereço: http://localhost:5080`, e o navegador abre a lista da API antiga, com **Fichas no cadastro: 6**.
- [ ] Apareceu "Já existe um servidor ligado neste endereço"? É o portal da Aula 15, que usa a mesma porta. Feche a outra janela preta.
- [ ] Ensaiar as três demonstrações com o relógio: o link que apaga (8 min), as quatro regras (8 min) e a carta (5 min).

### Para imprimir

| O que | Quantos | Observação |
|---|---|---|
| Caderno, páginas 1 e 2 | 1 por aluno | A lista das atividades e a AT01 |
| Caderno, página 3 | 1 por grupo | AT02 |
| Caderno, páginas 4 a 10 | 1 por dupla | AT03, AT04 e AT05 |
| Caderno, páginas 11 e 12 | 1 por aluno, **frente e verso** | AT06: você recolhe |
| Caderno, página 13 | Algumas | AT07, para quem terminar antes |
| Caderno, página 14 | Algumas | AT08, apoio: no lugar da página 5 |
| Caderno, página 15 | 1 por aluno | Fechamento: você recolhe |
| `Kit_Monte_o_Pedido_AT02.pdf` | 1 por grupo, 3 folhas, **em cores** | O tabuleiro fica inteiro. Cartões e missões são recortados e podem ser reaproveitados |
| Critérios, seções 2 a 5 | 1, para você | Lista, ficha da autonomia e registro |

**Sem impressora colorida?** Os cartões têm o nome da peça embaixo ("a ação", "a coisa", "qual"). Os pretos dizem "onde usar?".

<img src="img/kit_cartoes.png" alt="A folha com os 24 cartões do kit: métodos, coisas, números, filtros e os cartões pretos" width="420">

- [ ] Preparar para a turma um `.zip` com `AT03_DuasPortas`. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas** estão lá e no slide 21. Entregue o `Apresentacao.pdf` **depois da aula**.

### No dia, antes de os alunos chegarem (10 min)

- [ ] Ligar a API no computador do projetor. Abrir o Insomnia e o navegador, com a letra grande.
- [ ] Escrever no quadro **"o endereço diz a coisa; o método diz a ação"** e cobrir com uma folha. A frase aparece no fim da E2.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial, fazer as AT03 a AT05 e ensaiar | 1 h 30 | 30 min |
| Conferir o laboratório (Insomnia e API) | 15 min | 10 min |
| Imprimir e recortar os kits | 30 min | 5 min |
| Depois da aula: a AT06 e o registro | cerca de 3 min por aluno | o mesmo |

---

## 4. As ferramentas, passo a passo

Faça estes oito passos uma vez antes da aula. São os das AT03, AT04, AT05 e AT07. Ligue a API primeiro. Para entrar no Insomnia sem conta e criar o pedido, veja o Guia da Aula 15, seção 4, passos 1 e 2.

**1. A página da API antiga.** Ela abre sozinha. Só o item 5 não é link: `POST` não cabe num link.

<img src="../img/pagina_da_api_antiga.png" alt="A página da API antiga, com oito endereços e o total de fichas: 6" width="420">

**2. O link que apaga.** Clique no item 7. Aparece "Ficha 4 apagada.". Volte à página: **Fichas no cadastro: 5**. Para recomeçar, feche a janela preta e ligue de novo.

**3. Um endereço certo.** `GET` em `localhost:5080/api/times/1`:

<img src="img/tela_02_nova.png" alt="O Insomnia com GET em /api/times/1, 200 OK e o time Azul em JSON" width="520">

**4. Um endereço errado.** A API nova explica. Quem usa o filtro no lugar do caminho recebe a pista:

<img src="img/tela_06_filtro_400.png" alt="GET em /api/times?numero=1: 400 e a explicação de que o número vai no caminho, depois de uma barra" width="520">

**5. Em XML.** Do lado **esquerdo**, aba **Headers** (1), a etiqueta `Accept` com `application/xml` (2), **Send** (3). O tamanho aparece ao lado do código (4):

<img src="img/tela_07_time_em_xml.png" alt="O Insomnia com Accept application/xml: 200 OK, 201 B e o time Azul em XML" width="520">

> **Três armadilhas que apareceram no teste:**
>
> - **O tamanho some** quando a janela está estreita. Alargue ou recolha a lista da esquerda.
> - **O `Accept` esquecido ligado.** Na AT05, a resposta do `POST` voltaria em XML. Funciona, mas confunde.
> - **O Insomnia não fecha as tags sozinho.** Com o JSON ele fecha a chave; com o XML, quem fecha é a pessoa. Aqui, isso é bom.

**6. Mandar um XML.** Aba **Body** (1), clique em *No Body*, escolha **XML** (2). O Insomnia escreve o `Content-Type` sozinho.

<img src="../Atividades/img/tela_02_corpo_xml.png" alt="A aba Body aberta na lista de formatos, com XML marcado" width="260">

**7. A ficha com erro e a consertada.** A mensagem diz a linha:

<img src="img/tela_09_ficha_1_erro.png" alt="POST com a ficha 1: 400, a tag time abriu na linha 4 e não fechou" width="520">

<img src="img/tela_10_ficha_1_certa.png" alt="POST com a ficha 1 consertada: 201 e a ficha 7" width="520">

A ficha 4 traz duas pessoas. Com a tag `<jogadores>` em volta, um pedido só cria as duas:

<img src="img/tela_11_ficha_4_certa.png" alt="POST com a ficha 4 consertada: 201 e duas fichas, Davi e Malu" width="520">

**8. A carta.** `POST` em `localhost:5080/servico`, Body em **XML**, com o conteúdo de `Fichas/carta_soap.xml`. Troque o `1` por `99`: volta **500**, com o motivo dentro da carta.

<img src="img/tela_13_carta_500.png" alt="POST em /servico pedindo o time 99: 500 e, no envelope, Não temos o time 99" width="520">

**A janela preta** mostra em maiúsculas o que a porta antiga mudou com um simples `GET`:

```text
  7 14:52:36  GET /antiga/mudarPosicao?jogador=3&posicao=Ala    200     MUDOU a ficha 3
  8 14:52:36  GET /antiga/apagarJogador?numero=4                200     APAGOU a ficha 4
 11 14:52:36  GET /antiga/time?numero=99                        200     não achou, mas disse 200
```

---

## 5. Passo a passo da aula

### E1 — O que este endereço faz? (15 min · slides 1 a 6)

1. **O caminho de hoje (1 min · slides 1 e 2).**
2. **Uma pergunta que ficou (2 min · slide 3).** Diga a **cor** da frase que teve mais vermelhos na Aula 15.

#### Atividade 1 — O que este endereço faz? (AT01 · 12 min · slides 4 a 6)

| | |
|---|---|
| **O que vai ser ensinado** | Um endereço pode se explicar, esconder ou enganar |
| **Ferramenta** | Papel, com o computador fechado |
| **O que esperar do aluno** | Seis palpites com nota; um endereço que dá medo e o motivo |

- **8 min em silêncio.** Não existe palpite errado: existe endereço ruim.
- **4 min de conferência (slide 6).** "Em qual você teria medo de clicar?" Quase todos dizem o da foto. "E os que você entendeu na hora, o que têm em comum?" Guarde a palavra **coisa**.
- Alguém diz que o `POST /listar` "está errado"? "Está estranho. Já vamos saber por quê."

### E2 — Monte o pedido (30 min · slides 7 a 14)

#### O docente explica — Serviço, coisa, ação (10 min · slides 7 a 9)

1. **Para gente e para programa (4 min · slide 7).** A figura é a da Aula 13. O nome novo é *web service*. Peça mais um exemplo à turma.
2. **Coisas (3 min · slide 8).** "No aplicativo que você mais usa, quais são as coisas?" Vídeos, conversas, músicas. Escreva **recurso** no quadro: é o nome dos livros.
3. **Ações (3 min · slide 9).** Os cinco métodos da Aula 14. **Não monte nenhum endereço no quadro.** É o trabalho do grupo.

#### Atividade 2 — Monte o pedido (AT02 · 20 min · slides 10 a 14)

| | |
|---|---|
| **O que vai ser ensinado** | Montar um pedido com peças; uma coisa, todas ou só algumas; onde fica a ação |
| **Ferramenta** | `Kit_Monte_o_Pedido_AT02`, tesoura |
| **O que esperar do aluno** | Oito pedidos lidos em voz alta; os cartões pretos sobrando na mesa |

<img src="img/kit_tabuleiro.png" alt="O tabuleiro do kit, com as casas da ação, da coisa, de qual, das coisas de dentro e do filtro" width="420">

1. **Recortar (3 min · slides 10 e 11).** Uma pessoa lê a missão, o grupo monta, outra lê o pedido, uma copia. Troquem os papéis a cada missão.
2. **Montar (12 min · slide 12).** Circule e **pergunte**, sem corrigir:

| Você vê | Pergunte |
|---|---|
| `DELETE` e o cartão `/apagar` | "O método já não disse isso?" |
| O cartão `/goleiros` | "E se eu quiser os alas? Vamos precisar de outro cartão?" |
| `/jogadores` com `/2`, na missão 3 | "Isso é o jogador 2 ou são os jogadores do time 2?" |
| Quatro casas cheias em todas as missões | "Nem toda casa é usada. O que esta missão pede?" |

3. **Conferir (5 min · slides 13 e 14).** "O que os cartões pretos têm em comum?" Peça a regra a um grupo **antes** do slide 14. Descubra a frase do quadro. Só agora diga o nome: isso é **REST**.

### E3 — Conserte os endereços (50 min · slides 15 a 22)

#### O docente demonstra — O link que apaga (8 min · slides 15 e 16)

1. **A API antiga (4 min · slide 15).** **Ctrl + F5.** Leia dois endereços em voz alta. "Fichas no cadastro: 6. Guardem." Peça palpites: "o que acontece se eu clicar no 7?".
2. **O clique (4 min · slide 16).** Clique. Volte à página: **5**. "Alguém confirmou?" Conte os três programas que abrem links sozinhos. Feche e ligue de novo.

#### Atividade 3 — Conserte os endereços (AT03 · 4 + 28 + 10 min · slides 17 a 22)

| | |
|---|---|
| **O que vai ser ensinado** | Tirar a ação do endereço; escolher caminho ou filtro; provar que o novo faz o mesmo |
| **Ferramenta** | `AT03_DuasPortas`, Insomnia, navegador e o quadro de consulta da Aula 15 |
| **O que esperar do aluno** | O endereço escrito **antes** do teste; o corpo da resposta lido no erro; a tabela completa |

| Quando | O que olhar |
|---|---|
| 0 a 4 min | Todas as duplas com a janela preta e o Insomnia **sem conta**? |
| 4 a 6 min | Mostre o slide 20 por um minuto: como ler o erro. Volte ao 19 |
| 6 a 18 min | Itens 1 a 4. Estão escrevendo antes de testar? |
| 18 a 27 min | Itens 5 a 7. O método mudou? O corpo **b** está no `PATCH`? Quem usa o mouse já trocou? |
| 27 a 32 min | Item 8. "O que a Aula 15 usou para pedir a planilha?" |

**Não diga o endereço certo.** Pergunte: "o que a resposta contou?". Quem precisar de apoio recebe a AT08.

**Conferência (10 min · slides 21 e 22).**

1. **A tabela (5 min).** Só projete o slide 21 quando todas as linhas estiverem escritas. "Que palavras sumiram? Para onde a ação foi?"
2. **O time 99 (5 min).** O corpo é igual. O código, não. "Qual das duas portas um programa entende?"

**Intervalo (slide 23).** Entregue agora o `Material_Teorico.pdf`: antes, ele daria o modelo das respostas da AT03.

### E4 — O mesmo dado, em duas roupas (35 min · slides 24 a 30)

#### O docente explica — Como se lê um XML (5 min · slides 24 e 25)

1. **Duas roupas (3 min).** A mesma cor é o mesmo dado. "Achem o preço dos dois lados."
2. **As partes (2 min).** Tag, valor, tag de fora, atributo. **Não adiante as regras.**

#### Atividade 4 — O mesmo time, em duas roupas (AT04 · 30 min · slides 26 a 30)

| | |
|---|---|
| **O que vai ser ensinado** | Pedir o mesmo dado em dois formatos; ler um XML; escolher pelo destino |
| **Ferramenta** | Insomnia, aba **Headers**; Visual Studio, no fim |
| **O que esperar do aluno** | Seis dados copiados com todos os sinais; uma diferença descoberta por eles |

1. **Parte A (10 min · slides 27 e 28).** Copiem com aspas, barras e sinais.
2. **Parte B (10 min · slide 29).** O item 1 é o mais importante: com os nomes tapados, só no JSON se vê que 6 é número. O item 5 costuma surpreender: o projeto do Visual Studio é um XML.
3. **Conferência (10 min · slide 30).** "XML é mais seguro", "JSON é mais moderno": peça o motivo. O que vale é o que eles **viram**. Feche com a pergunta certa: "que formato o outro lado recebe?".

### E5 — Conserte o XML (40 min · slides 31 a 37)

#### O docente explica — As quatro regras (8 min · slides 31 e 32)

1. **Uma de cada vez (5 min).** Tape o "vale" e pergunte como se conserta.
2. **Vale ou não vale? (3 min).** Mão aberta ou fechada; quem preferir responde num papel. O terceiro **vale**, e a turma vai estranhar. Não resolva: a resposta aparece na Parte B.

#### Atividade 5 — Conserte o XML (AT05 · 32 min · slides 33 a 37)

| | |
|---|---|
| **O que vai ser ensinado** | Usar a mensagem de erro; aplicar as regras; escrever um XML do zero |
| **Ferramenta** | `ficha_1.xml` a `ficha_4.xml`; Insomnia, Body em XML; Visual Studio, para abrir os arquivos |
| **O que esperar do aluno** | Mandar **com o erro** primeiro; quatro 201; a ficha da Vivi escrita no papel |

- **Parte A (14 min · slide 34).** "Em que linha ela disse que está?" A ficha 4 é a mais difícil: "São duas pessoas. Quem abraça as duas?"
- **O Visual Studio pode sublinhar o erro** ao abrir o arquivo. Tudo bem: ele também conhece as regras.
- **Parte B (10 min · slide 35).** Uma pessoa escreve, a outra confere pelas quatro regras. Só depois digitam.
- **Conferência (8 min · slide 36).** `<gols>um</gols>` segue as regras, e a API recusa. "Quem percebeu: o XML ou o programa?"

**Quem terminou antes** faz a AT07 (slide 37). Peça a essa pessoa que conte o que achou, na E7.

**A ficha da autonomia.** É a **quarta** observação, e a última antes do nível, na Aula 18. Comece por quem ainda não foi visto.

### E6 — As rotas da oficina (30 min · slides 38 a 41)

#### Atividade 6 — As rotas da oficina (AT06 · 24 + 6 min)

É a **evidência** da aula no plano de ensino: *tabela de rotas corrigida e comparação JSON × XML*.

| | |
|---|---|
| **O que vai ser ensinado** | Levar a regra para outro sistema; dizer o que entra e o que sai |
| **Ferramenta** | Papel, com as folhas do dia e o quadro da Aula 15 |
| **O que esperar do aluno** | Quatro rotas sem ação no endereço; a ordem 12 em XML; um uso para cada formato |

- **14 min para as rotas (slide 39), 10 para o resto (slide 40).** Avise a troca. Não ajude nas rotas: anote o que ficou no endereço.
- **"O que entra?"** é a pergunta da BE-CT06: número, filtro ou corpo. **"O que sai?"** é o código e o dado.
- **Recolha as folhas** antes da conferência.
- **6 min de conferência (slide 41).** O equipamento 8 tem **duas** respostas certas. É uma boa conversa: quem decide é a equipe, e todos seguem.
- Quem escreve com dificuldade explica **falando**.

### E7 — Outro jeito: SOAP (10 min · slides 42 e 43)

1. **REST e SOAP (5 min · slide 42).** "Dá para saber o que o da direita faz sem abrir a carta?" Não. Se alguém fez a AT07, é essa pessoa quem conta.
2. **A carta (5 min · slide 43).** Ao vivo. Depois do time 1, peça o 99: volta **500**. "Pela Aula 15, de quem seria a vez?" No SOAP 1.1, todo erro é 500. É preciso abrir a carta. **Pare aqui**: o curso só pede para reconhecer.

### E8 — Fechamento (15 min · slides 44 a 48)

1. **O combinado (3 min · slide 44).** Três pessoas, três nomes para a mesma lista. Com um combinado, quem chega depois adivinha.
2. **A pesquisa (5 min · slide 45).** É a **última** chance de tirar dúvida: as três fichas são conferidas no começo da Aula 17. No máximo duas dúvidas em voz alta. **Não diga qual framework você prefere.**
3. **Onde estamos (1 min · slide 46).** "Ele fala JSON e XML?" pode virar um critério da pesquisa.
4. **Antes de sair (5 min · slide 47).** Semáforo, individual. As tabelas da AT03 ficam com as duplas: elas voltam na SA4. Janelas fechadas.
5. **Na próxima aula (1 min · slide 48).** "Quantas linhas de C\# para ligar um servidor?" Cada pessoa anota o palpite. Não responda.

---

## 6. Registro depois da aula

- **AT06:** marque R1 a R5 no registro (Critérios, seção 5). As que mais interessam são **R1** (sem ação no endereço) e **R3** (o que entra e o que sai).
- **Ficha da autonomia:** guarde. Quem não foi visto em nenhuma das quatro aulas é o primeiro da Aula 17.
- **Fechamento:** conte os vermelhos por frase. A Aula 17 começa pela que mais teve.
- **BE-NP2a:** quem marcou "falta mais de uma" precisa de um horário **antes** da Aula 17.
- **Tempos reais:** anote quanto durou montar as oito missões, os oito endereços da AT03 e a AT06. São os que mais podem variar.

---

## 7. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O Insomnia abre com o nome de outra pessoa | Há uma conta conectada no computador | Não use. Outro computador, ou o plano B. Avise a TI |
| *Couldn't connect to server* | A janela preta foi fechada | **Ctrl + F5** de novo. As fichas voltam ao começo |
| "Já existe um servidor ligado neste endereço" | O portal da Aula 15 está ligado | Fechar a outra janela preta |
| 404 no `DELETE` do jogador 4 | A ficha já foi apagada | Desligar e ligar a API |
| O item 8 volta em JSON | `Accept` desligado, ou escrito só `xml` | `application/xml`, com a caixinha ligada |
| 415 em todo `POST` | Em Body está *Plain Text* ou *No Body* | Trocar por **JSON** ou **XML** |
| "O XML tem um erro na linha 1" | O corpo é JSON, e o Body está em XML | Conferir a lista ao lado do Body |
| A API responde em XML sem ninguém pedir | O `Accept` da AT04 ficou ligado | Desligar a caixinha |
| A dupla não acha as fichas | Elas estão dentro do projeto | Pasta `Fichas`, no Gerenciador de Soluções |
| O projeto abre com muitos erros | Ele foi aberto de dentro do `.zip` | Extrair a pasta para `BE\Aula16` |

**Plano B, sem o Insomnia: o Postman.** As atividades são as mesmas. A etiqueta se escreve em **Headers**; o corpo, em **Body**, *raw*, com *XML* no lugar de *JSON*.

**Plano B, sem o Insomnia e sem o Postman: o arquivo de pedidos.** Copie `Plano_B/Pedidos_da_Aula_016.http` para a pasta do projeto, abra pelo Visual Studio e clique em *Enviar solicitação*. Ele traz os pedidos das AT04, AT05 e AT07. **Não traz as respostas da AT03**: ali, a dupla escreve cada pedido no próprio arquivo. O clique no Visual Studio **não** foi testado.

**Plano B, sem computadores.** A AT01, a AT02 e a AT06 são em papel e não mudam. A AT03 e a AT05 são feitas no projetor: a turma escreve, uma dupla por vez envia. **Sem internet:** nada muda. A API e o Insomnia sem conta funcionam no próprio computador.
