# Gabarito — Aula 3 (BE-A003) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 25/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_be_a003.py testar`).
>
> - Foram testados 80 programas (exemplos, pontos de partida, demonstração, passos das atividades, soluções, casos de teste e versões com erro). 63 compilaram; 17 não compilam, de propósito.
> - **Os códigos dos commits (por exemplo, `b8a3365`) são diferentes em cada computador.**
>
> Soluções prontas: pasta `Codigo` (projetos C\#).

---

## 1. AT01 — O placar maluco

| Pergunta | Resposta |
|---|---|
| 1. Responde e faz | Responde: `Apresentar`. Fazem: `MarcarGol` e `TrocarCamisa` |
| 2. Gols da Ana depois do gol | **8** (eram 7) |
| 3. A tela | `10 - Ana: -5 gols` e `0 - Bia: 4 gols` |
| 4. Os dois absurdos | A Ana tem −5 gols; a Bia joga com a camisa 0 |
| 5. As linhas | `ana.Gols = -5;` e `bia.TrocarCamisa(0);` |
| 6. Direto ou por método | Direto no campo: a da Ana. Por um método: a da Bia |

```text
10 - Ana: -5 gols
0 - Bia: 4 gols
```

**A pergunta 6 é a do dia.** Hoje a turma fecha a primeira entrada e põe um porteiro na segunda.

## 2. AT02 — O porteiro da ficha

A ficha começa com Bia, camisa 4 e 3 gols.

| Nº | O pedido | Aceito? | O que acontece |
|---|---|---|---|
| 1 | `bia.MarcarGol();` | Aceito | Gols: de 3 para 4 |
| **2** | `bia.Gols = 900;` | **Recusado** | A porta não existe: ninguém grava direto |
| 3 | `Console.WriteLine(bia.Gols);` | Aceito | Lê **4**. Nada muda |
| 4 | `bia.TrocarCamisa(7);` | Aceito | Camisa: de 4 para 7 |
| **5** | `bia.TrocarCamisa(0);` | **Recusado** | O valor não serve: a camisa vai de 1 a 99 |
| **6** | `bia.Camisa = 10;` | **Recusado** | A porta não existe |
| 7 | `bia.TrocarCamisa(99);` | Aceito | Camisa: de 7 para 99 |
| **8** | `bia.TrocarCamisa(100);` | **Recusado** | O valor não serve |
| **9** | `bia.Nome = "";` | **Recusado** | A porta não existe |
| 10 | `Console.WriteLine(bia.Apresentar());` | Aceito | Lê `99 - Bia: 4 gols` |

**A ficha no fim:** Bia, camisa 99, 4 gols.

**Para fechar.** A porta não existe: **2, 6 e 9**. O valor não serve: **5 e 8**. O pedido 6 traz um número bom, mas tentou entrar por onde não há porta. Quem grava direto escapa da conferência, mesmo quando o valor é bom.

## 3. AT03 — A ficha que se protege

Solução: `Codigo/AT03_FichaQueSeProtege_solucao`.

| Passo | Resposta |
|---|---|
| 1 | **Não**, nenhuma. O programa aceita tudo |
| 2 | A palavra é **`set`**: gravar está trancado |
| 2, no fim | A camisa 0 entrou pelo método `TrocarCamisa`, que não confere |
| 3 | A linha do `throw`, dentro do `TrocarCamisa` |
| 4 | 1: aceita. 99: aceita. 100: recusa |
| 5 | Em **um** lugar |

**Passo 2, os três erros** (o mesmo texto, com `Gols`, `Nome` e `Gols`):

> CS0272: `A propriedade ou o indexador "Jogador.Gols" não pode ser usado neste contexto porque o acessador set é inacessível`

**Passo 3, a recusa:** `System.ArgumentException: A camisa vai de 1 a 99.`

A classe no fim do passo 5:

```csharp
class Jogador
{
    const int CamisaMaxima = 99;

    public string Nome { get; private set; }
    public int Camisa { get; private set; }
    public int Gols { get; private set; }

    public Jogador(string nome, int camisa, int gols)
    {
        Nome = nome;
        Camisa = camisa;
        Gols = gols;
    }

    public void MarcarGol()
    {
        Gols = Gols + 1;
    }

    public void TrocarCamisa(int nova)
    {
        if (nova < 1 || nova > CamisaMaxima)
        {
            throw new ArgumentException($"A camisa vai de 1 a {CamisaMaxima}.");
        }

        Camisa = nova;
    }

    public string Apresentar()
    {
        return $"{Camisa} - {Nome}: {Gols} gols";
    }
}
```

```text
10 - Ana: 8 gols
7 - Bia: 4 gols
```

**Ficou uma porta sem porteiro, de propósito.** O construtor ainda aceita `new Jogador("Bia", 0, 3)`. É a abertura da E5: a tela mostra `0 - Bia: 4 gols`.

## 4. AT04 — O personagem impossível

**Parte A.**

| O absurdo | Linha | Por onde entrou |
|---|---|---|
| Kai com nível 999 | `new Personagem("Kai", 999, 100)` | Pelo **construtor** |
| Lia com vida 130 | `lia.ReceberDano(-50);` | Por um **método**: 80 − (−50) = 130 |

**Parte B.** A mensagem mostra o número que chegou para a pessoa achar o engano depressa. `999` conta mais do que "valor inválido".

**Parte C.** Solução: `Codigo/AT04_PersonagemImpossivel_solucao`. Uma resposta:

```csharp
    public void ReceberDano(int dano)
    {
        if (dano < 0)
        {
            throw new ArgumentException($"Dano inválido: {dano}. Use 0 ou mais.");
        }

        Vida = Vida - dano;

        if (Vida < 0)
        {
            Vida = 0;
        }
    }
```

```text
Lia: nível 5, vida 50
Theo: nível 12, vida 0
Kai: nível 9, vida 100
```

O dano **0** é aceito. Faz sentido: o golpe pode errar o alvo ou parar no escudo. Quem respondeu que não faz sentido e trocou para `dano < 1` tomou uma decisão de regra. Vale, se souber explicar.

**Dois `if`, dois trabalhos.** O primeiro **recusa** um pedido errado. O segundo **ajusta** um resultado possível: o golpe foi maior que a vida. O Theo levou 80 com 60 de vida, e isso não é erro.

**Demonstração "Quatro pedidos".** O projeto `Demonstracao_QuatroPedidos` para no pedido 0. Solução: `Codigo/Demonstracao_QuatroPedidos_pronta`.

```text
Pedido 7: aceito
Pedido 0: RECUSADO. A camisa vai de 1 a 99.
Pedido 99: aceito
Pedido 100: RECUSADO. A camisa vai de 1 a 99.
99 - Bia: 3 gols
```

## 5. AT05 — A máquina que se protege

**Parte A:**

| O dado | Por onde ele muda? | Que valores fazem sentido? |
|---|---|---|
| Nome | Só no construtor | Um texto, como PRENSA-02 |
| Limite de temperatura | Só no construtor | De 1 a 150 °C |
| Ano | Só no construtor | O ano da placa |
| Status | No construtor (nasce `Operando`), no `EnviarParaManutencao` e no `VoltarAOperar` | `Operando` ou `Em manutenção` |
| Última leitura | Só no `RegistrarLeitura` | De 0 a 150 °C |

**Pense:** não. O limite está na placa da máquina e não muda. Por isso não existe um método `MudarLimite`. Se um dia a fábrica trocar uma peça e o limite mudar, a equipe cria essa porta, com a conferência dela.

**O ano:** não há, nos documentos da oficina, uma faixa para o ano. O gabarito não inventa uma. Se um aluno perguntar, é uma boa pergunta para o supervisor.

**Partes B a D.** Solução: `Codigo/SA1_CadastroDaOficina_aula03`. O programa principal é o da Aula 2, sem mudança. Na classe, muda o começo:

```csharp
class Maquina
{
    const int TemperaturaMaxima = 150;   // em °C: o que o sensor consegue medir

    public string Nome { get; private set; }
    public int LimiteDeTemperatura { get; private set; }   // em °C
    public string Status { get; private set; }
    public int Ano { get; private set; }
    public int UltimaLeitura { get; private set; }         // em °C

    public Maquina(string nome, int limite, int ano)
    {
        if (limite < 1 || limite > TemperaturaMaxima)
        {
            throw new ArgumentException($"Limite inválido na {nome}: {limite} °C. Use de 1 a {TemperaturaMaxima}.");
        }

        Nome = nome;
        LimiteDeTemperatura = limite;
        Ano = ano;
        Status = "Operando";
    }

    public void RegistrarLeitura(int temperatura)
    {
        if (temperatura < 0 || temperatura > TemperaturaMaxima)
        {
            throw new ArgumentException($"Leitura inválida na {Nome}: {temperatura} °C. Use de 0 a {TemperaturaMaxima}.");
        }

        UltimaLeitura = temperatura;
    }
```

Os métodos `CalcularSituacao`, `EnviarParaManutencao` e `VoltarAOperar` não mudam. A tela também não:

```text
CADASTRO DA OFICINA
Máquina      Limite    Ano   Leitura   Situação           Status
PRENSA-02     80 °C   2015     76 °C   Dentro do limite   Operando
PRENSA-05     95 °C   2019     31 °C   Dentro do limite   Operando
PRENSA-08     70 °C   2012     90 °C   ACIMA DO LIMITE    Em manutenção
Em manutenção: 1
```

**A tabela de testes** (execução real):

| Caso | O que tentar | Espero | O que aconteceu |
|---|---|---|---|
| 1 | `prensa02.LimiteDeTemperatura = -300;` | Recusa | **Não compila:** CS0272, com `Maquina.LimiteDeTemperatura` |
| 2 | `prensa02.Status = "Batata";` | Recusa | **Não compila:** CS0272, com `Maquina.Status` |
| 3 | `new Maquina("PRENSA-02", -300, 2015)` | Recusa | `Limite inválido na PRENSA-02: -300 °C. Use de 1 a 150.` |
| 4 | `new Maquina("PRENSA-08", 2012, 70)` | Recusa | `Limite inválido na PRENSA-08: 2012 °C. Use de 1 a 150.` |
| 5 | `prensa02.RegistrarLeitura(900);` | Recusa | `Leitura inválida na PRENSA-02: 900 °C. Use de 0 a 150.` |
| 6 | `prensa02.RegistrarLeitura(-1);` | Recusa | `Leitura inválida na PRENSA-02: -1 °C. Use de 0 a 150.` |
| 7 | `prensa02.RegistrarLeitura(0);` | **Aceita** | `0 °C`, `Dentro do limite` |
| 8 | `prensa02.RegistrarLeitura(150);` | **Aceita** | `150 °C`, `ACIMA DO LIMITE` |
| 9 | `prensa02.RegistrarLeitura(151);` | Recusa | `Leitura inválida na PRENSA-02: 151 °C. Use de 0 a 150.` |

- **O caso 4** é o engano que passava sem aviso na Aula 2: o limite virava 2012 °C. Agora a máquina recusa. Mas ela só percebe porque 2012 está fora da faixa. Se os dois números fossem possíveis, a troca passaria.
- **O caso 8** mostra a diferença entre inválido e alto: 150 °C existe para o sensor, e a máquina avisa.
- **O caso 7** existe para o sensor, mas uma prensa a 0 °C é estranha. O porteiro não descobre isso.
- A fronteira do limite também foi testada: 0 e 151 são recusados; 1 e 150 são aceitos.

**Partes B e E, o Git** (execução real, com identidade fictícia):

```text
> git commit -m "Maquina: só a própria classe grava os dados"
[master b8a3365] Maquina: só a própria classe grava os dados
 1 file changed, 6 insertions(+), 5 deletions(-)

> git commit -m "Maquina recusa limite e leitura fora da faixa do sensor"
[master 9b13019] Maquina recusa limite e leitura fora da faixa do sensor
 1 file changed, 12 insertions(+)
> git log --oneline
9b13019 Maquina recusa limite e leitura fora da faixa do sensor
b8a3365 Maquina: só a própria classe grava os dados
e960864 Maquina registra leitura, calcula a situação e muda o status
4934ee1 Construtor da classe Maquina: nenhuma ficha nasce em branco
b11c7a0 Cadastro com a classe Maquina e três objetos
abb08ea Programa antigo da oficina: um vetor para cada coluna
```

Depois do `git push -u origin main`:

```text
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

O envio foi testado com um repositório vazio **neste computador**, e não com o GitHub. A criação do repositório, o acesso e o envio ao GitHub foram testados na Aula 15 de Lógica (Guia do Git, seções 21 e 22).

**V5, respostas que atendem.** "No caso 1, a porta não existe: o programa nem executa. No caso 5, a porta existe, mas o porteiro recusou: o programa começou e parou com a minha mensagem."

## 6. AT06 — O cofrinho que recusa

Solução: `Codigo/AT06_CofrinhoQueRecusa_solucao`.

1. **Um** foi guardado (o 10). O programa parou no 0, e **três** ficaram sem ser lidos: 15, −20 e 5.
2. e 3. O laço corrigido:

```csharp
for (int i = 0; i < valores.Length; i++)
{
    try
    {
        viagem.Guardar(valores[i]);
        Console.WriteLine($"Guardou {valores[i]}");
    }
    catch (ArgumentException recusa)
    {
        Console.WriteLine($"RECUSADO. {recusa.Message}");
        recusados = recusados + 1;
    }
}
```

```text
Guardou 10
RECUSADO. Valor inválido: 0. Guarde 1 real ou mais.
Guardou 15
RECUSADO. Valor inválido: -20. Guarde 1 real ou mais.
Guardou 5
Viagem: 30 reais
Recusados: 2
```

4. **Nenhuma** linha da classe mudou. Quem recusa é a **ficha**. Quem decide o que fazer é o **programa**.
5. As recusas somem da tela. Ninguém fica sabendo que dois valores não entraram.

## 7. Verificação do Material Teórico (seção 18)

1. `5 de 8 pessoas` (executado): 4 + 3 − 2.
2. `UltimoAndar` e `Pessoas`. Todo mundo lê. Só o elevador grava.
3. Não compila: CS0272. É **antes** de executar.
4. Para, com `Não cabem mais 4. O máximo é 8.` Seriam 9.
5. É aceito: `8 de 8 pessoas`. É a fronteira.
6. Para, com `Andar inválido: 0. Use 1 ou mais.` Quem conferiu foi o construtor.
7. Porque ele aparece em três lugares. Se o elevador trocar, muda-se um só.
8. As pessoas entrariam antes da conferência. A recusa apareceria, mas o elevador já estaria com gente demais.
9. `-15 de 8 pessoas`. Uma resposta (testada):

```csharp
    public void Sair(int quantas)
    {
        if (quantas > Pessoas)
        {
            throw new ArgumentException($"Não há {quantas} pessoas para sair. Há {Pessoas}.");
        }

        Pessoas = Pessoas - quantas;
    }
```

10. O programa que chamou.

**Se alguém for além:** `Entrar(-3)` também é aceito, e tira pessoas. Falta conferir se `quantas` é menor que 1. É o mesmo engano do golpe negativo da AT04.

## 8. BE-NP1a — O que esperar

Não há uma resposta única. O exemplo `NP1a_Exemplo_Filmes` mostra o tamanho certo: duas classes, de duas a três informações em cada uma e uma recusa em cada uma.

```text
A viagem (110 min): nota 9
O robô da escola (95 min): nota 7
Caio: 1 filme(s) para devolver
```

| O que pedir no exemplo | O que aparece (teste real) |
|---|---|
| `viagem.Avaliar(11);` | `Nota inválida: 11. Use de 0 a 10.` |
| Devolver mais do que emprestou | `Caio não está com nenhum filme.` |

**Se o aluno perguntar como ligar as duas classes** (qual filme o Caio pegou?), diga que é o assunto da Aula 4.

## 9. Versões com erro testadas (para reconhecer o sintoma)

### Não compilam

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| `ana.Gols = -5;`, com o dado trancado | CS0272: `...o acessador set é inacessível` | "É erro ou é proteção?" |
| `public int Gols; { get; private set; }` | CS1514: `{ esperado` | "Onde a linha termina de verdade?" |
| `{ get; private set }` | CS8180: `{ ou ; ou => esperado` | "O `get` tem ponto e vírgula. E o `set`?" |
| `{ get; private set; } = ""`, sem o `;` no fim | CS1002: `; esperado` | "Quem preenche o nome agora?" |
| `{ get; }`, sem o `set` | CS0200: `A propriedade ou o indexador "Jogador.Gols" não pode ser atribuído, pois é somente leitura`, na linha do `MarcarGol` | "O `MarcarGol` precisa gravar?" |
| `private int Gols { get; set; }` | CS0122: `"Jogador.Gols" é inacessível devido ao seu nível de proteção` | "O que você quis trancar: tudo ou só gravar?" |
| `{ private get; set; }` | CS0271: `...o acessador get é inacessível` | "Quem ficou de fora: quem lê ou quem grava?" |
| `throw ArgumentException(...)` | CS1955: `O membro não invocável "ArgumentException" não pode ser usado como um método.` | "Que palavra cria uma coisa nova?" |
| `const` dentro de um método e usada em outro | CS0103: `O nome "CamisaMaxima" não existe no contexto atual`, com o aviso CS0219 | "Quem consegue enxergar esta constante?" |
| `const int CamisaMaxima;` | CS0145: `O campo const requer um valor a ser fornecido` | "Quanto ela vale?" |
| `CamisaMaxima = 100;`, dentro do método | CS0131: `O lado esquerdo de uma atribuição deve ser uma variável, uma propriedade ou um indexador` | "Uma constante muda?" |
| A regra fora do construtor, solta na classe | CS1519: `Invalid token 'if'...`, e vários outros | "Que chave fecha o construtor?" |
| `Console.WriteLine(bau._segredo);` | CS0122: `"Bau._segredo" é inacessível devido ao seu nível de proteção` | "Este dado é para ser lido?" |

O Visual Studio mostra em inglês uma parte da mensagem do CS1519. É assim mesmo.

### Compilam, mas o resultado está errado

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| `{ get; set; }`, sem `private` | O `ana.Gols = -5;` volta a funcionar | "Quem pode gravar?" |
| `= "";` com o `;`, no fim da propriedade | Funciona. Só não é necessário | "Quem preenche o nome?" |
| `new ArgumentException(...)`, sem `throw` | `0 - Bia: 4 gols`, sem nenhum aviso | "Você criou o aviso. Quem entregou?" |
| `Console.WriteLine` no lugar do `throw` | O recado aparece, e a tela mostra `0 - Bia: 4 gols` | "Avisou. E recusou?" |
| `throw new ArgumentException();`, sem mensagem | `Value does not fall within the expected range.` | "O operador entende isso?" |
| Guardou antes de conferir | Na demonstração, `100 - Bia: 3 gols`, mesmo com a recusa na tela | "Quando a pergunta foi feita, a camisa já era 100?" |
| `&&` no lugar de `\|\|` | A camisa 0 entra | "Um número pode ser menor que 1 e maior que 99?" |
| `nova >= 99` | A camisa 99 é recusada | "99 está fora?" |
| Condição ao contrário: `nova >= 1 && nova <= 99` | A camisa 7 é recusada | "O `if` pergunta se está dentro ou se está fora?" |
| Conferiu `LimiteDeTemperatura` no construtor, e não `limite` | `Limite inválido na PRENSA-02: 80 °C. Use de 1 a 150.` | "80 é inválido? O que o campo vale nessa hora?" |
| Comparou a leitura com `LimiteDeTemperatura` | `Leitura inválida na PRENSA-08: 90 °C. Use de 0 a 150.` | "90 é impossível ou é alto?" |
| `catch` vazio | As recusas somem, com o aviso CS0168 | "Quem ficou sabendo?" |

### Para a Aula 4 (não corrija hoje)

- **O status ainda é um texto livre dentro da classe.** Quem escreve o método pode errar o acento em `"Em manutenção"`, e nada avisa. A enumeração resolve isso.
- **A pasta tem um arquivo só,** cada vez mais comprido. A Aula 4 separa cada classe em um arquivo.
