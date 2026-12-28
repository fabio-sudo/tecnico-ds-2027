# Aula 18 — Critérios e instrumentos de avaliação

**BE-A018 · BE-SA3 (Etapas 4 e 5) · Status de produção: Aprovado (v0.1, 28/12/2026)**

Fundamentos:

- pesquisa aplicada (MSEP p. 114-115) e estratégia desafiadora (MSEP p. 137);
- painel temático (MSEP p. 123); parecer como resultado esperado (MSEP p. 138);
- funções da avaliação: somativa, no fechamento da SA (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127), relatório (MSEP p. 127-128), prova prática (MSEP p. 128) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA3 (`../../Situacoes_de_Aprendizagem/BE-SA3.md`, seções 14 a 18).

> A avaliação desta aula é **somativa da SA3**, com o parecer e a prova prática, e tem **autoavaliação**, como está na linha BE-A018 do plano de ensino aprovado. A conversão de critérios em menção ou nota depende do Regimento da unidade (PEN-04). Por isso, aqui não há peso, nota mínima nem data.

## 1. Onde cada critério é visto

| Critério | Tipo | Capacidades | Evidência | Quem mostra | Seção |
|---|---|---|---|---|---|
| BE-SA3-CR01 | Dicotômico | BE-CT04, BE-CT06 | A folha da prova e o comprovante (AT04) | Cada pessoa | 3 |
| BE-SA3-CR02 | Dicotômico | BE-CT05 | A lista V1 a V6 da Aula 17. **Já registrado** | Cada pessoa | 6 |
| BE-SA3-CR03 | Dicotômico | BE-CT08 | O parecer (P1 a P4) e a defesa | A dupla escreve; cada pessoa explica | 4 |
| BE-SA3-CR04 | Dicotômico | BE-CT08, BE-CS04 | O parecer (P6 a P8) | A dupla | 4 |
| BE-SA3-CR05 | Gradual | BE-CS04 | Os fatos das Aulas 13 a 18 | Cada pessoa | 5 |

**Só treino, sem registro:** AT01, AT06, AT07 e o painel como fala. No painel, o que conta é a **explicação** da escolha, para o CR03.

## 2. O que cada capacidade pede

| Capacidade (PC p. 48 e 49) | O que se vê hoje |
|---|---|
| BE-CT04 — Identificar as características de programação back-end em ambiente web | Diz o que aconteceu dentro da API, e não só o que voltou |
| BE-CT05 — Preparar o ambiente necessário ao desenvolvimento back-end para a plataforma web | Visto na Aula 17. Hoje, só para quem ficou com V3 pendente |
| BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web | As três colunas da folha |
| BE-CT08 — Definir os *frameworks* a serem utilizados no desenvolvimento da aplicação web | Recomenda um, com razões que saem do caso |
| BE-CS04 — Demonstrar autonomia | Procura, escolhe e confere antes de pedir a resposta |

## 3. A prova prática (AT04 — BE-SA3-CR01)

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT04 e BE-CT06 (PC p. 48). |
| **Critério** | BE-SA3-CR01: "Envia à API pronta os pedidos solicitados e explica a entrada, o processamento, a saída e o código de status de cada um." |
| **Como será avaliado** | **Individual**, no computador, em 40 min. A pessoa escolhe a ferramenta: Postman, Insomnia ou `Pedidos.http`. Consulta os próprios materiais. Sem colega, sem internet e sem assistente de IA. |
| **Instrumento** | Prova prática (MSEP p. 128): cartões A a D, folha e comprovante. |
| **Evidência esperada** | O arquivo `Comprovante_` e a folha preenchida. |
| **Estratégia de feedback** | Coletivo, na correção (E6). Individual, por escrito, na Aula 19. |
| **Recuperação** | Seção 7, com os cartões E e F. |

**O critério tem duas metades, e as duas decidem:**

| | Atende quando... | Onde olhar |
|---|---|---|
| **Envia** | Os cinco pedidos chegaram certos: método, endereço e corpo. | No comprovante, ou no conferidor |
| **Explica** | Em cada linha, a pessoa diz o que entrou, o que a API **fez** e o que saiu, com o código. | Na folha. Se a linha está curta, pergunte |

A Parte B ajuda na conversa e **não decide sozinha**.

### O que conta como explicar

| Missão | Basta dizer, com qualquer palavra | Ainda não basta |
|---|---|---|
| 1. Filtrar | Procurou os de um esporte. Não mudou nada | "Mostrou a lista" |
| 2. Criar | Conferiu, deu um número e guardou | "Deu 201" (isso é a saída) |
| 3. Trocar um pedaço | Achou a ficha e trocou **só** a quantidade | "Atualizou" (o quê?) |
| 4. Apagar | Achou a ficha e tirou da lista | "Não voltou nada" (isso é a saída) |
| 5. A que não existe | Procurou e não achou. Não mudou nada | "Deu erro" (de quem?) |

### Casos de dúvida (propostas da v0.1, aprovadas em 28/12/2026)

- **Errou três vezes e acertou na quarta:** atende. Vale o que fica no fim.
- **Usou `PUT` com a ficha inteira na missão 3:** atende. O resto continuou igual.
- **Usou `PUT` só com a quantidade:** a API responde **400**, "Falta o nome". Deixe a pessoa ler e corrigir.
- **Usou `PUT` com o nome e a quantidade:** voltou 200, e a ficha perdeu o esporte e o armário. "Ainda não", até consertar. Pergunte: "a lista no navegador está como você queria?".
- **Escreveu `?esportes=Futsal`,** ou outro nome errado: volta 200 com **a lista toda**. Não filtrou. Pergunte: "quantas fichas voltaram?".
- **Escreveu `futsal` com letra minúscula:** atende. A API aceita.
- **Mandou `DELETE` na missão 5:** voltou 404, mas o pedido era para **ver**. Peça para refazer com `GET`.
- **Criou o material duas vezes:** atende. É um bom assunto: `POST` repetido cria de novo.
- **O código está certo, e a coluna "Faz" está vazia:** pergunte, em um minuto: "o que mudou lá dentro?". A resposta falada vale igual.
- **Um valor saiu errado** (quantidade 1 em vez de 10): mostre o cartão. Se ainda há tempo, a pessoa corrige com `PATCH`. O conferidor marca "-": abra o comprovante.
- **Você precisou dizer o método ou o endereço:** anote a missão. A pessoa refaz **só ela**, com o cartão E ou F.
- **O computador travou:** devolva o tempo. Isso não é ajuda.
- **O comprovante sumiu:** a janela preta mostra os pedidos. Sem os dois, peça dois pedidos à sua escolha, na sua frente.

> **O comprovante é um registro, e não um cadeado.** É um arquivo de texto, e dá para mudar. Quem confirma a autoria é você, circulando pela sala.

### O conferidor (`Conferir_Comprovantes.ps1`)

Lê todos os comprovantes de uma pasta e mostra, em segundos, quais missões chegaram certas. Não envia nada, não muda nenhum arquivo e **não decide o critério**: não lê a explicação. O uso está no Guia do Docente, seção 4.

## 4. O parecer (AT02 e AT03 — BE-SA3-CR03 e CR04)

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT08 (PC p. 48) e BE-CS04 (PC p. 49). |
| **Critérios** | BE-SA3-CR03: "O parecer compara três frameworks em pelo menos quatro critérios e recomenda um deles com argumentos ligados ao contexto da empresa." BE-SA3-CR04: "Toda afirmação do parecer tem fonte identificada, com preferência para a documentação oficial." |
| **Como será avaliado** | Em dupla, por escrito, em 40 min, mais 5 min de parte individual. A dupla defende no painel. |
| **Instrumento** | Relatório: parecer técnico (MSEP p. 127-128), com a lista P1 a P8 (escala de cotejo, MSEP p. 129-133). |
| **Evidência esperada** | O parecer de uma a duas páginas, com as fontes. |
| **Estratégia de feedback** | Antes de entregar: a outra dupla confere, e a sua dupla corrige. Individual, por escrito, na Aula 19. |
| **Recuperação** | Seção 7. |

| Item | Atende quando... | Critério |
|---|---|---|
| **P1** | Há três *frameworks* lado a lado. | **CR03** |
| **P2** | Há quatro critérios ou mais, os mesmos para os três. | **CR03** |
| **P3** | A recomendação tem **um** nome. | **CR03** |
| **P4** | Pelo menos duas razões completas citam um fato da Horizonte. | **CR03** |
| P5 | Cada pessoa escreveu quando recomendaria outro. | Ajuda na conversa |
| **P6** | Todo dado tem o número da fonte, ou está como "não informado nas páginas que li". | **CR04** |
| **P7** | A lista diz quem fez, a página, o endereço e o dia. As páginas são de quem faz o *framework*. | **CR04** |
| **P8** | Números e datas são os da página, no dia da leitura. | **CR04** |

**BE-SA3-CR03 é "sim" para a pessoa** com P1 a P4 no parecer **e** uma explicação dela. Serve qualquer uma destas: a fala no painel, a parte 5 que ela escreveu ou uma conversa de um minuto.

**BE-SA3-CR04 é "sim" para a dupla** com P6 a P8.

A parte 5 vem do desafio da SA3 ("diga também em que situação você recomendaria outro"). Ela não está no texto do critério: sozinha, não derruba ninguém.

### Casos de dúvida (propostas da v0.1, aprovadas em 28/12/2026)

- **Recomendou outro *framework*:** pode atender. A SA3 diz isso. Olhe as razões, e não o nome.
- **As duas razões usam o mesmo fato da Horizonte:** atende, se são duas razões diferentes.
- **"A equipe programa em C\#" está sem número:** certo. A fonte é o caso, e não uma página.
- **"Não informado" em mais de um espaço:** atende o CR04. No CR03, a razão tem de usar um dado que existe.
- **Quatro critérios, e um só vale para um *framework*** ("tem LINQ"): não é o mesmo critério para os três. Peça outro.
- **Um dado sem número, e a fonte está na lista:** mostre e deixe escrever o número na hora. É "ainda não" se a dupla **não sabe** de onde veio.
- **Um dado veio de um blog identificado:** o critério diz "com **preferência**". Se é um só, e a página oficial não informa, atende. Se a página oficial informa, peça a troca.
- **A fonte é "Google" ou um assistente de IA:** "ainda não". Pergunte: "quem **faz** esse *framework* diz isso onde?".
- **A data é diferente do gabarito:** abra a página. A da dupla pode ser a nova.
- **Uma pessoa escreveu tudo:** o parecer vale para as duas no CR04. No CR03, cada uma tem de explicar.
- **Só uma pessoa falou no painel:** converse um minuto com a outra. Não gostar de falar em público não é "ainda não".
- **Português com erros:** aponte e não tire o critério. Se a frase não se entende, pergunte.
- **Mais de duas páginas:** aceite hoje. Peça que mostrem as duas razões mais fortes.
- **Só uma pessoa da dupla veio:** faz as partes 1 a 4 e 6, e a sua parte 5. Quem faltou escreve a parte 5 e explica a escolha em outra data (PEN-04).
- **Usou os dados do Plano B:** o CR03 pode atender. No CR04, peça que abra **uma** das páginas e confira um dado. Anote na ficha da autonomia.

## 5. Autonomia: a rubrica (BE-SA3-CR05)

**BE-CS04 — Demonstrar autonomia** (PC p. 49), capacidade socioemocional da SA3. O critério: "Autonomia: busca, seleciona e confere as informações antes de pedir a resposta (rubrica de 4 níveis)."

| Nível | Descrição observável |
|---|---|
| 4 — Plenamente desenvolvida | Busca, seleciona e confere **por conta própria**. Sabe dizer onde achou e por que confiou. Ajuda alguém a **procurar**, sem dar a resposta. |
| 3 — Desenvolvida | Busca no material e lê a mensagem antes de perguntar. A pergunta é precisa: conta o que já tentou. Pode precisar de um lembrete para conferir. |
| 2 — Em desenvolvimento | Procura quando o docente indica **onde**. Fica com a primeira resposta que aparece, sem conferir. |
| 1 — Não desenvolvida | Espera a resposta pronta, mesmo com a indicação de onde procurar. |

**De onde vem o nível:** junte as fontes, nesta ordem de força.

| Fonte | O que ela mostra |
|---|---|
| As fichas de observação das Aulas 13 a 17 | Cinco aulas de fatos. **Pesam mais** do que hoje |
| As fichas da BE-NP2a e o parecer | De onde vieram os dados; o que a pessoa fez quando não achou |
| A prova de hoje | O que faz com um 400: lê, muda uma coisa e tenta? Ou chama? |
| A autoavaliação | Como a pessoa se vê. **Nunca decide sozinha** |

**Cuidados:**

- **Perguntar não é nível 1.** "Mandei o `PATCH`, deu 400, e a mensagem fala de um campo. Qual?" é nível 3.
- **Acertar tudo não é nível 4.** Quem já sabia não precisou procurar. Olhe um momento em que ela **não** sabia.
- **Ficar quieto e travado** não é autonomia. Chegue perto e pergunte.
- **O nível é da pessoa,** e não da dupla.
- **Sem fatos anotados, não invente um nível.** Deixe em branco, observe na Aula 19 e registre depois.
- **Adequação:** para quem precisa de mediação constante, combine **antes** o que será observado, com a equipe pedagógica (PEN-07).

**Como anotar hoje:** "leu a mensagem do 400, achou a vírgula e mandou de novo" ajuda. "É independente" não ajuda.

## 6. O BE-SA3-CR02, que veio da Aula 17

| Situação | O que fazer hoje |
|---|---|
| "Sim" na Aula 17 | Nada. Já está registrado |
| Faltou só o **V3** (não deu tempo de ver rodar) | No começo da aula: a pessoa liga o próprio projeto e atualiza a página. Um minuto |
| "Ainda não", com recuperação combinada | Parte 2 da `Recuperacao_SA3`, na AT05 ou no horário combinado, **antes** de começar o projeto da SA4 |

## 7. Recuperação

A BE-SA3, seção 18, prevê: "Contínua: conferência da ficha de coleta antes da análise. Paralela: refazer a exploração da API com outro conjunto de pedidos e reescrever a parte do parecer que não atingiu o critério (MSEP p. 157)."

| Critério aberto | O que a pessoa faz | O que ela recebe | Tempo |
|---|---|---|---|
| CR01, errou pedidos | As missões que faltaram, com outro cartão | Parte 1, cartão E ou F, folha em branco | 10 a 25 min |
| CR01, só a explicação | Conta em voz alta, com o próprio comprovante na mão | Parte 1, terceira opção | 3 min |
| CR02 | O verbo que faltou, na loja de jogos | Parte 2 | 5 a 25 min |
| CR03, o parecer | Reescreve a comparação ou as razões | Parte 3 e o próprio parecer | 15 min |
| CR03, só a explicação | Responde ao caso novo (Linux e Java) | Parte 3, terceira opção | 5 min |
| CR04 | Acha a fonte de cada dado marcado | Parte 4 e internet | 15 min |
| CR05 nos níveis 1 ou 2 | Um caso, um combinado e três aulas de observação | Parte 5 | Começa hoje |

- **A folha é a `Recuperacao_SA3`.** Entregue **só a parte** da pessoa, em mãos, sem dizer em voz alta.
- **O critério é o mesmo;** só o cartão ou o tema muda. O resultado novo substitui o "ainda não", com a data anotada.
- **Quem você descobre só depois da aula,** ao ler as folhas: a parte dele vai junto com a devolutiva, na Aula 19.
- **O CR05 não se recupera em um dia.** O nível novo vem das Aulas 19 a 21, com fatos.
- **Prazo:** o material não define (PEN-04). Combine o CR02 para antes do projeto da SA4.
- **Um terço ou mais da turma com o CR01 aberto?** O problema é da aula. A E6 vira uma correção mais longa, com o cartão E feito **junto**, e a AT06 fica para depois.

## 8. Registro da SA3

Preencha **por pessoa**: **S** (sim), **N** (ainda não) ou em branco (ainda não vi) nos quatro primeiros; o nível (1 a 4) no último. Sem dados de alunos neste material: os nomes são preenchidos na escola.

| Aluno | Cartão | M1 a M5 chegaram? | Explicou? | CR01 | CR02 (Aula 17) | P1 a P4 | Explicou a escolha? | CR03 | P6 a P8: CR04 | CR05 (nível) |
|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | |
| | | | | | | | | | | |
| | | | | | | | | | | |
| | | | | | | | | | | |

**Fatos que sustentam o nível da autonomia:**

| Aluno | Aula | Fato anotado (o que fez ou disse) |
|---|---|---|
| | | |
| | | |
| | | |

**No painel (AT03), por dupla:**

| Dupla | Recomendou | Citou a fonte? | Disse o "por isso"? | Quem ainda não explicou |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

**Recuperação:**

| Aluno | Critério | Parte feita | A explicação, nas palavras dele | Agora atende? | O que ficou combinado |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |

## 9. Autoavaliação e semáforo (E7)

**`Autoavaliacao_SA3`** (MSEP p. 129): individual, 8 min, **sem nota**, só o docente lê. A pessoa marca sete habilidades, escolhe o nível de autonomia que mais parece com ela e conta uma vez em que procurou e achou.

| Você lê | O que fazer |
|---|---|
| Marcou um nível **acima** do que você viu | Peça o exemplo: "me conta essa vez". Pode ser que você não tenha visto |
| Marcou **abaixo** do que você viu | Conte um fato que você anotou. Muita gente não percebe o que já faz |
| "Há algo que prefiro contar pessoalmente": sim | Converse em particular, ainda nesta semana |

**O semáforo** do caderno, 3 min, diz por onde começar a Aula 19:

| Frase com mais vermelhos | A pergunta de 2 minutos na Aula 19 | O que se espera ouvir |
|---|---|---|
| 1. A razão completa | "'O Django tem um guia para Windows.' O que falta?" | A fonte e o "por isso" |
| 2. Método e endereço | "A ordem 12 ficou pronta. Que pedido conclui essa ordem?" | `PATCH /ordens/12`, com a nova situação no corpo |
| 3. O que a API fez | "Voltou 204. O que aconteceu lá dentro?" | Achou a ficha e tirou da lista |
| 4. Criar o projeto | "Que modelo você escolhe? O que desmarca?" | ASP.NET Core Vazio; o HTTPS |

## 10. Exemplos de devolutiva

A folha é a `Devolutiva_Individual_SA3`, entregue na Aula 19.

| Situação | O que eu vi | O próximo passo |
|---|---|---|
| Cinco pedidos certos, "Faz" igual a "Sai" | "Os seus cinco pedidos chegaram certos." | "Na missão 2, escreva o que mudou **na lista** antes de a resposta voltar." |
| Pedidos certos na sexta tentativa | "Você leu a mensagem e mudou uma coisa por vez." | "Antes de mandar, confira o cartão: método, endereço, corpo." |
| Parecer com "é o mais usado" | "A sua tabela tem as fontes." | "Na razão 2, troque a opinião por um dado da tabela e termine com a Horizonte." |
| Recomendou Django, com boas razões | "A sua razão sobre o suporte se sustenta sozinha." | "Diga também o custo: a equipe teria de aprender Python." |
| Não achou o dado do Spring Boot | "Você escreveu 'não informado' e o número das páginas. É assim que se faz." | "Que outra página de quem faz o Spring poderia ter isso?" |
| Autonomia no nível 2 | "Quando eu disse a seção, você achou sozinho." | "Na Aula 19, abra o caderno **antes** de me chamar e me conte o que tentou." |
