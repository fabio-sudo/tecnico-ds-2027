# Gabarito — Aula 6 (BE-A006) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> - As telas e as mensagens são de execuções reais, de 25/12/2026, com o .NET SDK 10.0.100 (`_fontes/codigo_be_a006.py`).
> - Foram testados 82 programas. 71 compilaram; 11 não compilam, de propósito.
>
> Programas prontos: pasta `Codigo` (os turnos X e Y, a AT06 e a recuperação).

---

## 1. AT01 — Que nível é este código?

| Carta | O nome explica? | O método é curto? | Um assunto por classe? | Nível | A linha que prova |
|---|---|---|---|---|---|
| **A** | Sim | Sim | **Não** | **2** | `public int Bateria { get; private set; }`, dentro da classe `Jogador` |
| **B** | Sim | Sim | Sim | **4** | `const int GastoPorPartida = 15;` ou `public Controle Controle { get; private set; }` |
| **C** | **Não** | **Não** | **Não** | **1** | `class Coisa`, `N`, `B`, ou o `if (B < 15)` repetido |
| **D** | Com deslizes | Sim | Sim | **3** | `Controle c1 = new Controle(100);` ou `if (Bateria < 15)` |

- **A confusão esperada é entre A e D.** O código da A parece mais limpo: os nomes são ótimos, e o número tem nome. Pergunte: "se o Caio pegar o controle da Lia, a bateria vem junto?". Na A, não vem: a bateria está grudada no jogador.
- **O deslize da D é pequeno:** troca-se em um minuto. O problema da A exige uma classe nova.
- **Na C, o método faz tudo:** gasta, gasta de novo e escreve na tela.

**Depois do jogo**

1. Na B, **uma** linha: a do `const`. Na D, **duas**: a do `if` e a da conta. (Na A, uma. Na C, quatro.)
2. **Na B e na D.** Nelas, o controle é uma ficha própria, e os dois jogadores guardam a mesma. Teste executado, com uma partida de cada um:

| Carta | A tela | Quer dizer |
|---|---|---|
| A | `Caio: bateria em 85%` e `Lia: bateria em 85%` | Duas baterias diferentes |
| B | `Caio: bateria em 70%` e `Lia: bateria em 70%` | A mesma bateria, gasta duas vezes |

## 2. AT02 — O último ajuste

Resposta pessoal. No projeto de referência, o número `150` aparece **uma vez**: em `const int TemperaturaMaxima = 150;`.

| Deslize comum | O ajuste |
|---|---|
| `150` escrito dentro do `if` ou da mensagem | Usar o `const` no lugar |
| Um contador chamado `c` ou `x` | `emManutencao` (**Ctrl + R, Ctrl + R** troca em todos os lugares) |
| Uma variável `m1`, `p2` | O nome da máquina: `prensa02` |
| A mesma conta no `Program.cs` e na classe | Ficar só com a da classe |

Um exemplo de commit de ajuste: `Ajuste: o contador ganhou um nome que explica`.

**Se o ajuste mudou o nome de um dado, de um método ou de uma classe,** o diagrama também muda. Se mudou só uma variável do `Program.cs`, não.

## 3. AT03 — A minha conferência

| Caso | Espero | O que aparece no projeto de referência |
|---|---|---|
| 1 | N | CS0272, com `Maquina.LimiteDeTemperatura` |
| 2 | N | CS0272, com `Maquina.Status` |
| 3 | R | `Limite inválido na PRENSA-02: -300 °C. Use de 1 a 150.` |
| 4 | R | `Limite inválido na PRENSA-08: 2012 °C. Use de 1 a 150.` |
| 5 | R | `Leitura inválida na PRENSA-02: 900 °C. Use de 0 a 150.` |
| 6 | R | `Leitura inválida na PRENSA-02: -1 °C. Use de 0 a 150.` |
| 7 | **A** | `0 °C`, `Dentro do limite` |
| 8 | **A** | `150 °C`, `ACIMA DO LIMITE` |
| 9 | R | `Leitura inválida na PRENSA-02: 151 °C. Use de 0 a 150.` |
| 10 | N | CS0272, com `OrdemDeServico.Status` |
| 11 | R | `A ordem 103 está Aberta. Só uma ordem Em andamento pode ser concluída.` |
| 12 | R | `Falta o técnico da ordem 103. Diga quem vai fazer o serviço.` |
| 13 | R | `A ordem 101 está Concluída. Só uma ordem Aberta pode ser iniciada.` |
| 14 | **A** | A ordem 103 passa a `Em andamento`, com `Carla Dias` |

**A contagem do diagrama:** dados da `Maquina`, 6 (com o `const`); métodos da `Maquina`, 6 (com o construtor); dados da `OrdemDeServico`, 5; métodos da `OrdemDeServico`, 4 (com o construtor). Um projeto com um método a mais tem outros números. O que conta é código e diagrama iguais.

## 4. AT04 — O VAR

| Anotação que não ajuda | Anotação que ajuda |
|---|---|
| "O status está errado" | "Pus `ordem103.Concluir();`. A tabela mostrou a 103 Concluída, sem técnico" |
| "Falta coisa no diagrama" | "No código da `Maquina` há `VoltarAOperar()`. Não achei na caixa" |
| "Funcionou tudo" | "Casos 5, 9, 13 e 14: os três primeiros recusaram, e o 14 foi aceito" |

**Se o VAR não achou nada,** a folha com quatro casos escritos já é uma conferência bem-feita.

## 5. AT05 — A prova prática

### Parte A

As telas dos dois turnos estão nos Critérios, seção 2.

**Item 1, a linha esperada**

| Cartão | Máquina | Limite | Ano | Leitura | Situação | Status |
|---|---|---|---|---|---|---|
| X | PRENSA-11 | 85 °C | 2021 | 85 °C | Dentro do limite | Operando |
| Y | PRENSA-12 | 75 °C | 2023 | 75 °C | Dentro do limite | Operando |

**Item 2, o que entra no `Program.cs`, turno X**

```csharp
Maquina prensa11 = new Maquina("PRENSA-11", 85, 2021);

prensa11.RegistrarLeitura(85);
prensa02.EnviarParaManutencao();

Maquina[] maquinas = { prensa02, prensa05, prensa08, prensa11 };

OrdemDeServico ordem104 = new OrdemDeServico(104, prensa11, "Instalar a grade de proteção");

ordem104.Iniciar("Carla Dias");
ordem102.Concluir();

OrdemDeServico[] ordens = { ordem101, ordem102, ordem103, ordem104 };
```

No turno Y, muda isto:

```csharp
Maquina prensa12 = new Maquina("PRENSA-12", 75, 2023);

prensa12.RegistrarLeitura(75);
prensa05.EnviarParaManutencao();

OrdemDeServico ordem104 = new OrdemDeServico(104, prensa12, "Trocar a mangueira de óleo");

ordem104.Iniciar("Davi Reis");
ordem103.Iniciar("Carla Dias");
```

**Item 5.** A máquina aparece em **quatro** linhas: onde é criada, onde recebe a leitura, no vetor e na ordem 104. Quem responde "três" (criar, usar e pôr no vetor) contou os três passos: aceite.

**Quem só tem a `Maquina`:** a tela tem só a primeira tabela, e o P4 e o P5 não se aplicam. CR01 "não atende".

### Parte B

A tabela dos resultados está nos Critérios, seção 2. Em resumo:

| | P1 | P2 | P3 | P4 | P5 | P6 |
|---|---|---|---|---|---|---|
| X e Y | Recusa | **Aceita** | Recusa | Recusa | Recusa | Não compila |

- **O P2 é o que mais engana.** No X, 150 °C é o máximo do sensor: a leitura entra, e a máquina avisa `ACIMA DO LIMITE`. No Y, 0 °C é o mínimo e também entra.
- Quando o programa recusa, ele **para**. No P1 e no P3, nenhuma tabela aparece. No P4 e no P5, aparece só a das máquinas, porque a linha de teste vem depois dela. É o esperado.

### Parte C

**1. Os dados que já existem**

| Dado | Classe | Uma explicação completa |
|---|---|---|
| O limite de temperatura | `Maquina` | Vem da placa e não muda de um serviço para outro. Na ordem, seria copiado em cada uma, e as cópias poderiam ficar diferentes |
| O técnico | `OrdemDeServico` | Cada serviço tem o seu. Na máquina, só caberia um nome, e o da ordem anterior seria apagado |
| O serviço a fazer | `OrdemDeServico` | Uma máquina pode ter vários serviços |

**2. Os dados novos**

| Dado | Onde | Por quê |
|---|---|---|
| O fabricante da máquina | `Maquina` | Está na placa e não muda |
| O dia em que o serviço terminou | `OrdemDeServico` | Cada ordem tem o seu |
| O telefone do técnico | **Em nenhuma das duas:** numa classe `Tecnico` | É da pessoa. Se a Carla tem três ordens, o telefone dela ficaria escrito três vezes |

- **Quem põe o telefone na ordem** seguiu um raciocínio: "o técnico está lá". Pergunte: "a Carla trocou de número e tem três ordens. Em quantos lugares você muda?". Quem percebe a partir da pergunta pode ficar no nível 3 (Critérios, seção 5).
- **O nome da classe não importa:** `Tecnico`, `Pessoa` ou `Funcionario`.
- Esta resposta é um gancho para a SA2: um objeto guarda outros objetos.

**3. A linha que protege:** `if (temperatura < 0 || temperatura > TemperaturaMaxima)`. Sem ela, a tabela mostraria a leitura absurda, como `-5 °C` com a situação `Dentro do limite`. Aceite também a linha do `throw`.

### Parte D

| Item | No projeto de referência |
|---|---|
| D1 Classes e listas | 4 (2 classes e 2 listas) |
| D2 Dados da `Maquina` | 6 |
| D2 Dados da `OrdemDeServico` | 5 |
| D3 Métodos da `Maquina` | 6 |
| D3 Métodos da `OrdemDeServico` | 4 |
| D4 Linhas com `-` | 1 (`TemperaturaMaxima`) |
| D5 Valores das listas | 5 (2 e 3) |
| D6 | Sai de `OrdemDeServico` e chega em `Maquina` |

Os quatro comandos e o que o Git respondeu no teste, com um repositório neste computador:

```text
> git status
Changes not staged for commit:
        modified:   Program.cs

> git add .

> git commit -m "Versão entregue da SA1"
[main d813418] Versão entregue da SA1
 1 file changed, 11 insertions(+), 2 deletions(-)

> git push
   01bb090..d813418  main -> main
```

O código do commit é outro em cada computador.

### As perguntas da conversa

| Pergunta | O que se espera |
|---|---|
| "O sensor novo mede até 200 °C. O que você muda? Em quantos lugares?" | O valor do `const`: **um** lugar no código. No diagrama, a mesma linha. Quem tem `150` solto descobre ali o próprio deslize |
| "Por que a `Maquina` não tem um método `Concluir`?" | Quem conclui é a ordem. A máquina continua existindo |
| "Se eu puser o técnico na `Maquina`, o que acontece quando ela tiver duas ordens?" | O segundo nome apaga o primeiro |
| "Mostre a linha do diagrama que diz que ninguém grava o limite de fora." | **Não há.** O `+` diz que dá para ler; a recusa só aparece no código (Aula 5, seção 6). Use só com quem está no nível 4 |

## 6. AT06 — A música pulada

Solução: `Codigo/AT06_Playlist_solucao`, com o diagrama.

1. O status que falta: `Pulada`.
2. O método:

```csharp
public void Pular()
{
    if (Status != StatusDaMusica.NaFila)
    {
        throw new InvalidOperationException($"A música {Titulo} está {Status}. Só dá para pular uma música NaFila.");
    }

    Status = StatusDaMusica.Pulada;
}
```

3. A segunda linha: `Quilômetro Cinco (Nina Prado): Pulada`.
4. As recusas:
    - tocada: `A música Primeira Volta está Tocada. Só dá para pular uma música NaFila.`
    - tocando: `A música Última Subida está Tocando. Só dá para pular uma música NaFila.`
5. No diagrama, **duas** linhas: `Pulada`, na lista, e `+ Pular()`, na classe `Musica`.

Quem escreve o método antes de acrescentar o valor na lista vê o erro CS0117: `"StatusDaMusica" não contém uma definição para "Pulada"`.

## 7. AT07 — Apoio

As respostas são as da AT05. No Passo 5:

- o limite fica na máquina porque está na placa e vale para todos os serviços;
- o técnico fica na ordem porque cada serviço tem o seu;
- se a ordem 101 for apagada, somem o número, o serviço, o técnico e o status dela. O limite, o ano e a leitura da máquina continuam.

## 8. Erros típicos, testados

**Na Parte A**

| O que aconteceu | A tela ou a mensagem | A pergunta que ajuda |
|---|---|---|
| Esqueceu de pôr a máquina no vetor | A PRENSA-11 **não aparece** na primeira tabela, mas aparece na ordem 104 | "Quem o laço percorre?" |
| Escreveu a ordem antes de criar a máquina | CS0103: `O nome "prensa11" não existe no contexto atual` | "Em que linha ela nasce?" |
| Esqueceu a leitura | `0 °C` | "Quem disse para a máquina que são 85?" |
| Passou o nome no lugar da máquina | CS1503: `Argumento 2: não é possível converter de "string" para "SA1_CadastroDaOficina.Maquinas.Maquina"` | "A ordem guarda o nome ou a ficha?" |
| Esqueceu o `Iniciar` da ordem 104 | `Aberta`, sem técnico | "Quem começou o serviço?" |
| Usou `>=` na situação | `85 °C` com `ACIMA DO LIMITE` | "85 é maior que 85?" |
| Trocou o limite pelo ano | A máquina recusa: o limite seria 2021 | "Qual é a ordem dos dados no construtor?" |

**Nas classes:** a tabela dos Critérios, seção 2, mostra que teste percebe cada erro.

**Na demonstração do controle (E3)**

| Teste | Antes da correção | Depois |
|---|---|---|
| C1 `azul.Bateria = 100;` | CS0272, com `Controle.Bateria` | Igual |
| C2 `new Controle(120)` | **Nenhuma mensagem:** a tela sai inteira | `Bateria inválida: 120%. Use de 0 a 100.` |
| C3 `azul.Carregar();` | `Lia: controle com 100% de bateria` | Igual |
| C4 `caio.Controle.Jogar();` | `Só 5% de bateria. Uma partida gasta 15%.` | Igual |

A linha que falta no diagrama da demonstração é `+ Carregar()`.

## 9. Recuperação — A loja de jogos

Folha do aluno: `../../Avaliacao/Recuperacao_SA1_Loja_de_Jogos.md`. Soluções em `Codigo/Recuperacao`.

A tela é a mesma nas Partes 1, 2 e 4:

```text
LOJA DE JOGOS
Jogo               Preço   Caixas
Corrida na Lua  R$  120        3
Vila dos Robôs  R$   90        0
Copa do Quintal R$  150        2

PEDIDOS
Pedido  Cliente  Jogo            Status
1       Rita     Corrida na Lua  Entregue
2       Ivo      Copa do Quintal Aberto
```

**Parte 1:** `Loja_Parte1_solucao`. A corrida nasce com **4** caixas, e a venda deixa 3.

**Parte 2:** `Loja_Parte2_solucao`.

| Teste | Resultado certo | O que aparece |
|---|---|---|
| R1 | Não compila | CS0272, com `Jogo.Preco` |
| R2 | Recusa | `Preço inválido em Jogo de teste: R$ 0. Use de 1 a 500.` |
| R3 | **Aceita** | A tela de sempre |
| R4 | Recusa | `Preço inválido em Jogo de teste: R$ 501. Use de 1 a 500.` |
| R5 | Recusa | `Não há caixa de Vila dos Robôs para vender.` Sem a proteção, a tabela mostra `-1` |
| R6 | Recusa | `O pedido 1 está Entregue. Só dá para entregar um pedido Aberto.` |
| R7 | Recusa | `O pedido 1 está Entregue. Só dá para cancelar um pedido Aberto.` |
| R8 | **Aceita** | O pedido 2 passa a `Cancelado` |

As palavras das mensagens podem ser outras. O que conta é recusar.

**Parte 3:** `Loja_Diagrama_solucao.drawio`. A seta sai de `Pedido` e chega em `Jogo`.

<img src="Codigo/Recuperacao/Loja_Diagrama_solucao.png" alt="Diagrama da loja: a classe Pedido, com a seta para a classe Jogo, e a lista StatusDoPedido" width="520">

**Parte 4:** os deslizes são `C`, `T`, `P`, `Q`, `N`, `L`, `S`, `F`, `a`, `b`, `d` e `x`; o `500` solto; a mensagem `"Erro"`; uma classe com dois assuntos (o jogo e o pedido); e um método que faz duas coisas (tira a caixa e entrega). O resultado esperado se parece com `Loja_Parte2_solucao`. Quem arruma os nomes e o `500`, mas deixa um assunto só, chega ao nível 2.

**Parte 5**

| Dado | Onde | Por quê |
|---|---|---|
| A idade mínima para jogar | `Jogo` | Vale para todas as caixas do jogo |
| O dia da entrega | `Pedido` | Cada pedido tem o seu |
| O telefone do cliente | Em nenhuma das duas: numa classe `Cliente` | A Rita pode fazer vários pedidos |
| O preço que a Rita pagou | `Pedido` | Se o preço do jogo mudar amanhã, o que ela pagou não muda |

O último é o mais difícil. Quem responde `Jogo` ainda pode atender: pergunte "a loja aumentou o preço hoje. Quanto a Rita pagou ontem?".

**O pedido guarda a ficha do jogo** porque, com a ficha, ele alcança o título, o preço e as caixas, e ninguém digita o título de novo.

## 10. Verificação do Material Teórico (seção 13)

1. **Nível 2.** Falta a terceira regra: a bateria é do controle.
2. O programa compila e executa, e a Nina **não aparece** na tela. Nenhuma mensagem avisa.
3. Um valor do meio não testa a fronteira. Os testes são **-1, 0, 100 e 101**: os dois de fora recusam, e os dois de dentro entram.
4. `Só 5% de bateria. Uma partida gasta 15%.` O programa para antes de mostrar a tela.
5. A linha `+ Carregar()`, na parte de baixo da caixa `Controle`, e a imagem exportada de novo.
6. Por exemplo: "Criei um controle com 120%. O programa não recusou, e a tela apareceu inteira."
7. A cor: `Controle`. O recorde: `Jogador`. O nome do jogo: em nenhuma das duas; seria de uma classe `Partida` ou `Jogo`.
8. Um lugar no código (o `const`) e um no diagrama (a mesma linha, com o valor novo). Depois, a imagem e os testes da fronteira: agora são 200 e 201.
