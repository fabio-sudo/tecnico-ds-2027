# Gabarito — Aula 12 (BE-A012) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 26/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_be_a012.py testar`).
>
> - Foram testados 40 programas (exemplos, pontos de partida, passos, soluções, testes e versões com erro). 37 compilaram; 3 não compilam, de propósito. A oficina foi executada oito vezes em cada cartão.
> - O conferidor `Conferir_SA2.ps1` foi executado em 17 projetos: os dois certos, 12 com erro no código e três com erro no diagrama ou no arquivo. Apontou cada defeito no lugar certo.
> - **Os códigos dos commits são diferentes em cada computador.**
>
> Soluções prontas: pasta `Codigo` (projetos C#) e pasta `drawio` (diagramas).

---

## 1. AT01 — Quantos arquivos mudam?

| | Resposta | Quantos |
|---|---|---|
| 1 | `Program.cs` | **1** |
| 2 | `Guerreiro.cs` | **1** |
| 3 | `Personagem.cs` | **1** |
| 4 | `Ninja.cs` (novo) e `Program.cs` | **2** |
| 5 | `Personagem.cs` e `Program.cs`. Só que o `Personagem.cs` muda **em cada método** | **2** |

**A linha 5 é a mais importante.** A quantidade é a mesma da linha 4, e aí está a conversa: *não é o número de arquivos, é o que se abre*. No projeto novo, o arquivo que nasceu não pode estragar o guerreiro. No antigo, é preciso abrir a classe que serve a **todos**, achar cada `if` e acrescentar um caso. Quem respondeu "1, o `Personagem.cs`", está quase certo: esqueceu de criar o ninja no programa. Aceite.

**Linha 3, quem respondeu "4, um para cada tipo":** pergunte onde está escrito o `Vida = 100`. Uma vez só, no construtor da base.

**Linha 1, quem respondeu `Mago.cs`:** confundiu a classe com o objeto. O molde já existe; o Theo é mais uma peça.

**Depois da demonstração:**

```text
 M Program.cs
?? Personagens/Ninja.cs
```

`M`: já existia e **mudou**. `??`: é **novo**; o Git ainda não conhece.

A tela da demonstração:

```text
O GRUPO ATACA
- Bruna: golpe de espada, 30 de dano
- Milo: bola de fogo, 45 de dano
- Nina: flecha certeira, 20 de dano
- Lia: não ataca: cura o grupo, 25 de vida
- Kai: some na fumaça e volta, 35 de dano
```

## 2. AT02 — A prova prática

Soluções completas: `Codigo/Turno_X` (ponte rolante) e `Codigo/Turno_Y` (serra de fita).

#### Parte A

**1.** Já vem de `Equipamento`: `Nome`, `Ano`, `Status`, `EnviarParaManutencao`, `VoltarAOperar`, `DescreverStatus` e a **promessa** do `Inspecionar`. Só do novo: o limite, a medida de hoje, o máximo do medidor, o método que registra e a resposta à inspeção.

**2.** A classe do cartão X:

```csharp
public class PonteRolante : Equipamento
{
    const int CargaMaxima = 10000;   // em kg: o que a balança consegue medir

    public int LimiteDeCarga { get; private set; }   // em kg
    public int UltimaCarga { get; private set; }   // em kg

    public PonteRolante(string nome, int limite, int ano) : base(nome, ano)
    {
        if (limite < 1 || limite > CargaMaxima)
        {
            throw new ArgumentException($"Limite inválido na {nome}: {limite} kg. Use de 1 a {CargaMaxima}.");
        }

        LimiteDeCarga = limite;
    }

    public void RegistrarCarga(int carga)
    {
        if (carga < 0 || carga > CargaMaxima)
        {
            throw new ArgumentException($"Carga inválida na {Nome}: {carga} kg. Use de 0 a {CargaMaxima}.");
        }

        UltimaCarga = carga;
    }

    public override string Inspecionar()
    {
        string medidas = $"{UltimaCarga} kg (até {LimiteDeCarga})";

        if (UltimaCarga > LimiteDeCarga)
        {
            return $"ACIMA DO LIMITE: {medidas}";
        }
        else
        {
            return $"Dentro do limite: {medidas}";
        }
    }
}
```

O cartão Y tem o mesmo desenho: `SerraDeFita`, `VelocidadeMaxima` (120), `LimiteDeVelocidade`, `UltimaVelocidade`, `RegistrarVelocidade`, em `m/min`.

**3.** No `Program.cs`, depois do último torno e **antes** de o arquivo ser carregado:

```csharp
// o equipamento surpresa
PonteRolante ponte01 = new PonteRolante("PONTE-01", 5000, 2018);
PonteRolante ponte02 = new PonteRolante("PONTE-02", 3200, 2022);
ponte01.RegistrarCarga(5000);
ponte02.RegistrarCarga(3500);
equipamentos.Add(ponte01);
equipamentos.Add(ponte02);
```

**4.** As linhas novas:

| | Primeiro | Segundo |
|---|---|---|
| X, cadastro | `PONTE-01      2018   Operando` | `PONTE-02      2022   Operando` |
| X, inspeção | `PONTE-01    Dentro do limite: 5000 kg (até 5000)` | `PONTE-02    ACIMA DO LIMITE: 3500 kg (até 3200)` |
| Y, cadastro | `SERRA-01      2020   Operando` | `SERRA-02      2023   Operando` |
| Y, inspeção | `SERRA-01    Dentro do limite: 90 m/min (até 90)` | `SERRA-02    ACIMA DO LIMITE: 75 m/min (até 60)` |

O primeiro está **no** limite, de propósito: quem usou `>=` mostra `ACIMA DO LIMITE` ali.

**5.** Em X:

```text
 M Program.cs
?? Maquinas/PonteRolante.cs
```

Em Y, `?? Maquinas/SerraDeFita.cs`. Classes antigas mudadas: **0**.

**Outras respostas que também estão certas:**

- outros nomes que explicam: `CargaDeHoje`, `VelocidadeAtual`, `LimiteDePeso`;
- `Ponte` e `Serra`, sem o resto do nome;
- a mensagem do `throw` com outras palavras, desde que diga o que está errado;
- `return` direto depois do `if`, sem o `else`;
- `double` no lugar de `int`.

**Não estão certas:** herdar de `Prensa` ou de `Torno`; um `if` por tipo em qualquer lugar; um número da regra solto no meio do método (é deslize de CR04, não de CR01).

<div style="break-before: page"></div>

#### Parte B

**2.** O fim do `ordens.json`, no cartão X. A vírgula nova está depois do `}` da ordem 110:

```json
  },
  {
    "Numero": 111,
    "Equipamento": "PONTE-02",
    "Tecnico": "Davi Reis",
    "Status": "EmAndamento",
    "Servicos": [
      {
        "Descricao": "Trocar o cabo de aço",
        "Minutos": 90
      },
      {
        "Descricao": "Testar o freio",
        "Minutos": 30
      }
    ]
  }
]
```

No cartão Y: `SERRA-02`, `Carla Dias`, "Trocar a lâmina" (40) e "Alinhar as guias" (50).

| Na tela | Cartão X | Cartão Y |
|---|---|---|
| A linha da ordem | `111    PONTE-02    Em andamento   Davi Reis     120 min` | `111    SERRA-02    Em andamento   Carla Dias    90 min` |
| Quanto trabalho falta | 390 min | 375 min |
| Do técnico da 111 | Davi Reis: 4 ordens, 255 min | Carla Dias: 4 ordens, 215 min |
| No fim | `11 ordens gravadas.` | `11 ordens gravadas.` |

Estes totais supõem que a 108 foi concluída na Aula 11 (T2 daquela aula). **Uma dupla que não concluiu a 108**, ou que testou outra ordem, tem outros números. Confira a diferença: a 111 soma 120 (X) ou 90 (Y).

**5.** Os testes:

| Teste | O que deve acontecer |
|---|---|
| T1 | O Visual Studio para, com `ArgumentException`: `Limite inválido na PONTE-09: 0 kg. Use de 1 a 10000.` (o nome é o que a dupla escreveu) |
| T2 | Ao abrir de novo, a 111 está **Concluída**. Faltam **270** min (X) ou **285** (Y): 120 ou 90 a menos |
| T3 | `O ordens.json parou na linha 132. Ficou uma cópia em ordens_com_erro.json.` O programa vai até o fim, com `0 ordens gravadas.` |

**A linha 132** vale para o arquivo do gabarito. O que importa: é a linha **depois** da vírgula apagada, com o `"Equipamento"`.

**Os enganos mais comuns ao escrever a ordem à mão**, e a tela de cada um:

| O que a dupla fez | O que aparece |
|---|---|
| Esqueceu a vírgula depois da 110 | Parou na linha 130 |
| `"Status": "Em andamento"`, com espaço | Parou na linha 134 |
| `"PONTE 02"`, sem o hífen | O programa para: `Sequence contains no matching element` |
| Esqueceu o `equipamentos.Add(ponte02);` | O mesmo |

**6.** Depois do `git restore`, sobra o que está no commit: a 111 **Em andamento**. É o estado certo para entregar.

<div style="break-before: page"></div>

#### Parte C

<img src="drawio/AT02_Oficina_v5_X.png" alt="Diagrama de classes da oficina, versão 5, com PonteRolante herdando de Equipamento, OrdemGravada com agregação para Servico e ArquivoDeOrdens ligada a OrdemGravada pela linha usa" width="640">

O do cartão Y está em `drawio/AT02_Oficina_v5_Y.png`.

**4.** A caixa, no cartão X: `- CargaMaxima: int = 10000`, `+ LimiteDeCarga: int`, `+ UltimaCarga: int`; `+ PonteRolante(nome: string, limite: int, ano: int)`, `+ RegistrarCarga(carga: int)`, `+ Inspecionar(): string`.

**5.** As duas ligações:

| Ligação | De | Para | Por quê |
|---|---|---|---|
| **Herança** | A classe nova | `Equipamento` | `: Equipamento`. O triângulo encosta na base |
| **Agregação** | `OrdemGravada` | `Servico` | O construtor **recebe** a lista pronta: `Servicos = servicos;` |

A **composição** sobra: é a isca. Quem a usou lembrou da `OrdemDeServico`, que cria os serviços com `new Servico(...)`. Pergunte: "onde está o `new Servico` da `OrdemGravada`?". Não há.

**A linha «usa»** vem pronta e **não conta** no critério. Se ela se perdeu, tudo bem.

**Aceite também:** o triângulo encostando na linha dos outros dois, e não direto na caixa; as caixas em outra posição; a falta do `= 10000`.

#### Parte D

Não há frase única. Procure a ideia:

**1. (CR01)** O `foreach` chama o `Inspecionar` de cada item e **não pergunta o tipo**. A classe nova tem a resposta dela, porque herdou a promessa e escreveu o `override`.

- **Atende:** "ele só pede para inspecionar, e cada classe responde do seu jeito"; "porque a ponte é um equipamento e tem o próprio `Inspecionar`".
- **Pergunte mais:** "porque eu pus na lista". É verdade, mas falta a outra metade: "e como a lista sabe o que escrever?".
- **Ainda não:** "porque o computador reconhece"; "por causa do `if`".

**2. (CR02)** No fim, a lista vira texto (JSON) e vai para o `ordens.json`. No começo, o programa lê o arquivo, refaz cada ordem e põe na lista.

- **Atende:** as duas pontas aparecem: **grava** antes de fechar e **carrega** ao abrir.
- **Pergunte mais:** só uma das pontas.
- **Ainda não:** "fica na memória"; "o Git guarda".

**3. (CR03)** Uma de cada:

| Ligação | Exemplos que valem | No código |
|---|---|---|
| Herança | A classe nova, `Prensa` ou `Torno` → `Equipamento` | Os dois-pontos: `: Equipamento` |
| Composição | `OrdemDeServico` → `Servico` | `new Servico(...)` dentro do `AdicionarServico` |
| Agregação | `Equipe` → `Tecnico`; `OrdemGravada` → `Servico` | A parte chega pronta, por parâmetro |

"Porque tem um `List`" **não basta** na composição nem na agregação: as duas têm lista. A diferença é quem cria a parte.

<div style="break-before: page"></div>

## 3. AT03 — Dois minutos de oficina

Sem resposta certa. O que se espera em cada cartão:

| Cartão | Uma fala que cumpre |
|---|---|
| Mostre | "Chegou na oficina uma ponte rolante, que carrega peça pesada. Aqui ela no cadastro. Na inspeção, a segunda está acima do limite." |
| Prove | "O arquivo novo é este. O único que mudou foi o `Program.cs`. A prensa e o torno a gente nem abriu." |
| Conte | "A gente discordou do nome do limite. Cada um disse o porquê, e ficou o que a gente achou mais fácil de entender." |

**"A gente nunca discordou"** é uma resposta comum. Peça uma decisão: "quem deu a ideia? O que a outra pessoa perguntou?".

## 4. AT05 — A vitrine do projeto

Um exemplo das partes em branco:

> - Mostra os equipamentos da oficina e a inspeção do dia.
> - Guarda as ordens de serviço, com o técnico e o tempo de cada serviço.
> - Responde ao supervisor: o que falta fazer, quanto tempo falta e quem está com o quê.
>
> 3\. Aperte **Ctrl + F5**. No fim, digite o número da ordem concluída, ou `0`.

**Confira na página do site:** o diagrama aparece; as cinco ou seis linhas da tela estão num bloco de código; não há sobrenome, telefone nem e-mail.

**O diagrama não aparece?** O caminho diferencia maiúsculas no site: `Diagramas/Diagrama_de_Classes.png`.

## 5. AT06 — O painel da oficina

Solução: `Codigo/AT06_PainelDaOficina_solucao`. O `painel.json`:

```json
{
  "Ordens": 11,
  "Pendentes": 7,
  "MinutosQueFaltam": 390,
  "PorTecnico": [
    {
      "Tecnico": "Carla Dias",
      "Ordens": 2
    },
    {
      "Tecnico": "Davi Reis",
      "Ordens": 1
    }
  ]
}
```

**6.** Em outra cidade, o painel não enxerga o disco da oficina. O arquivo precisaria viajar, ou o programa da oficina teria que **responder pela internet**. É a porta de entrada do segundo semestre.

<div style="break-before: page"></div>

## 6. Recuperação da SA2 — O clube do bairro

Soluções: `Codigo/Recuperacao` e `drawio/Clube_Diagrama_solucao`.

#### Parte 1 (CR01) — `Clube_ComIf_solucao`

```text
CONFERÊNCIA DO DIA
QUADRA-01   Tudo certo: 10 pessoas (até 12)
QUADRA-02   LOTADA: 15 pessoas (até 12)
PISCINA-01  Tudo certo: 27 °C (mínimo 26)
PISCINA-02  FRIA: 24 °C (mínimo 26)
PISTA-01    INTERDITADA: 1 de 5 rampas soltas
PLACAR-01   COM DEFEITO: 118 de 120 lâmpadas acesas
```

| Item | Resposta |
|---|---|
| 2 | Só o `Nome` (e a obrigação de se conferir) |
| 3 | O `Limite` da quadra é o **máximo** de pessoas; o da piscina, a temperatura **mínima**. Exemplo: `LimiteDePessoas` e `TemperaturaMinima` |
| 6 | `Pista.cs` (novo) e `Program.cs` |
| Explicação | O placar não é um espaço: ninguém reserva um placar. Ele só cumpre o contrato de se conferir |

#### Parte 2 (CR02) — `Clube_Reservas_solucao`

| Item | Resposta |
|---|---|
| 1 | O **Caio**. As duas linhas: `Serialize` e `WriteAllText` |
| 3 | O Caio volta com `paga: False`. O construtor da `Reserva` não recebia `paga`. Volta do arquivo o que o construtor recebe |
| R1, R2 | As três reservas, iguais nas duas vezes |
| R3 | Aparece `Nara` no lugar de `Lina`: veio do arquivo |
| R4 | `O reservas.json parou na linha 10. Ficou uma cópia em reservas_com_erro.json.` e `0 reservas gravadas.` |
| Depois do R4 | No `reservas_com_erro.json`. O `reservas.json` ficou com `[]` |
| Explicação | No fim, o programa grava a lista vazia por cima. Sem a cópia, as reservas se perdem |

#### Parte 3 (CR03) — `Clube_Diagrama_solucao`

<img src="drawio/Clube_Diagrama_solucao.png" alt="Diagrama do clube resolvido: Quadra e Piscina herdam de Espaco; Espaco com composição para Horario; Time com agregação para Jogador" width="520">

**2.** Os dois erros: em `Horario`, `Livre` é `bool`, e não `string`; em `Time`, falta `+ Incluir(jogador: Jogador)`.

**3.** `Quadra` → `Espaco` e `Piscina` → `Espaco` (`: Espaco`); `Espaco` ◆ `Horario` (`new Horario(...)` dentro do `AbrirHorario`); `Time` ◇ `Jogador` (o `Incluir` recebe o jogador pronto).

**4.** Os jogadores **continuam**: já existiam antes do time. Os horários **somem** com a quadra: ela os criou.

#### Parte 4 (CR04) — `Clube_CodigoSujo_solucao`

```text
INSCRIÇÕES DO MÊS
futsal: 2 inscrições, 140 reais
natação: 2 inscrições, 180 reais
skate: 2 inscrições, 100 reais
Total: 420 reais
```

| O que procurar | O que achar | Um conserto |
|---|---|---|
| Nomes | `l`, `i`, `x`, `y`, `x2`, `y2`, `x3`, `y3` | `inscricoes`, `inscricao`, `inscritos`, `valor` |
| Bloco repetido | Três blocos iguais, um por modalidade | Uma lista de `Modalidade` e um `foreach` |
| Número solto | `70`, `90`, `50` | A `Mensalidade`, dentro da `Modalidade` |

**4.** Agora, **uma** linha: `modalidades.Add(new Modalidade("vôlei", 60));`. Antes, um bloco inteiro de umas onze linhas **e** a linha do total, que é fácil de esquecer.

Aceite `const` para os três preços, ou um método com a modalidade e o preço. São soluções boas, só que não resolvem o vôlei em uma linha.

#### Parte 5 (CR05)

**1.** Fatos: refaz o que a outra escreveu sem perguntar; não divide o teclado; parou de falar; está com o celular na mão. "Mandona" e "preguiçosa" são adjetivos: peça o fato.

**2.** Um exemplo: "Eu queria digitar esta parte. Você pode ir lendo e me avisar se eu errar?"

**3.** Vale um combinado com **quem**, **o quê** e **quando trocam**. "Vamos nos ajudar mais" não é combinado.

## 7. Verifique o que aprendeu (Material Teórico, seção 16)

```text
BICI-01: pronta
PATINETE-02: carregar: bateria em 12%
```

1. As duas linhas acima.
2. Escreve a classe `Skate : Veiculo` e uma linha com o `Receber`. Não abre `Veiculo`, `Bicicleta`, `Patinete` nem `Praca`.
3. ` M Program.cs` e `?? Skate.cs`.
4. Não. Ele pergunta sobre uma **medida** (os pneus), e não sobre o tipo.
5. Agregação. `Receber(Veiculo veiculo)`: o veículo chega pronto.
6. Uma interface, como `IConferivel`, assinada pelo `Veiculo` e pelo `Banco`.
7. Uma vírgula depois do `}` do jogador que era o último.
8. Um exemplo: "O programa parou nesta linha. Vamos ler o erro juntos?"
9. Cada um diz a razão. Se der, testam as duas formas. Se não der, a mais simples de mudar depois. Travou? Chamam alguém.
10. Um exemplo: "Mostra como estão as máquinas da oficina e quem está consertando o quê."
