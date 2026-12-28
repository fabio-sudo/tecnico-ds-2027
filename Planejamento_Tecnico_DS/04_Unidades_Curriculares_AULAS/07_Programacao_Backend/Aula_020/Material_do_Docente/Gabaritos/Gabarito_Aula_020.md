
# Gabarito — Aula 20 (BE-A020) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As respostas são **reais**. Os projetos foram compilados e executados com o .NET SDK 10.0.100 em 28/12/2026 (`_fontes/codigo_be_a020.py`). Nos exemplos, a porta é 5080. **Na sala, cada projeto tem a sua.**
>
> Os projetos prontos estão em `Codigo/`: `AT03_ApiDoCampeonato`, `AT04_ApiDaOficina`, `AT06_ApiDaOficina_com_tornos` e `AT07_CompleteOController_resolvido`.

---

## 1. Abertura — Que pedido o supervisor faz? (slide 4)

**B:** `GET /api/equipamentos?tipo=Torno`.

| | Por que não |
|---|---|
| A · `GET /api/equipamentos/Torno` | Depois da barra vai o número de **uma** máquina. "Torno" é uma característica de várias |
| C · `GET /api/verTornos` | O endereço diz a coisa. A ação já está no `GET` |
| D · `POST /api/equipamentos/tornos` | `POST` cria. Ele só quer ver |

## 2. AT01 — O álbum de figurinhas

| A mensagem | Em português | O pedido | Código | O corpo |
|---|---|---|---|---|
| Tem a 3? | Tenho, é a Duda. **Uma** | `GET /api/jogadores/3` | 200 | A Duda, entre `{ }` |
| Tem a 8? | Não tenho. **Uma** | `GET /api/jogadores/8` | **404** | Um aviso: `Not Found` |
| Quais do Verde? | Duda e Léo. **Algumas** | `GET /api/jogadores?time=Verde` | 200 | Os dois, entre `[ ]` |
| Quais do Amarelo? | Nenhuma. **Algumas** | `GET /api/jogadores?time=Amarelo` | **200** | `[]`, a lista vazia |
| Tem a banana? | "Como assim?" | `GET /api/jogadores/banana` | 400 | Um aviso: o valor não vale |

**A regra:** uma e não achei, **404**. Algumas e não sobrou nenhuma, **200**, com **a lista vazia**.

**Por que "nenhuma" é uma resposta certa?** Porque a pergunta era "quais", e a lista foi olhada inteira. Aceite: "ele respondeu o que eu perguntei". A 8 é diferente: pediram para **ver** uma coisa que não está ali.

> **Alguém pôs 404 no Amarelo?** É o engano mais comum, e há APIs no mundo que fazem assim. No nosso combinado, da Aula 19, está escrito "200 e a lista, mesmo vazia". A tela que recebe `[]` mostra "nenhuma ordem aberta", sem tratar como erro.

## 3. AT02 — O quebra-cabeça do método

| Lugar | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Letra | **F** | **D** | **H** | **C** | **G** | **A** |

| Sobrou | Por que não serve |
|---|---|
| **B** · `[HttpGet("id")]` | Sem as chaves, só atende o endereço `/api/jogadores/id` |
| **E** · `return jogadores;` | Devolve todos, e aqui se quer um. Nem compila: a lista não cabe em `ActionResult<Jogador>` (`CS0029`) |
| **I** · `if (achado != null)` | É o contrário: daria 404 para quem **existe** |

**2. O caminho:**

| O pedido | `id` | `achado` | Lugares | Código |
|---|---|---|---|---|
| `/api/jogadores/3` | 3 | Duda | 1, 2, 3, 4, **6** | 200 |
| `/api/jogadores/8` | 8 | `null` | 1, 2, 3, 4, **5** | 404 |
| `/api/jogadores/1` | 1 | Bia | 1, 2, 3, 4, **6** | 200 |

Quem escreve "1, 2, 3, 4, 5, 6" para a 8 ainda não viu que o `return` acaba o método.

**3. O palpite, sem o `if`:** qualquer palpite vale. A resposta aparece na AT03: **204**, sem corpo.

<div style="break-before: page"></div>

## 4. AT03 — Os jogadores do campeonato

Os dois métodos, no fim da AT03. Em cima deles vai a lista de `Jogadores.txt`:

```csharp
[HttpGet]
public List<Jogador> Listar(string? time)
{
    if (time == null)
    {
        return jogadores;
    }

    return jogadores.Where(jogador => jogador.Time == time).ToList();
}

[HttpGet("{id}")]
public ActionResult<Jogador> Buscar(int id)
{
    Jogador? achado = jogadores.FirstOrDefault(jogador => jogador.Id == id);

    if (achado == null)
    {
        return NotFound();
    }

    return Ok(achado);
}
```

**2.** Id, Nome, Time, Posicao e Gols. **4.** A porta é a da Aula 19. Voltam **seis** jogadores.

**6.** Os quatro pedidos:

| O pedido | Código | O corpo |
|---|---|---|
| `/api/jogadores/3` | 200 | `{"id":3,"nome":"Duda","time":"Verde","posicao":"Fixo","gols":1}` |
| `/api/jogadores/99` | 404 | Um aviso, com `"title":"Not Found"` |
| `/api/jogadores/abc` | 400 | Um aviso: `The value 'abc' is not valid.` |
| `/api/jogador/3` | 404 | **Vazio** |

**7.** O 404 do **99**. Ele tem corpo: o método atendeu, procurou e respondeu `NotFound()`. No `/api/jogador/3`, ninguém atende o endereço.

<div style="break-before: page"></div>

**8.** **204**, sem corpo. **9.** Não. Para a tela, "deu certo". Ela mostra um espaço em branco. **10.** Sim.

> **A pergunta do intervalo:** quem descobriu foi quem pediu o 99. O programa compilou, e o 3 funcionava.

**11.** **Seis.** Não funcionou: o método não lia o filtro, e ninguém avisou.

**12.** `null` · `jogadores` · `Where` · `time`.

**13.** Todos com o código **200**:

| O pedido | Quantos |
|---|---|
| `/api/jogadores` | 6 |
| `/api/jogadores?time=Azul` | 2: Bia e Caio |
| `/api/jogadores?time=Amarelo` | 0: `[]` |
| `/api/jogadores?time=azul` | 0: `[]` |
| `/api/jogadores?tme=Azul` | 6 |

**14.** `azul`, com minúscula, é outro texto para o `==`: ninguém combina. `tme` não é o nome que o método espera: é como se não houvesse filtro, e volta tudo. **O 200 não garante que a resposta é a que você queria.**

**15 e 16.** O arquivo está em `Codigo/AT03_ApiDoCampeonato/ApiDoCampeonato.http`. Vale outra ordem e outros textos no `###`, se dizem o que se **espera**.

<div style="break-before: page"></div>

**Os erros mais comuns.** Todos foram provocados de propósito:

| O que aparece | O que houve | O que fazer |
|---|---|---|
| 404 **sem** corpo no 3 | `[HttpGet("id")]`, sem as chaves | `[HttpGet("{id}")]` |
| 404 **com** corpo em todo número | A etiqueta diz `{numero}`, e o método, `int id` | O mesmo nome nos dois |
| 404 no 3 e 204 no 99 | O `if` está ao contrário, com `!=` | `==` |
| 500, `Sequence contains no matching element` | `First` | `FirstOrDefault` |
| 500, `AmbiguousMatchException` | Dois métodos com `[HttpGet]` iguais | Um só, com o filtro dentro |
| 400 na lista, `The time field is required.` | `string time`, sem a interrogação | `string? time` |
| A lista sem filtro volta vazia | Faltou o `if (time == null)` | Escrever o `if` |
| 405 | O método no Postman é `POST` | Trocar para `GET` |
| `CS0103 ... "NotFound"` | Falta o `: ControllerBase` | Escrever na linha da classe |
| `CS0029` | O método devolve `Jogador`, e não `ActionResult<Jogador>` | Trocar o tipo |
| `CS0428` | `return NotFound;` | `NotFound()` |
| `CS0272` | `jogador.Id = id`, com um igual só | `==` |
| `CS0266` | Falta o `.ToList()`; ou `Where` no lugar do `FirstOrDefault` | Conferir qual dos dois |
| `CS0019`, comparando texto com número | `Buscar(string id)` | `int id` |
| `CS0101` e `CS0111`, juntos | A classe foi colada duas vezes | Apagar uma |
| Aviso `CS8600` | `Jogador achado`, sem a interrogação | `Jogador? achado`. Funciona, mas o aviso é bom |

**Também funciona:** `return achado;` no lugar de `return Ok(achado);`. O *framework* põe o 200. Na turma, use o `Ok`: os dois finais ficam com a mesma cara. E `[HttpGet("{id:int}")]`, que aparece em exemplos da internet: nele, `/abc` dá 404 sem corpo, e não 400.

<div style="break-before: page"></div>

## 5. AT04 — As ordens da oficina

**Parte A, 2.** `Aberta`, `EmAndamento` e `Concluida`. A interrogação avisa que a ordem **pode ainda não ter** técnico.

**4.** Na etiqueta, `{numero}`; no método, `int numero`; e na busca, `ordem.Numero == numero`.

Os dois métodos, no fim da Parte B:

```csharp
[HttpGet]
public List<OrdemDeServico> Listar(StatusDaOrdem? status)
{
    if (status == null)
    {
        return ordens;
    }

    return ordens.Where(ordem => ordem.Status == status).ToList();
}

[HttpGet("{numero}")]
public ActionResult<OrdemDeServico> Buscar(int numero)
{
    OrdemDeServico? achada = ordens.FirstOrDefault(ordem => ordem.Numero == numero);

    if (achada == null)
    {
        return NotFound();
    }

    return Ok(achada);
}
```

No fim da **Parte A**, o `Listar` ainda não tem filtro: é `public List<OrdemDeServico> Listar()` com `return ordens;`.

**5.** Todas: 200 e **8** ordens. A 12: 200, máquina **PRENSA-11**. A 99: 404.

```json
{"numero":12,"equipamento":"PRENSA-11","problema":"Grade de proteção solta","status":"EmAndamento","tecnico":"Davi Reis","concluidaEm":null}
```

<div style="break-before: page"></div>

**Parte B, 1.** Três: `OrdensController.cs`, `OrdemDeServico.cs` e `StatusDaOrdem.cs`. **2.** `StatusDaOrdem?`

**3.** Os três testes:

| O pedido | Código | Quantas |
|---|---|---|
| `?status=Aberta` | 200 | 4: 11, 13, 14 e 15 |
| `?status=Concluida` | 200 | 2: 8 e 9 |
| `?status=Banana` | 400 | Nenhuma lista: `The value 'Banana' is not valid.` |

**4.** **400.** O status é um `enum`: a API sabe quais são os três que existem. Time é um texto livre: o Amarelo pode aparecer amanhã.

> **A 14 e a 15 são iguais.** É de propósito: a 15 foi aberta por engano e é apagada na Aula 22.

**Parte C.** O `ApiDaOficina.http`, o `ROTAS.md` e o `QUADRO.md` prontos estão em `Codigo/AT04_ApiDaOficina`. Em **Sai**, na linha das abertas: "200 e a lista, mesmo vazia; 400 se o status não existe".

O que o Terminal mostra a quem enviou depois:

```text
 ! [rejected]        main -> main (fetch first)
```

**Parte D.** Os seis pedidos: 200, 200, 200, **404**, 200, **400**. Um 404 e um 400 são **o esperado**. "Não deu" só vale para o que não bate com o texto do `###`.

<div style="break-before: page"></div>

| O que aparece na AT04 | O que houve | O que fazer |
|---|---|---|
| `CS0246 ... "StatusDaOrdem"` | Só um arquivo foi copiado | Copiar os dois para `Modelos` |
| `CS0103` em `id` | Copiou da AT03 e trocou só um lugar | `numero` nos três |
| Todo número dá 404, com corpo | Trocou na busca e no método, e esqueceu a etiqueta | `[HttpGet("{numero}")]` |
| `CS0019` no filtro | `string? status`, comparado com o `enum` | `StatusDaOrdem? status` |
| O status sai como número: `"status":1` | Apagaram a linha do conversor em `StatusDaOrdem.cs` | Copiar o arquivo de novo |
| `?situacao=Aberta` traz as oito | O nome do filtro é outro | `?status=` |
| `git pull` recusado, por causa de mudança local | Sobrou algo sem *commit* da Aula 19 | `git add .`, *commit*, e o `pull` de novo |
| Conflito no `QUADRO.md` | As duas pessoas mexeram nele | Guia do Git; Aula 19 de Lógica. Fica a versão que diz a verdade |

## 6. AT05 — A outra dupla testa

| | O pedido | O combinado | O que se vê |
|---|---|---|---|
| 1 | `/api/ordens` | 200 | Oito ordens |
| 2 | `/api/ordens/12` | 200 | Uma ordem |
| 3 | `/api/ordens/99` | 404 | Com corpo |
| 4 | `/api/ordens/abc` | 400 | `The value 'abc' is not valid.` |
| 5 | `/api/ordens?status=Aberta` | 200 | Quatro |
| 6 | `/api/ordens?status=Concluida` | 200 | Duas |
| 7 | `/api/ordens?status=Banana` | 400 | `The value 'Banana' is not valid.` |
| 8 | `/api/ordem/12` | 404 | Sem corpo |

**A linha 4 não está na tabela de rotas.** Boa conversa: "o combinado não diz. O que faz sentido?". Aceite 400 ou 404 no palpite.

**A regra que ninguém pode quebrar:** sim, as duas concluídas (8 e 9) têm técnico e data. Hoje é porque os **dados** estão certos. Na Aula 22, quem garante é o código.

<div style="break-before: page"></div>

**Pedidos estranhos que testamos:**

| O pedido | O que volta |
|---|---|
| `/api/ordens/-1` | 404, com corpo: é um número, e não existe |
| `/api/ordens/12.5` | 400: não é um número inteiro |
| `/api/ordens/99999999999` | 400: não cabe num `int` |
| `/api/ordens/012` | 200 e a 12 |
| `/api/Ordens/12` | 200: maiúscula no caminho não faz diferença |
| `/api/ordens?status=` | 200 e todas: filtro vazio é como não ter filtro |
| `/api/ordens?status=1` | 200 e as em andamento: o `enum` também aceita o número |
| `/api/ordens?status=9` | 400 |
| `/api/ordens?status=aberta&status=Concluida` | 200 e as abertas: vale o primeiro |

A API aguenta todos: nenhum deu 500.

## 7. AT06 — Só os tornos

```csharp
[HttpGet]
public List<Equipamento> Listar(string? tipo)
{
    if (tipo == null)
    {
        return equipamentos;
    }

    return equipamentos.Where(equipamento => equipamento.Tipo == tipo).ToList();
}

[HttpGet("{id}")]
public ActionResult<Equipamento> Buscar(int id)
{
    Equipamento? achado = equipamentos.FirstOrDefault(equipamento => equipamento.Id == id);

    if (achado == null)
    {
        return NotFound();
    }

    return Ok(achado);
}
```

<div style="break-before: page"></div>

**1.** As linhas da `ROTAS.md`:

| Para... | Método e endereço | Entra | A API faz | Sai |
|---|---|---|---|---|
| ver só os tornos | `GET /api/equipamentos?tipo=Torno` | o tipo, no filtro | separa os desse tipo | 200 e a lista, mesmo vazia |
| ver a máquina 5 | `GET /api/equipamentos/5` | o número, no caminho | procura pelo número | 200 e a máquina; 404 se não existe |

**3.** Tornos: 200 e duas máquinas (5 e 6). `?tipo=Fresa`: 200 e `[]`. A 5: 200, `TORNO-01`. A 99: 404.

**Pensem.** O tipo é um texto: amanhã a oficina pode comprar uma fresa. O status é um `enum`: só três palavras.

> **As duas rotas são um extra da dupla.** Não estão nas oito da turma. Por isso a linha entra na `ROTAS.md` **antes** do código.

## 8. AT07 — Complete o controller

| | A certa | O que a outra faz |
|---|---|---|
| 1 | **2ª**: `[HttpGet("{id}")]` | Sem as chaves, `/api/jogadores/3` dá 404 sem corpo |
| 2 | **1ª**: `FirstOrDefault` | Com `First`, o 99 dá 500 |
| 3 | **2ª**: `return NotFound();` | Com `Ok()`, o 99 dá 200, sem corpo |
| 4 | **1ª**: `jogador.Time == time` | Com `!=`, voltam os **outros** times |

**Teste:** 200, 404, 404, 200 (Bia e Caio). Os itens 2 e 3 usam o mesmo pedido, e o código que volta mostra qual está errado: `First` dá 500; `Ok()` dá 200.

**Sem escolher uma linha**, aparecem erros `CS0103` (o nome `achado` não existe) ou `CS0161` (falta o `return`). É o aviso da folha.

**Agora sem linha pronta:** `Roxo` traz **1**, a Iara. O time que não existe dá **200**, com lista vazia.

**Completem:** `Buscar(int id)`, no método. Nada, ninguém; **404**. Pode não vir.

<div style="break-before: page"></div>

## 9. Fechamento

`GET /api/filmes/50`: **404**. `GET /api/filmes?genero=Terror`: **200**, com lista vazia.

| A pessoa escreveu | O que ela já sabe | O que falta |
|---|---|---|
| 404 nas duas | O que é "não achei" | Na lista, "nenhum" é resposta. Volte ao álbum |
| 200 nas duas | Que o pedido foi atendido | Sem o 404, a tela não sabe avisar |
| 400 na primeira | Que há um problema no pedido | 50 é um número. O pedido foi entendido, e o filme não existe |
| 204 na segunda | Que não há nada para mostrar | O corpo tem uma lista: `[]`. 204 é sem corpo |

## 10. Material Teórico — Confira o que você aprendeu

1. 404.
2. 200, com a lista vazia: `[]`.
3. Na primeira, pediram uma coisa que não existe. Na segunda, a pergunta "quais" foi respondida: nenhum.
4. Compila. O número não chega ao método, e todo pedido dá 404.
5. `null`.
6. 204, sem corpo. Parece que deu certo, e o 3 funciona.
7. Que o filtro pode não vir.
8. Não. O 404 do `NotFound()` tem corpo. Confira o endereço e a etiqueta.
9. A maiúscula: nos dados está `Azul`.
10. Status é um `enum`, com três palavras: a API sabe que `Banana` não existe. Time é um texto qualquer.
11. Para ver se a API sabe dizer que não achou. O 3 funciona mesmo quando falta o `if`.
12. A outra pessoa enviou antes. `git pull --no-edit` e, depois, `git push`.
