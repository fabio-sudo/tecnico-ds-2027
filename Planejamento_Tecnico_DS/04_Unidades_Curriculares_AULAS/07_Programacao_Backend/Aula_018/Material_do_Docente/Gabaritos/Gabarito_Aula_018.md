# Gabarito — Aula 18 (BE-A018) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As respostas da API são **reais**: os seis cartões foram feitos do começo ao fim, com o .NET SDK 10.0.100, em 27/12/2026 (`_fontes/codigo_be_a018.py`). Os dados dos *frameworks* foram lidos nas páginas oficiais no mesmo dia.
>
> Nesta pasta: `Parecer_de_Exemplo.docx` (e PDF) e, em `Codigo/`, os pedidos dos seis cartões e o projeto da AT06.

---

## 1. AT01 — O parecer da chuteira

**1. O modelo** (razão 1):

| Fato | Fonte | Por isso |
|---|---|---|
| É feita para quadra de piso liso | [1], catálogo, p. 4 | O time só treina em quadra, por isso o solado combina com o piso |

**2. Os três defeitos:**

| | Onde está | O que está errado | A regra |
|---|---|---|---|
| 1 | Tabela, preço da Quadra Max | Está R$ 150. O catálogo diz **R$ 170** (p. 7) | O fato não confere com a fonte |
| 2 | Razão 2 | "É a melhor. Todo mundo está usando" | É opinião: faltam os três pedaços |
| 3 | Razão 3 | "Garantia de 6 meses [3]" | Falta o **por isso** |

**3. Consertos possíveis.** Aceite outros, com os três pedaços:

- Razão 2: "Ela custa R$ 170 [2]. O time pode gastar até R$ 180, por isso ela cabe no dinheiro."
- Razão 3: "A garantia é de 6 meses [3], o dobro da Campo Pro. O time treina três vezes por semana, por isso, se ela abrir no primeiro semestre, a troca é de graça."

**4.** Não mudou. Vale consertar porque quem acha **um** número errado deixa de confiar nos outros.

| O que aparece | Pergunte |
|---|---|
| "A Society Flex é mais barata, então ganha" | "Onde o time treina?" |
| Acharam um quarto defeito: "6 meses não dura o ano todo" | Ótima leitura! Não é um erro do parecer: é um dado **contra**, que ele devia contar |
| Só acharam dois | "Quantos números da tabela vocês conferiram no catálogo?" |

## 2. AT02 — O parecer da Horizonte

**Não há uma resposta só.** O `Parecer_de_Exemplo` recomenda o ASP.NET Core, com o Django e o Laravel na comparação. Ele tem 2 páginas, 5 critérios e 7 fontes. **Não mostre antes da entrega.**

**Para conferir os dados** (lidos em 27/12/2026; detalhes no Gabarito da Aula 14, seção 9):

| | ASP.NET Core | Django | Laravel | Spring Boot | Rails |
|---|---|---|---|---|---|
| Linguagem | C\# | Python | PHP | Java | Ruby |
| Suporte | .NET 10: até 14/11/2028 | 5.2 LTS: até abril de 2028 | 13: segurança até 17/03/2028 | Pelo menos 13 meses por versão; sem datas na página | 8.1: segurança até 10/10/2027 |
| Windows | Sim | Tem guia oficial | Tem os passos | **Não informado** nas páginas lidas | O guia recomenda o WSL |
| API em JSON | *Minimal APIs* | `JsonResponse` | Tem uma seção para isso | Confira no dia | Modo `--api` |
| Completo ou enxuto | Começa pequeno e soma | Completo | Completo | Começa pequeno e soma | Completo |

> **Em agosto de 2027 isto muda.** Abra as páginas de novo antes da aula. A ficha da dupla pode estar **mais certa** do que esta tabela.

### Quatro pareceres, para afinar o olho

| A recomendação diz... | CR03 | Por quê |
|---|---|---|
| (a) "Recomendamos o ASP.NET Core, porque é moderno, rápido e o melhor do mercado." | Ainda não | Nenhum fato. Mesmo com uma boa tabela, P4 falta |
| (b) "Recomendamos o ASP.NET Core. A linguagem é C\# [1]. O suporte vai até 14/11/2028 [2]." | Ainda não, por pouco | Dois fatos certos, sem o "por isso". Pergunte "e daí?" e deixe completar |
| (c) "Recomendamos o Django. O 5.2 LTS recebe correções até abril de 2028, e a próxima LTS, prevista para abril de 2027, vai até abril de 2030 [3]. O sistema precisa durar, por isso a empresa fica coberta por mais tempo do que com o .NET 10 [2]. Ele tem um guia para Windows [4], por isso a equipe consegue instalar nos computadores que já usa. O custo: a equipe teria de aprender Python." | **Atende** | Duas razões completas, e o dado contra aparece. É um parecer muito bom |
| (d) Compara ASP.NET Core e Laravel, com cinco critérios e ótimas razões | Ainda não | O critério pede **três** (P1). Falta uma coluna |

No (c), um bom comentário: guia de instalação não é a mesma coisa que suporte num **servidor** Windows. Quem escrever isso percebeu mais do que o gabarito.

**A parte 5, por pessoa.** Boas situações: a equipe programa em outra linguagem; já existe outro sistema na empresa; os servidores são outros; o sistema vai durar pouco. Fraca: "se eu gostasse mais de Python".

## 3. O que perguntar, sem dar a resposta

| Você lê ou ouve | Pergunte |
|---|---|
| Uma razão só com o fato | "E daí? O que isso muda na Horizonte?" |
| Um dado sem número | "Em que página está?" |
| "Não achamos o suporte do Spring" | "Em quantas páginas procuraram? Escrevam isso" |
| "Podemos recomendar dois?" | "A empresa vai usar um. Qual?" |
| "Qual o senhor (ou a senhora) escolheria?" | "O parecer é de vocês. Que linha da tabela mais pesa?" |
| "Vou recomendar o da aula, para garantir" | "Garantir com o nome ou com as razões?" |

## 4. AT03 — "E se..."

| E se... | O que se espera ouvir |
|---|---|
| a equipe programasse em **Python** | A razão mais forte (a linguagem) passa para o Django |
| os servidores fossem **Linux** | O nome pode continuar: o ASP.NET Core também funciona em Linux [1]. A **razão** do Windows sai |
| o sistema fosse usado só por **seis meses** | O suporte deixa de pesar. A linguagem que a equipe sabe decide quase sozinha |
| já houvesse um sistema em **Java** | O Spring Boot entra na conversa. Depende de quem cuida dele: a equipe da Horizonte sabe C\# |
| só **uma tela** usasse os dados | A API pesa menos. Um *framework* que já entrega as páginas ganha pontos |
| fosse **só uma página**, com telefone | Talvez nenhum *framework*. Um arquivo HTML basta |

Vale outra resposta, se ela disser **o que mudou** e **por isso**.

## 5. AT04 — A prova de HTTP

Todos os endereços começam com `http://localhost:5080/api/materiais`.

| Cartão | 1. Filtrar | 2. Criar | 3. Trocar a quantidade | 4. Apagar | 5. A que não existe |
|---|---|---|---|---|---|
| **A** | `?esporte=Futsal`: fichas 1, 2 e 6 | Colete verde, Futsal, armário 1, 10 | ficha 3: 4 | ficha 7, relógio de xadrez | ficha 40 |
| **B** | `?esporte=Xadrez`: fichas 4 e 7 | Bola mirim, Handebol, armário 2, 5 | ficha 6: 18 | ficha 9, placar de mesa | ficha 50 |
| **C** | `?esporte=Handebol`: fichas 5 e 8 | Livro de xadrez, Xadrez, armário 4, 6 | ficha 2: 11 | ficha 4, tabuleiro de xadrez | ficha 60 |
| **D** | `?esporte=Basquete`: fichas 3 e 9 | Apito, Futsal, armário 3, 4 | ficha 4: 9 | ficha 8, rede do gol | ficha 70 |
| **E** (recuperação) | `?esporte=Futsal`: fichas 1, 2 e 6 | Bolsa de bolas, Basquete, armário 2, 3 | ficha 5: 3 | ficha 6, cone de treino | ficha 80 |
| **F** (recuperação) | `?esporte=Xadrez`: fichas 4 e 7 | Joelheira, Handebol, armário 3, 8 | ficha 1: 7 | ficha 3, bola de basquete | ficha 90 |

**A folha, no cartão A.** Aceite outras palavras:

| | Entra | Faz | Sai |
|---|---|---|---|
| 1 | `GET /api/materiais?esporte=Futsal`<br>Sem corpo | Procurou os materiais de futsal. Não mudou nada | **200**<br>Uma lista com 3 fichas |
| 2 | `POST /api/materiais`<br>A ficha inteira, em JSON | Conferiu o nome, deu o número 10 e guardou na lista | **201**<br>A ficha nova, com o `id` 10 |
| 3 | `PATCH /api/materiais/3`<br>`{ "quantidade": 4 }` | Achou a ficha 3 e trocou só a quantidade | **200**<br>A ficha 3 inteira |
| 4 | `DELETE /api/materiais/7`<br>Sem corpo | Achou a ficha 7 e tirou da lista | **204**<br>Nada no corpo |
| 5 | `GET /api/materiais/40`<br>Sem corpo | Procurou a ficha 40 e não achou. Não mudou nada | **404**<br>Um aviso |

A missão 2, no cartão A, devolve:

```json
{
  "id": 10,
  "nome": "Colete verde",
  "esporte": "Futsal",
  "armario": 1,
  "quantidade": 10
}
```

A missão 5:

```json
{
  "erro": "Não temos a ficha 40."
}
```

**Parte B.**

1. De **quem pediu**. O código começa com 4. (O servidor fez o trabalho dele: procurou e avisou.)
2. O `/api/materiais`. Ele devolve **dados**, para outro programa usar. A página é para uma pessoa ver.
3. Um **pedido** e uma **resposta**.

### As mensagens que a turma vai ver

O servidor diz o que há de errado, sem dizer a resposta. Nenhum destes erros muda a lista.

| O que a pessoa fez | Código | A mensagem |
|---|---|---|
| `GET /api/materiais/Futsal` | 404 | "Não temos o endereço /api/materiais/Futsal." |
| `GET /api/material` | 404 | "Não temos o endereço /api/material." |
| Mandou como **Text**, e não como JSON | 415 | "O corpo não chegou como JSON. Confira o tipo do corpo: tem de ser JSON." |
| `POST` sem corpo | 400 | "O pedido chegou sem corpo. Escolha o tipo JSON e escreva a ficha." |
| Faltou o nome | 400 | "Falta o nome. Sem nome, não há ficha." |
| `"quantidade": "sete"` | 400 | "O valor do campo quantidade não serve..." |
| Faltou uma vírgula | 400 | "O JSON do corpo tem um erro perto da linha 3. Confira chaves, aspas e vírgulas." |
| `PATCH` com um campo que não existe | 400 | "O corpo não tem nenhum campo da ficha: nome, esporte, armario ou quantidade." |
| `POST` em `/api/materiais/1` | 405 | "Este endereço não aceita POST. Ele aceita: DELETE, GET, PATCH, PUT." |
| `DELETE` na lista toda | 405 | "Este endereço não aceita DELETE. Ele aceita: GET, POST." |

**Dois erros que não avisam.** Os dois voltam **200**. Por isso o último passo é conferir no navegador:

- **O nome do filtro errado** (`?esportes=Futsal`): volta a lista **toda**, com 9 fichas.
- **O `PUT` pela metade**, com nome e quantidade: a ficha perde o esporte e o armário.

```json
{
  "id": 2,
  "nome": "Colete azul",
  "esporte": "",
  "armario": 0,
  "quantidade": 11
}
```

### O comprovante

O arquivo de quem fez o cartão A sem errar. O último pedido é a conferência da lista:

```text
PROVA DE HTTP: A SALA DE ESPORTES
Nome: Nina Souza
Cartão: A
Ligou em 27/12/2026 20:16
20:16:36  200  GET /api/materiais/1
20:16:36  200  GET /api/materiais?esporte=Futsal
20:16:36  201  POST /api/materiais
               corpo: {"nome": "Colete verde", "esporte": "Futsal", "armario": 1, "quantidade": 10}
20:16:36  200  PATCH /api/materiais/3
               corpo: {"quantidade": 4}
20:16:36  204  DELETE /api/materiais/7
20:16:36  404  GET /api/materiais/40
20:16:36  200  GET /api/materiais
```

## 6. AT05 — Recuperação

**Parte 1.** Cartões E e F, na tabela da seção 5. O critério é o mesmo.

**Parte 2.** O projeto `MinhaLojaDeJogos`, testado em 27/12/2026:

```csharp
using Humanizer;

var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

List<string> jogos = new List<string> { "Pista Zero", "Gol de Rua", "Caverna de Cristal" };

app.MapGet("/", () => "Bem-vindo à loja.");
app.MapGet("/jogos", () => jogos);
app.MapGet("/estoque", () => $"Restam {4.ToWords()} cópias.");

app.Run();
```

O pacote fica anotado no `.csproj`. O `/estoque` mostra `Restam quatro cópias.`

**Parte 3, "Linux e Java".** Dois fatos do caso mudaram. O Windows deixa de ser uma razão, e o ASP.NET Core também funciona em Linux. A linguagem pesa contra ele: a equipe nova sabe Java. Por isso, o Spring Boot ganha a razão mais forte. Vale manter o ASP.NET Core, se a pessoa disser o custo: a equipe teria de aprender C\#.

**Parte 4.** 1: a página de *download* do Django, porque é de **quem faz** o Django, e foi lida hoje. O vídeo de 2024 pode estar velho. O assistente pode errar e não mostra de onde tirou.

**Parte 5.** 1: procurar na página de quem faz o *framework*, ou no próprio caderno. 2: conferir. "Eu acho" é uma pista, e não uma fonte. 3: resposta pessoal. O combinado é observado nas Aulas 19 a 21.

## 7. AT06 — Por dentro do servidor

**1.**

| Missão | A linha começa com |
|---|---|
| 1 | `app.MapGet("/api/materiais"` |
| 2 | `app.MapPost("/api/materiais"` |
| 3 | `app.MapPatch("/api/materiais/{id:int}"`, ou `MapPut`, se a pessoa usou `PUT` |
| 4 | `app.MapDelete("/api/materiais/{id:int}"` |

**2.** Lança um erro: `throw new ErroDoPedido(404, ...)`. Outra parte do servidor transforma esse erro em resposta.

**3.**

```csharp
app.MapGet("/api/total", () => cadastro.Listar(null, null).Sum(material => material.Quantidade));
```

**4.** **61.** Se a pessoa apagar os cones (ficha 6), vira 41.

**5.** Sim, foi anotado. Não, ela não escreveu nada para isso. A linha é `app.Use(comprovante.Anotar);`. Todo pedido passa por ela antes de chegar ao endereço. O assunto volta na SA4.

**6.** Resposta pessoal. **Guarde as linhas escolhidas:** são bons exemplos para as Aulas 19 a 23.

O projeto pronto: `Codigo/AT06_SalaDeEsportes_com_total`.

## 8. AT07 — Apoio

**Aquecimento:**

| A frase | Fato | Fonte | Por isso |
|---|---|---|---|
| "O Rails é o mais bonito." | Não | Não | Não |
| "O Django tem um guia de instalação no Windows [4]." | Sim | Sim | **Não** |
| "A equipe já programa em C\#, por isso não precisa aprender outra linguagem." | Sim | É o próprio caso | Sim |

Na terceira, falta o fato do *framework*: "a linguagem do ASP.NET Core é C\# [1]".

**O parecer** é avaliado com a mesma lista, P1 a P8. Usar os começos de frase não diminui nada.

## 9. Material Teórico, seção 12

1. Fato, fonte e por isso.
2. Quanto é "muito"? Falta um número, a fonte e o "por isso".
3. "A Horizonte precisa de suporte por vários anos. Por isso, dá para planejar com calma a próxima troca." Aceite outras.
4. Com critérios diferentes, não há comparação: cada um parece bom no que foi olhado.
5. "Não informado nas páginas que li", com o número das duas.
6. Mostra a razão da escolha e até onde ela vale.
7. É o que começa com pouca coisa pronta. Vantagem: dá para escolher cada peça. Custo: é preciso juntar e manter as peças.
8. Procurar na página de quem faz o *framework*.
9. Entra: o método, o endereço da ficha 2 e o corpo com os gols. Faz: acha a ficha 2 e troca só os gols. Sai: 200 e a ficha inteira.
10. O `PATCH` troca um pedaço. O `PUT` troca a ficha inteira.
11. Não. É o 204: deu certo, e não há nada para mostrar.
12. De quem pediu.
13. A API: ela devolve dados, para outro programa.

## 10. Fechamento

As perguntas para abrir a Aula 19 estão nos Critérios, seção 9.
