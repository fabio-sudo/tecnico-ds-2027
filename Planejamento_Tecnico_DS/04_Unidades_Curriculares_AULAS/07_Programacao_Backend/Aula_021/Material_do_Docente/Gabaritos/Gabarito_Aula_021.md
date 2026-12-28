
# Gabarito — Aula 21 (BE-A021) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As respostas são **reais**. Os projetos foram compilados e executados com o .NET SDK 10.0.100 em 28/12/2026 (`_fontes/codigo_be_a021.py`). Nos exemplos, a porta é 5080. **Na sala, cada projeto tem a sua.**
>
> Os projetos prontos estão em `Codigo/`: `AT03_ApiDoCampeonato`, `AT04_ApiDaOficina`, `AT06_ApiDaOficina_com_cadastro` e `AT07_CompleteOPost_resolvido`.

---

## 1. Abertura — Vinte filmes, nenhum de terror (slide 4)

**404 e 200.** O filme 50 é um só, e não existe. "Os de terror" é um filtro: a pergunta foi respondida, com a lista vazia.

## 2. AT01 — A tela do personagem

**1.** A pessoa escreve **nome** e **classe**. O jogo decide **número**, **nível**, **moedas** e **data**.

| O dado | Por quê, com as palavras da turma |
|---|---|
| Nome e classe | Só a pessoa sabe o que quer |
| Número do personagem | Não pode repetir. Quem sabe qual é o próximo é o jogo |
| Nível e moedas | Todo mundo começa igual. Senão, cada um escolhia o 99 |
| Criado em | O jogo olha o relógio dele |

**2. Os três formulários:**

| | Cria? | O que responde ou guarda |
|---|---|---|
| A | Sim | Diz o número. O Bento nasce no nível 1 |
| B | Não | "Escreva um nome". Nada é guardado |
| C | Sim | O Zeca nasce no nível **1**. O 99 não tem lugar no formulário |

> **"Eu recusaria o C."** Também é uma escolha válida, e há sistemas assim. A nossa API **ignora** o que veio a mais. O importante é não obedecer.

**3. A ordem de serviço:**

| O dado | Quem | Começa com |
|---|---|---|
| número | A API | O próximo: 16 |
| equipamento | O operador | O que ele escreveu |
| problema | O operador | O que ele escreveu |
| status | A API | `Aberta` |
| técnico | A API | Nada: `null` |
| concluída em | A API | Nada: `null` |

O formulário precisa de **2** campos: equipamento e problema. Com o status no formulário, alguém abre a ordem já **Concluida**: ela some da lista das abertas, e ninguém conserta a máquina.

## 3. AT02 — O balcão de inscrições

**Rodada 1.** A Nina recebeu o **7**. O Otto **também**. O terceiro atendente não sabe de nenhum dos dois: na folha dele, a lista vai até o 6. A mudança: **um caderno só, que fica no balcão**.

**Rodada 2.** Enviamos os oito cartões à API de verdade, na mesma ordem. As respostas foram estas:

| Cartão | Código | Número | Mudou o caderno? | O aviso |
|---|---|---|---|---|
| 1 · Nina | 201 | 7 | Sim | — |
| 2 · Otto | 201 | 8 | Sim | — |
| 3 · Pedro, sem o time | 400 | — | Não | "Escreva o time." |
| 4 · nome vazio | 400 | — | Não | "Escreva o nome do jogador." |
| 5 · Rita, com número 1 e 50 gols | 201 | 9 | Sim, com **0** gols | — |
| 6 · o recado da Sara, em texto | 415 | — | Não | O formato não é JSON |
| 7 · Davi, falta uma vírgula | 400 | — | Não | "não entendi" |
| 8 · Nina, de novo | 201 | 10 | Sim | — |

- **Cartão 5:** Rita, número **9**, **0** gols.
- **Cartões 1 e 8:** o balcão **não** recusou. Há **duas** Ninas. É a regra da Aula 14: repetir o `POST` cria outra ficha.
- **Cartão 6:** o balcão só lê `application/json`. Uma pessoa entende o recado; um programa, não.
- **A frase:** certo, **201** e guardou. Errado, **400** e **nada mudou**.

> **A Rita ficou com o número 11?** A senha andou nos cartões 3 e 4, que foram recusados. No código, o `proximoId++` só acontece depois do `Add`.

<div style="break-before: page"></div>

## 4. AT03 — A inscrição no campeonato

O formulário, no fim da AT03:

```csharp
using System.ComponentModel.DataAnnotations;

public class NovoJogador
{
    [Required(ErrorMessage = "Escreva o nome do jogador.")]
    public string Nome { get; set; } = "";

    [Required(ErrorMessage = "Escreva o time.")]
    public string Time { get; set; } = "";

    [Required(ErrorMessage = "Escreva a posição.")]
    public string Posicao { get; set; } = "";
}
```

No alto do `JogadoresController`:

```csharp
private static int proximoId = 7;

private static List<Jogador> jogadores = new List<Jogador>
```

O método:

```csharp
[HttpPost]
public ActionResult<Jogador> Inscrever(NovoJogador novo)
{
    Jogador jogador = new Jogador(proximoId, novo.Nome, novo.Time, novo.Posicao, 0);
    jogadores.Add(jogador);
    proximoId++;

    return Created($"/api/jogadores/{jogador.Id}", jogador);
}
```

**3.** O .NET, com o que veio no corpo do pedido. **5.** `Post` · `NovoJogador` · `novo.Time` · `novo.Posicao` · `0` · `Add`.

**6.** **201**, número **7**, `Location: /api/jogadores/7`. O corpo:

```json
{"id":7,"nome":"Nina","time":"Roxo","posicao":"Ala","gols":0}
```

<div style="break-before: page"></div>

**7.** Sem o `static`: a) **6** jogadores; b) **7**, de novo; c) **404**.

**8.** É a **rodada 1**. O atendente levou o caderno: a cada pedido há um *controller* novo, com a lista do começo.

**9.** Com o `static` nos dois campos: a) a Nina recebe o **7**; b) o Otto, o **8**; c) **8** jogadores.

**10.** **6**. O `static` não guarda depois que o programa fecha.

**11.** **201**. O nome ficou vazio: `""`.

**12.** Por exemplo: "Escreva o time." e "Escreva a posição." Vale outro texto, se diz **o que fazer**.

**14.** Com a regra:

| O corpo | Código | Os avisos |
|---|---|---|
| sem o nome | 400 | "Escreva o nome do jogador." |
| só espaços | 400 | "Escreva o nome do jogador." |
| `{}` | 400 | Os três |
| a Nina, completa | 201 | — |
| sem a vírgula | 400 | Em inglês: `is invalid after a value` |

**15.** **Um**. Nenhum `if`. Quem conferiu foi o `[ApiController]`, com as regras do formulário.

**16 e 17.** O arquivo está em `Codigo/AT03_ApiDoCampeonato/ApiDoCampeonato.http`. A lista deve ter **7** jogadores, se a API foi ligada agora: os 6 e a Nina. O pedido sem o nome não entra.

**Também funciona:** `return CreatedAtAction(nameof(Buscar), new { id = jogador.Id }, jogador);`, que aparece em exemplos da internet. O `Location` sai com o endereço completo.

**E o número pelo tamanho da lista (`jogadores.Count + 1`)?** No campeonato, funciona hoje. Na oficina, a ordem nova recebe o **9**, que já existe. E, com o `DELETE` da Aula 22, repetiria nos dois. Aceite na AT03, e pergunte na AT04.

**Os erros mais comuns.** Todos foram provocados de propósito. Primeiro, com o programa ligado:

| O que aparece | O que houve | O que fazer |
|---|---|---|
| 201, e a lista não tem o novo | Falta o `static` na lista, ou falta o `Add` | Conferir os dois |
| 201, e todos com o número 7 | Falta o `static` no número, ou falta o `++` | Conferir os dois |
| 400 com os três avisos, e os dados vieram certos | `private set` no formulário | `{ get; set; }` |
| 400 com o aviso da posição, e ela veio | `"posição"`, com acento, no JSON | O nome do JSON é o da classe: `posicao` |
| 201 com nome e time trocados | A ordem no construtor. Os dois são texto, e o compilador não vê | Comparar com a classe `Jogador` |
| `Location: /api/jogadores/{jogador.Id}` | Falta o `$` antes das aspas | `$"..."` |
| 200, sem `Location` | `return Ok(jogador);` | `Created` |
| 201 com tudo em branco, sem recusar nada | Falta o `[ApiController]` | A etiqueta em cima da classe |
| 500 na lista, `AmbiguousMatchException` | O método novo ficou com `[HttpGet]` | `[HttpPost]` |
| 400 em inglês, `The Nome field is required.` | A regra está sem a mensagem | `ErrorMessage` |
| 405 | O programa ligado é o antigo; ou o `POST` foi para `/api/jogadores/7` | Fechar e executar; conferir o endereço |
| 415 | O corpo está em *Text* | *JSON* |
| A regra não funciona | Foi escrita na classe `Jogador` | No formulário, `NovoJogador` |

E os que não deixam compilar:

| O que aparece | O que houve | O que fazer |
|---|---|---|
| `CS0246 ... "Required"` | Falta o `using` | `using System.ComponentModel.DataAnnotations;` |
| `CS1519` | Ponto e vírgula depois da etiqueta | Tirar: `[Required]`, sem `;` |
| `CS7036` | Falta um dado no construtor | São cinco |
| `CS1503` | `jogadores.Add(novo)` | `jogadores.Add(jogador)` |
| `CS0029` | O método promete `Jogador` | `ActionResult<Jogador>` |
| `CS1061 ... "Gols"` | `novo.Gols` não existe no formulário | `0` |
| Aviso `CS8618` | Falta o `= ""` | Escrever. Funciona sem ele, mas o aviso é bom |

<div style="break-before: page"></div>

## 5. AT04 — Abrir uma ordem

**Parte A, 2.** **Entra:** o equipamento e o problema, no corpo. **A API faz:** confere os dados, dá o número e guarda como `Aberta`. **Sai:** 201 e a ordem criada; 400 se falta dado.

**4.** **16**.

**5.** `proximoNumero` · `nova.Equipamento` · `nova.Problema` · `StatusDaOrdem.Aberta` · `null` · `null`.

O método e o formulário, no fim da Parte B:

```csharp
[HttpPost]
public ActionResult<OrdemDeServico> Abrir(NovaOrdem nova)
{
    OrdemDeServico ordem = new OrdemDeServico(proximoNumero, nova.Equipamento, nova.Problema,
        StatusDaOrdem.Aberta, null, null);
    ordens.Add(ordem);
    proximoNumero++;

    return Created($"/api/ordens/{ordem.Numero}", ordem);
}
```

```csharp
using System.ComponentModel.DataAnnotations;

public class NovaOrdem
{
    [Required(ErrorMessage = "Escreva o equipamento.")]
    public string Equipamento { get; set; } = "";

    [Required(ErrorMessage = "Escreva o problema.")]
    public string Problema { get; set; } = "";
}
```

**6.** 201, número **16**, status **Aberta**. A lista tem **9** ordens. A 16: 200.

```json
{"numero":16,"equipamento":"TORNO-01","problema":"Faz barulho quando liga","status":"Aberta","tecnico":null,"concluidaEm":null}
```

<div style="break-before: page"></div>

**Parte B, 1.** `NovaOrdem.cs`. O `OrdensController.cs` chegou mudado.

**2.** Por exemplo: "Escreva o equipamento." e "Escreva o problema." Também serve: "Conte o que a máquina tem." **Não** serve: "Campo inválido", "Dado obrigatório" ou qualquer aviso que não diga qual dado falta.

**3.**

| O corpo | Código | Os avisos |
|---|---|---|
| sem o problema | 400 | O do problema |
| `"equipamento": ""` | 400 | O do equipamento |
| `{}` | 400 | Os dois |

**4.** Nenhuma, se a API foi ligada depois das regras.

**Parte C.** O `ApiDaOficina.http`, o `ROTAS.md` e o `QUADRO.md` prontos estão em `Codigo/AT04_ApiDaOficina`. Em **Sai**: "201, a ordem criada e o endereço dela; 400 e a mensagem se falta dado".

O que o Terminal mostra a quem enviou depois:

```text
 ! [rejected]        main -> main (fetch first)
```

**Parte D.** Os quatro pedidos, na ordem do arquivo: 201, 200, **400**, **400**. Os dois 400 são **o esperado**.

| O que aparece na AT04 | O que houve | O que fazer |
|---|---|---|
| `CS1503`, em `"Aberta"` | O status foi escrito como texto | `StatusDaOrdem.Aberta` |
| `CS7036` | Faltam os dois `null` | São seis dados |
| O operador consegue abrir já concluída | O `Status` foi parar na `NovaOrdem` | Tirar. Lembrar da AT01 |
| 201, e a lista continua com 8 | Falta o `static` na lista | `private static` |
| A ordem 16 dá 404 | A API foi ligada de novo | Criar antes de buscar |

<div style="break-before: page"></div>

## 6. AT05 — A outra dupla tenta enganar a API

| | O pedido | O combinado | O que veio |
|---|---|---|---|
| 1 | Uma ordem certa | 201 | Número 16, Aberta |
| 2 | A ordem que nasceu | 200 | A mesma ordem |
| 3 | Sem o problema | 400 | O aviso do problema |
| 4 | O problema só com espaços | 400 | O aviso do problema |
| 5 | O esperto | 201 | Número **17**, **Aberta**: o número 1 e o `Concluida` foram ignorados |
| 6 | Falta uma vírgula | 400 | Em inglês: `is invalid after a value` |
| 7 | A PRENSA-99 | A tabela não diz | **201**, número 18 |
| 8 | A lista inteira | 200 | **11** ordens |

- **Quantas são agora?** 11: as oito, a 16, a 17 e a 18. **Quantas deveriam ser, pela tabela?** 11 também: a tabela não fala de máquina que não existe. Aceite 10, se a dupla explicar pelo bom senso. É esta a conversa.
- **A ordem do pedido 5:** número 17, `Aberta`.
- **O pedido 7 entrou.** Faltou conferir **se a máquina existe** na oficina.
- **O cartão novo:** por exemplo, "recusar ordem de máquina que não existe". Fica em **A fazer** e volta na Aula 23.

**A API recusou o pedido 5, com 400?** Só acontece se a dupla programou isso. Vale, desde que a mensagem explique.

## 7. AT06 — Cadastrar uma máquina

**1.** A linha da `ROTAS.md`:

| Para... | Método e endereço | Entra | A API faz | Sai |
|---|---|---|---|---|
| cadastrar uma máquina | `POST /api/equipamentos` | nome, tipo e ano, no corpo | confere os dados, dá o número e guarda | 201 e a máquina; 400 e a mensagem se falta dado |

<div style="break-before: page"></div>

```csharp
using System.ComponentModel.DataAnnotations;

public class NovoEquipamento
{
    [Required(ErrorMessage = "Escreva o nome da máquina.")]
    public string Nome { get; set; } = "";

    [Required(ErrorMessage = "Escreva o tipo.")]
    public string Tipo { get; set; } = "";

    [Range(1950, 2027, ErrorMessage = "O ano vai de 1950 a 2027.")]
    public int Ano { get; set; }
}
```

```csharp
[HttpPost]
public ActionResult<Equipamento> Cadastrar(NovoEquipamento novo)
{
    Equipamento equipamento = new Equipamento(proximoId, novo.Nome, novo.Tipo, novo.Ano);
    equipamentos.Add(equipamento);
    proximoId++;

    return Created($"/api/equipamentos/{equipamento.Id}", equipamento);
}
```

**3.** Ano **0**, com 201. Um número que não vem vale zero, e o `[Required]` não percebe.

**4.** **400**: "O ano vai de 1950 a 2027." O ano 20224, com um dígito a mais, também é recusado.

**Pensem.** Vai até **2027**. Em 2028, uma máquina nova seria recusada, e alguém teria de lembrar de mudar o código. Uma regra com data dentro **envelhece**.

> **A dupla esqueceu o `static` no `EquipamentosController`?** É provável: ali ele ainda não existia. O sinal é o de sempre: 201, e a lista não muda.

## 8. AT07 — Complete o POST

| | A certa | O que a outra faz |
|---|---|---|
| 1 | **2ª**: `private static int` | As duas Ninas recebem o 7 |
| 2 | **1ª**: `[HttpPost]` | O `POST` dá 405, e a lista, 500 |
| 3 | **2ª**: nome, time | O corpo volta com `"nome": "Roxo"` |
| 4 | **1ª**: `Created` | 200, sem `Location` |

**Teste:** 7 e 8; 201; Nina; `/api/jogadores/` e o número que ela recebeu.

**Sem o time:** 400, "Escreva o time."

**Completem:** **3** dados; com **a API**. Um só para **todos** (os pedidos). **201**; **400**.

## 9. Fechamento

**400. Nenhum. A API.**

| A pessoa escreveu | O que ela já sabe | O que falta |
|---|---|---|
| 404 | Que o pedido não deu certo | 404 é "não existe". Aqui, o endereço existe e o dado falta |
| 201, e um filme | Como a API responde sem a regra | Com a regra, o que falta não entra. Volte à AT02, cartão 4 |
| 400, e um filme | O código | Errado: nada mudou. Volte ao caderno do balcão |
| A pessoa dá o número | Que todo filme tem um | Quem sabe qual é o próximo é a API |

## 10. Material Teórico — Confira o que você aprendeu

1. São decisões da API: o próximo número, e zero gols para quem começa.
2. Ignora. O formulário não tem esse campo.
3. O .NET precisa encher o formulário, e está fora da classe. Com `private set`, tudo chega vazio.
4. Falta o `static` na lista; ou falta o `Add`.
5. Todos são guardados, com o mesmo número.
6. Sumiu. A lista estava na memória do programa.
7. Não. Só espaços é o mesmo que vazio.
8. O `[ApiController]`, antes do método. A lista não muda, porque o método nem começa.
9. Não diz qual dado, nem o que fazer.
10. Se o corpo está em **JSON**, e não em *Text*.
11. Um número que não vem vale zero, e o `[Required]` não percebe. É preciso a faixa: `[Range(1, 5)]`.
12. Não é defeito da validação: o dado veio. É uma regra da oficina, que ganha um lugar na Aula 23.
