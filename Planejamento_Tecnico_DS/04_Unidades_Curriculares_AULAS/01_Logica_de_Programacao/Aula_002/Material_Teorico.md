# Aula 2 — Do diagrama ao fluxograma e ao pseudocódigo

**Lógica de Programação e Algoritmos (LOG) · Técnico em Desenvolvimento de Sistemas · SENAI**
Situação de aprendizagem 1 — Fechamento do turno na linha de estampagem

> A Metalúrgica Horizonte, as pessoas e os números deste material são **fictícios**, criados para fins didáticos.

**Nesta aula você vai:**

- reconhecer os três símbolos do fluxograma;
- desenhar um fluxograma no **draw.io**;
- escrever o mesmo algoritmo em **pseudocódigo**, no Bloco de Notas;
- passar do fluxograma para o pseudocódigo, e de volta.

---

## 1. Retomando a Aula 1

Na Aula 1, você montou um **diagrama de passos**: caixas iguais, ligadas por setas, de Início a Fim. Ele mostrava a ordem dos passos, mas não dizia **que tipo** de passo era cada caixa. "Ler as peças produzidas" e "Calcular peças boas" tinham a mesma cara.

Hoje, cada tipo de passo ganha o seu símbolo. O diagrama vira um **fluxograma**.

---

## 2. O que é um fluxograma

**Fluxograma** é o desenho de um algoritmo com **símbolos combinados** e **setas** que mostram o caminho, do Início ao Fim.

Por que símbolos combinados? Pelo mesmo motivo das placas de trânsito: em qualquer cidade, a placa de "pare" tem o mesmo formato, e todo motorista entende. No futebol, o cartão amarelo quer dizer a mesma coisa em qualquer jogo. No fluxograma é igual: quem lê já sabe, pelo formato, se o passo é ler um dado, fazer uma conta ou mostrar um resultado.

---

## 3. Os três símbolos

![Os três símbolos do fluxograma: oval, paralelogramo e retângulo](img/legenda_simbolos.png)

| Símbolo | Nome | Quando usar | Exemplo |
|---|---|---|---|
| Oval | Terminal | Começo e fim do algoritmo | Início · Fim |
| Paralelogramo | Entrada ou saída | Receber um dado (ler) ou mostrar um resultado | Ler os gols marcados · Mostrar o saldo de gols |
| Retângulo | Processo | Fazer uma conta ou uma ação | Calcular saldo = gols marcados − gols sofridos |
| Seta | Fluxo | Ligar um passo ao próximo, na ordem | ↓ |

Regras:

- todo fluxograma tem **um** Início e **um** Fim;
- toda forma tem seta chegando e seta saindo (menos o Início, que só tem saída, e o Fim, que só tem chegada);
- o caminho vai de cima para baixo.

---

## 4. Entrada, processamento e saída

Quase todo algoritmo tem três partes, e os símbolos mostram isso:

| Parte | O que é | No videogame | Na fábrica | Símbolo |
|---|---|---|---|---|
| **Entrada** | Os dados que chegam | Os botões que você aperta no controle | Os números da ficha do turno | Paralelogramo |
| **Processamento** | O que se faz com os dados | O console calcula o que acontece no jogo | As contas do fechamento | Retângulo |
| **Saída** | O resultado | A imagem e o placar na tela | As peças boas e o refugo no relatório | Paralelogramo |

Dica: antes de desenhar, pergunte **o que eu preciso saber** (entradas), **o que eu faço com isso** (processamento) e **o que eu quero mostrar** (saídas).

---

## 5. Exemplos resolvidos: esporte e videogame

Os dois estão prontos no draw.io, na pasta `Atividades/drawio`: `Exemplo_Saldo_de_Gols.drawio` e `Exemplo_Pontuacao_Videogame.drawio`.

| Saldo de gols | Pontuação no videogame |
|---|---|
| ![Fluxograma do saldo de gols](img/exemplo_saldo_de_gols_diagrama.png) | ![Fluxograma da pontuação no videogame](img/exemplo_pontuacao_videogame_diagrama.png) |

Repare: as duas **leituras** são paralelogramos, a **conta** é um retângulo e o **resultado** é outro paralelogramo. As leituras vêm antes da conta, e a conta vem antes de mostrar.

**Teste do saldo de gols:** o time marcou 3 e sofreu 1. Saldo = 3 − 1 = **2**.

---

## 6. Fluxograma no draw.io

O passo a passo, com as telas, está no **Guia do draw.io**, seção 11 (`../Ferramentas/Guia_drawio.pdf`):

- os três símbolos estão no painel **Formas > Geral**;
- os arquivos da aula trazem uma **legenda** com os símbolos prontos: clique, **Ctrl + C**, **Ctrl + V**;
- para trocar um símbolo, insira o novo, apague o antigo e ligue as setas de novo.

---

## 7. Pseudocódigo

**Pseudocódigo** é o algoritmo escrito em texto, com poucas palavras combinadas, quase como uma linguagem de programação, mas em português. É o rascunho do programa: na Aula 3 você começa a escrever programas em C#, e cada linha do pseudocódigo vira uma linha de código.

Nesta aula, você escreve o pseudocódigo no **Bloco de Notas** e salva como arquivo `.txt`.

### Os comandos desta aula

| Comando | O que faz | Símbolo no fluxograma | Exemplo |
|---|---|---|---|
| `algoritmo nome` | Dá um nome ao algoritmo | — | `algoritmo saldo_de_gols` |
| `inicio` | Começo | Oval | `inicio` |
| `leia nome` | Recebe um dado e guarda com esse nome | Paralelogramo | `leia gols_marcados` |
| `nome <- conta` | Faz a conta e guarda o resultado (lê-se "recebe") | Retângulo | `saldo <- gols_marcados - gols_sofridos` |
| `escreva nome` | Mostra um resultado | Paralelogramo | `escreva saldo` |
| `fim` | Fim | Oval | `fim` |

### Regras para os nomes

- sem espaço: use `_` para separar as palavras (`gols_marcados`);
- sem acento e sem ç (`pecas_boas`, e não `peças boas`);
- nomes que dizem o que é o dado (`pecas_refugadas`, e não `x`).

Esses nomes são o começo das **variáveis**, que você vai estudar a fundo na Aula 4.

---

## 8. Do fluxograma ao pseudocódigo

Cada símbolo vira uma linha. Veja o saldo de gols:

| Fluxograma | Pseudocódigo |
|---|---|
| Início | `inicio` |
| Ler os gols marcados | `leia gols_marcados` |
| Ler os gols sofridos | `leia gols_sofridos` |
| Calcular saldo = gols marcados − gols sofridos | `saldo <- gols_marcados - gols_sofridos` |
| Mostrar o saldo de gols | `escreva saldo` |
| Fim | `fim` |

O arquivo completo (`Atividades/pseudocodigo/Exemplo_saldo_de_gols.txt`):

```text
// Exemplo resolvido: saldo de gols (esporte)
algoritmo saldo_de_gols
inicio
    leia gols_marcados
    leia gols_sofridos
    saldo <- gols_marcados - gols_sofridos
    escreva saldo
fim
```

A linha que começa com `//` é um **comentário**: um lembrete para quem lê, que o algoritmo ignora. Os passos entre `inicio` e `fim` ficam com um **recuo** (4 espaços) para mostrar que estão "dentro" do algoritmo.

Mais um exemplo, da fábrica (`Atividades/pseudocodigo/Exemplo_total_dois_turnos.txt`):

```text
// Exemplo resolvido: total de peças de dois turnos (fábrica)
algoritmo total_dois_turnos
inicio
    leia pecas_turno_a
    leia pecas_turno_b
    total <- pecas_turno_a + pecas_turno_b
    escreva total
fim
```

---

## 9. Testando o algoritmo

O teste é o mesmo da Aula 1: siga as linhas com números de exemplo e anote o valor de cada nome.

| Linha | `gols_marcados` | `gols_sofridos` | `saldo` | Tela |
|---|---|---|---|---|
| `leia gols_marcados` | 3 | | | |
| `leia gols_sofridos` | 3 | 1 | | |
| `saldo <- gols_marcados - gols_sofridos` | 3 | 1 | 2 | |
| `escreva saldo` | 3 | 1 | 2 | 2 |

Se uma conta usa um nome que ainda está vazio, há um passo fora de ordem.

---

## 10. Boas práticas e erros comuns

| Erro | Exemplo | Como corrigir |
|---|---|---|
| Símbolo errado | "Ler os gols" num retângulo | Ler e mostrar são **paralelogramos** |
| Seta faltando | Uma forma solta no meio | Toda forma recebe e manda uma seta |
| Conta antes da leitura | `saldo <- ...` antes de `leia gols_sofridos` | Primeiro leia, depois calcule |
| Nome com espaço ou acento | `leia peças boas` | `leia pecas_boas` |
| Pseudocódigo diferente do fluxograma | Um passo a mais num dos dois | Confira linha por símbolo |

---

## 11. Onde isso aparece na indústria

- **Fluxogramas de processo:** as empresas desenham assim o caminho de uma peça, de uma ordem de compra ou de uma inspeção.
- **Procedimentos:** instruções de trabalho muitas vezes vêm com um fluxograma, para que todos os turnos sigam o mesmo caminho.
- **Desenvolvimento de sistemas:** antes de programar, a equipe desenha o fluxograma e escreve o pseudocódigo para combinar a solução com quem pediu o sistema. É o que você faz hoje com o fechamento do turno.

---

## 12. Resumo

- **Fluxograma** é o algoritmo desenhado com símbolos combinados: oval (Início/Fim), paralelogramo (entrada e saída), retângulo (processo) e setas.
- **Entrada, processamento e saída:** o que eu preciso saber, o que eu faço com isso, o que eu mostro.
- **Pseudocódigo** é o mesmo algoritmo em texto: `leia`, `<-` e `escreva`, entre `inicio` e `fim`.
- Cada símbolo do fluxograma vira uma linha do pseudocódigo.

## 13. Palavras novas

| Palavra | Significado |
|---|---|
| Fluxograma | Desenho do algoritmo com símbolos combinados e setas. |
| Terminal | Símbolo oval de Início e Fim. |
| Entrada | Dado que o algoritmo recebe. |
| Processamento | O que o algoritmo faz com os dados. |
| Saída | Resultado que o algoritmo mostra. |
| Pseudocódigo | O algoritmo escrito em texto, com comandos combinados. |
| Comentário | Linha começando com `//`, só para quem lê. |

## 14. Verifique o que aprendeu

Responda no caderno. A correção é feita com o docente.

1. Qual símbolo você usa para "Ler as peças refugadas"? E para "Calcular o total"?
2. No videogame, o que é entrada, o que é processamento e o que é saída?
3. Escreva em pseudocódigo: ler a idade de uma pessoa e mostrar a idade que ela terá daqui a 5 anos.
4. Por que o nome `peças boas` não serve no pseudocódigo? Como fica certo?

## Para saber mais

- MANZANO, J. A. N. G.; OLIVEIRA, J. F. *Algoritmos: lógica para desenvolvimento de programação de computadores*. São Paulo: Érica, 2011. Referência complementar da UC (Plano de Curso, p. 31). Consulte na biblioteca da escola.
- PASCHOALINI, Glauber R. *Princípios de lógica de programação*. São Paulo: Editora SENAI, 2017. Referência básica da UC (Plano de Curso, p. 31).
- DRAW.IO. *Draw a basic flow chart in draw.io* (em inglês). Disponível em: <https://www.drawio.com/doc/getting-started-basic-flow-chart>. Acesso em: 17 dez. 2026.
- Guia do draw.io desta unidade, seção 11: `../Ferramentas/Guia_drawio.pdf`.
