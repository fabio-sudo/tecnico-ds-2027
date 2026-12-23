# LOG-A011 — Vetores: as leituras do turno

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 23/12/2026 · **Validação:** aprovada pelo docente responsável em 23/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
>
> **Base:**
>
> - Plano de ensino de LOG v0.2, aprovado em 15/12/2026.
> - LOG-SA3, aprovada em 15/12/2026.
> - Aulas 1 a 10 aprovadas (de 17/12 a 23/12/2026).
>
> **Formato autorizado pelo docente em 23/12/2026 ("Pode começar"):**
>
> - a aula começa pela devolutiva da Etapa 1 e pela pergunta que ficou aberta: "quais foram as leituras, uma por uma?";
> - o vetor é apresentado no papel, como uma **fileira de armários numerados**, e depois num **jogo com cartões**;
> - treino com **esporte e videogame**; depois, a prensa P-07;
> - a **posição que não existe** é provocada de propósito, para ler a mensagem do programa;
> - **mudança em relação ao plano de ensino:** a linha LOG-A011 pede "funções de estatística com vetores". Criar métodos só aparece na Aula 14. Hoje as contas são feitas direto no programa; na Aula 14, elas viram métodos.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A011 |
| Número da aula | 11 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 19/04/2027 (segunda-feira) no cronograma mestre (ENC-0053). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 41,25 h de 75 h (55 %) |
| Tema | Vetores: as leituras do turno |
| Situação de aprendizagem | LOG-SA3 — Monitor de turno: histórico de leituras das prensas. **Aula 3 de 8 da SA** (Aulas 9 a 16): primeira metade da Etapa 2, que é entregue na Aula 12 (LOG-SA3, seções 10 e 13). |
| Pré-requisitos | Aula 7: a faixa ATENÇÃO da P-07. Aula 9: o menu do Monitor de Turno. Aula 10: o laço `for`, o contador, o acumulador, o maior valor e a recusa. |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; Git para Windows e Terminal do Windows (PowerShell); cartões de papel, uma folha por equipe; os quadros dos grupos; caderno impresso; a folha do portfólio com a devolutiva. A confirmação dos softwares do laboratório com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **explicar** a diferença entre posição e valor e dizer qual é a primeira e a última posição de um vetor;
- **criar** um vetor em C#, com os valores prontos ou com o tamanho, e **guardar** nele o que o usuário digita;
- **percorrer** o vetor com `for` para mostrar, somar, contar e achar o maior e o menor valor;
- **interpretar** a mensagem `IndexOutOfRangeException` e corrigir a causa;
- **guardar as leituras do turno** da P-07 num vetor, mostrar uma por uma e contar os alertas.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB10 | Utilizar vetores e matrizes na elaboração do programa | PC p. 30 | O vetor em todas as atividades. A matriz é da Aula 12 |
| LOG-CB03 | Criar estruturas de repetição para executar um conjunto de instruções várias vezes | PC p. 29 | O `for` que percorre o vetor; o `while` que recusa a quantidade e o número do jogo |

São as duas capacidades da linha LOG-A011 do plano de ensino aprovado. São retomadas, sem conteúdo novo:

- LOG-CB06 — Utilizar operadores aritméticos para realizar cálculos em expressões numéricas (PC p. 29): a soma, a média e os contadores;
- LOG-CB08 — Utilizar estruturas condicionais para executar instruções com base em uma condição (PC p. 29): o alerta e o maior valor;
- LOG-CB14 (PC p. 30): o terceiro commit no repositório da SA3.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 3.6 | Vetores | PC p. 30 | Desenvolvido: posição, valor e tamanho; criar, guardar, mudar e percorrer; dois vetores com a mesma posição, na atividade complementar |
| 3.5.1 | Contador (for) | PC p. 30 | Retomado: o `for` que começa em 0 e vai até antes do tamanho |

**Fora do recorte de hoje:** 3.7 Matrizes, que é da Aula 12. O `foreach`, o `break`, o `continue`, a classe `List` e os métodos prontos, como `Max()` e `Average()`, não aparecem na ementa e não são ensinados. Os métodos criados pelo aluno entram na Aula 14, como meio para o código limpo (LOG-SA3, seção 17).

### Capacidades socioemocionais

**LOG-CS04 — Demonstrar autonomia** (PC p. 30), capacidade socioemocional da SA3.

- Critério gradual LOG-SA3-CR06: "Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis)."
- **Hoje: terceira observação, sem nível.** O aluno usa a devolutiva do portfólio para fazer o próprio ajuste e um exemplo resolvido (as voltas da corrida) para resolver um problema parecido.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Raciocínio Lógico e Análise de Dados | A lista das leituras e a contagem dos alertas. Na E6, a pergunta "dois turnos com a mesma média podem ser diferentes?" |
| Planejamento e Organização do Trabalho | O quadro da SA3 (E1 e E7); o ajuste da etapa anterior feito antes de começar a nova |
| Relações Socioprofissionais | O jogo em que cada pessoa é uma parte do vetor (AT02); a apresentação do programa a um colega (E7) |

O tema Cidadania e Ética está proposto para as Aulas 13, 15 e 18.

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: ficar em pé, lado a lado, e levantar o cartão | Mobilidade, movimento das mãos, visão ou audição | Fazer a fileira com os cartões sobre a mesa e apontar ou falar a posição; dar o sinal com a voz e com a mão; ler o programa do slide em voz alta |
| AT01 e AT04: preencher tabelas à mão | Coordenação motora | Preencher no computador ou responder falando, com um colega anotando |
| ALERTA na lista das leituras | Daltonismo | O alerta é uma **palavra**, e não uma cor |
| A mensagem da exceção está em inglês | Quem não lê inglês | A tradução está no Material Teórico, seção 10, e no slide 32 |
| Letra pequena no projetor e no Visual Studio | Baixa visão | Entregar o PDF dos slides antes; aumentar o zoom do editor (Ctrl + roda do mouse) |
| AT05: 70 minutos de trabalho individual | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo; combinar a entrega para o início da Aula 12 |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - A recusa de uma posição ou de uma quantidade impossível é um cuidado de **robustez**: o programa não para no meio.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - Hoje entram a **depuração** (ler a exceção) e o **versionamento**.
- **Objetivo da UC** (PC p. 29): "desenvolver algoritmos, por meio de lógica de programação e versionamento, para resolução de problemas".
- **Na indústria:** históricos de sensores, contagem de alarmes e rastreabilidade do pico (Material Teórico, seção 13).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 29-30 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Projeto: etapas, entregas e prazos espaçados, acompanhamento | MSEP p. 118 |
| Exposição dialogada, atividade prática, trabalho em grupo | MSEP p. 121 |
| Gameficação: o jogo "o vetor humano" (AT02) | MSEP p. 123 |
| Funções da avaliação (formativa) | MSEP p. 125 |
| Instrumentos: ficha de observação, portfólio, autoavaliação | MSEP p. 127, 128 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157-158 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E4 e E5.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+15 | 15 | Devolutiva da Etapa 1 (5); a frase com mais vermelhos e a pergunta que ficou (3); o quadro da SA3 (4); pasta `LOG\Aula11` e arquivos (3) | Feedback individual e coletivo |
| E2 | T+15 a T+45 | 30 | E se fossem 24 armários? (3); os armários numerados (5); AT01, os baús do jogo (12); demonstração: de cinco variáveis para um vetor (10) | Exposição dialogada com demonstração; atividade prática |
| E3 | T+45 a T+65 | 20 | AT02, o jogo "o vetor humano" (20) | **Gameficação** (trabalho em grupo) |
| E4 | T+65 a T+105 | 40 | AT03, os gols jogo a jogo: guardar, mostrar, consultar e errar de propósito (40) | Atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+105 a T+130 | 25 | AT04, o ranking da rodada: o maior valor e a posição dele (25) | Atividade prática guiada |
| E6 | T+130 a T+210 | 80 | O que o Monitor faz hoje (3); o exemplo das voltas da corrida (7); AT05, as leituras do turno (70) | Projeto; atividade prática individual com mediação (desafio) |
| E7 | T+210 a T+225 | 15 | Mostrar a um colega (4); quadro (4); semáforo (4); próxima aula (3) | Trabalho em dupla; autoavaliação |

**Conferência do tempo:** 15 + 30 + 20 + 40 + 25 + 80 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- posição, valor, percorrer e procurar no vetor, nos treinos (E2 a E5): 115 min;
- projeto: as leituras do turno (E6): 80 min;
- devolutiva, retomada e fechamento (E1 e E7): 30 min.

### E1 — Devolutiva e a pergunta que ficou (T+0 a T+15, 15 min)

- **Docente:**
    - devolve a folha do portfólio, com a devolutiva da Etapa 1, e dá tempo para a leitura silenciosa (5 min);
    - retoma a frase do semáforo da Aula 10 com mais vermelhos e refaz a pergunta: "quais foram as leituras, uma por uma?" (3 min);
    - pede que os grupos atualizem o quadro com os cartões de hoje (4 min);
    - pede a pasta `LOG\Aula11` com os arquivos da aula; quem não tem a Etapa 1 funcionando recebe o ponto de partida (3 min).
- **Alunos:** leem a devolutiva e escolhem o que ajustar; atualizam o quadro; criam a pasta e copiam os arquivos.
- **Recursos:** slides 1 a 7; folhas do portfólio; quadros da SA3; `Material_do_Docente/PontoDePartida_Etapa1`.
- **Resultado esperado:** cada aluno sabe dizer o ajuste que vai fazer na Parte A da AT05, e todos têm uma Etapa 1 que executa.

### E2 — A fileira de armários (T+15 a T+45, 30 min)

- **Docente:**
    - mostra o programa das cinco camisas e pergunta: "e se fossem 24?" (3 min);
    - desenha os armários numerados e separa posição de valor (5 min);
    - conduz a **AT01**, os baús do jogo (12 min: Parte A 6, Parte B 3, Parte C 3);
    - **demonstra** no Visual Studio, com o `Demonstracao_Camisas`: troca as cinco variáveis por um vetor e as cinco mensagens por um `for` (10 min).
- **Alunos:** respondem o que há em cada posição; mudam os valores dos baús; preenchem a tabela do laço.
- **Recursos:** slides 8 a 17; caderno (AT01); `Material_do_Docente/Demonstracao_Camisas`; Material Teórico, seções 2 a 6.
- **Resultado esperado:** a maioria responde que `moedas[0]` é 15, que a última posição é a 5 e que `moedas[6]` não existe.

### E3 — Jogo: o vetor humano (T+45 a T+65, 20 min)

- **Docente:** distribui os cartões e explica as regras (3 min); conduz a rodada 1 como treino e as rodadas 2 a 5 valendo pontos (15 min); fecha com o que cada rodada mostrou (2 min).
- **Alunos:** em equipes de 4, cada um é uma posição, com um valor. Ao sinal, levanta o cartão quem foi chamado pelo programa.
- **Recursos:** slides 18 a 25; `Atividades/Cartoes_AT02.pdf`, uma folha por equipe; caderno (AT02); placar no quadro.
- **Resultado esperado:** a maioria das equipes faz pelo menos 5 dos 8 pontos e explica a rodada 4 (`pontos[1] + 2` não é `pontos[3]`).

### E4 — Os gols jogo a jogo (T+65 a T+105, 40 min)

- **Docente:** conduz a **AT03** fazendo junto: o programa que esquece (4 min); criar o vetor e guardar (12 min); mostrar um por um (8 min); consultar um jogo (6 min); pedir o jogo 5, ler a exceção e escrever a recusa (10 min).
- **Alunos:** fazem a AT03 passo a passo e leem a mensagem do Visual Studio.
- **Recursos:** slides 26 a 32; `Codigo_Fonte/AT03_GolsJogoAJogo`; Guia do Visual Studio, seção 16; Material Teórico, seções 5 a 7 e 10.
- **Resultado esperado:** com 2, 0, 3 e 1, a lista certa; a consulta do jogo 3 mostra 3 gols; os números 5 e 0 são recusados.

### Intervalo (15 min, não letivo)

O slide 33 fica na tela.

### E5 — O ranking da rodada (T+105 a T+130, 25 min)

- **Docente:** conduz a **AT04**: papel (7 min); executar o ponto de partida (3 min); escrever o código (9 min); testar (4 min); "por que o `for` funcionou sem mudar?" (2 min).
- **Alunos:** preenchem a tabela; escrevem os dois `if`; testam com três vetores de tamanhos diferentes.
- **Recursos:** slides 34 a 37; `Codigo_Fonte/AT04_RankingDaRodada`; Material Teórico, seções 8 e 9.
- **Resultado esperado:** teste 1, 2500 na partida 3 e 2 partidas boas; teste 2, 3000 na partida 1 e 1; teste 3, 2000 na partida 2 e 2.

### E6 — As leituras do turno (T+130 a T+210, 80 min)

- **Docente:**
    - mostra as telas esperadas e pergunta: "dois turnos com a mesma média podem ser diferentes?" (3 min);
    - apresenta o exemplo das voltas da corrida e a correspondência com o Monitor (7 min);
    - acompanha a **AT05**: dá o visto do ajuste da Etapa 1 na Parte A, confere V1 a V6 quando o aluno chama e indica a AT07 a quem travar (70 min: Parte A 6, Parte B 20, Parte C 14, Parte D 17, Parte E 8, conferência 5).
- **Alunos:** fazem o ajuste; guardam as leituras no vetor; criam a opção 3; levam as contas para a opção 2; fazem os quatro testes; gravam o commit; preenchem o registro de decisões.
- **Recursos:** slides 38 a 46; `Codigo_Fonte/Exemplo_VoltasDaCorrida`; Material Teórico, seções 9 a 12; Guia do Git, seção 20; AT06; AT07.
- **Resultado esperado:** a maioria chega à Parte E, com os quatro testes certos e pelo menos 3 commits no repositório da SA3.

### E7 — Fechamento (T+210 a T+225, 15 min)

- **Docente:**
    - pede que cada um mostre o programa a um colega: um registra as leituras, o outro escolhe a opção 3 e explica o que vê (4 min);
    - pede que os grupos atualizem o quadro (4 min);
    - aplica o semáforo (4 min);
    - apresenta a Aula 12: matrizes, com várias máquinas e várias horas (3 min).
- **Alunos:** mostram o programa; movem os cartões; marcam o semáforo.
- **Recursos:** slides 47 a 50; quadros; caderno (semáforo).
- **Resultado esperado:** o semáforo recolhido e o quadro com o que falta para a Etapa 2. **Não há folha nova do portfólio hoje:** a Etapa 2 é preenchida na Aula 12.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 16 seções curtas:

1. retomada;
2. uma variável para cada valor?;
3. o vetor: uma fileira de armários numerados;
4. posição não é valor;
5. dois jeitos de criar um vetor;
6. percorrer o vetor com o `for`, com o exemplo resolvido das camisas;
7. o computador conta do 0; as pessoas, do 1;
8. contar com o vetor, com o exemplo resolvido dos passos da semana;
9. ler, guardar, mostrar e procurar, com o exemplo resolvido das voltas da corrida;
10. a posição que não existe;
11. as leituras do turno;
12. erros comuns, com os testes reais;
13. indústria;
14. resumo;
15. palavras novas;
16. verificação.

O fluxograma é um arquivo real do draw.io, exportado como imagem. As saídas do console são as das execuções reais. A tela da exceção é uma captura real do Visual Studio.

**Guia da ferramenta (seção nova, acrescentada sem mudar as anteriores):**

- `../Ferramentas/Guia_Visual_Studio.md`, seção 16: a posição que não existe e como ler a exceção, com uma tela real.

**Apresentação:** `Apresentacao.pptx`, 50 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem as respostas das atividades nem o código pronto da AT05: isso fica nas anotações e no gabarito.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10. |
| Como criar o projeto | O projeto da demonstração já vem pronto: `Material_do_Docente/Demonstracao_Camisas`. O docente copia a pasta para `LOG\Demonstracao` e abre o projeto (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 3, E2 ("Demonstração — As camisas do vestiário"). |
| Código-fonte completo | Abaixo. Os exemplos prontos estão em `Codigo_Fonte/Exemplo_CamisasSemVetor` e `Codigo_Fonte/Exemplo_CamisasComVetor` (Material Teórico, seções 2 e 6). |
| Explicação do código | Cinco variáveis viram um vetor. O número que estava no **nome** da variável passa para **dentro dos colchetes**. Por isso, o `for` consegue passar por todos. |
| Resultado esperado | A mesma tela nas duas versões: "Armário 0: camisa 10" até "Armário 4: camisa 5". |
| Exemplos de entrada e saída | Abaixo: as execuções reais. O programa não lê nada do teclado. |
| Possíveis erros e correção | `<=` no lugar de `<` (o programa para com `IndexOutOfRangeException`), começar em 1 (pula o primeiro), `Length()` e `length` (não compilam), mostrar o vetor inteiro (`System.Int32[]`). Todos testados: Material Teórico, seção 12; Gabarito, seção 8. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade, com telas reais. |

Código do ponto de partida (`Demonstracao_Camisas/Program.cs`), sem os comentários:

```csharp
int camisa0 = 10;
int camisa1 = 7;
int camisa2 = 9;
int camisa3 = 23;
int camisa4 = 5;

Console.WriteLine($"Armário 0: camisa {camisa0}");
Console.WriteLine($"Armário 1: camisa {camisa1}");
Console.WriteLine($"Armário 2: camisa {camisa2}");
Console.WriteLine($"Armário 3: camisa {camisa3}");
Console.WriteLine($"Armário 4: camisa {camisa4}");
```

Depois da demonstração (o mesmo código de `Codigo_Fonte/Exemplo_CamisasComVetor`):

```csharp
int[] camisas = { 10, 7, 9, 23, 5 };

for (int i = 0; i < camisas.Length; i++)
{
    Console.WriteLine($"Armário {i}: camisa {camisas[i]}");
}
```

Execuções reais:

| Versão | O que aparece |
|---|---|
| Com cinco variáveis | Armário 0: camisa 10 · Armário 1: camisa 7 · Armário 2: camisa 9 · Armário 3: camisa 23 · Armário 4: camisa 5 |
| Com o vetor | A mesma tela |

**Validação técnica:**

- 64 programas da aula foram testados com o .NET SDK 10.0.100 em 23/12/2026: os exemplos, os pontos de partida, a demonstração, os programas da AT01 e das 5 rodadas da AT02, os passos da AT03, as partes da AT05, as soluções e as versões com erro, que estão no Gabarito.
- 57 compilaram com 0 erros e se comportaram como previsto: 8 deles param no meio, de propósito, para mostrar a exceção. Os outros 7 não compilam, também de propósito: são as mensagens que o aluno vai ver (CS0029, CS0136, CS0165, CS0270, CS0650, CS1061 e CS1955).
- O roteiro de Git da AT05 (o terceiro commit) foi executado com o Git 2.51.2 (`_fontes/codigo_a011.py testar`).
- A tela da exceção e as telas do editor do Visual Studio são capturas reais.

**Não testado:**

- abrir o vetor na janela Locais, clicando na setinha: o Guia do Visual Studio descreve o passo, mas a imagem mostra o vetor fechado;
- a edição Community do Visual Studio (as telas são da Enterprise).

**Pendente (PEN-05):** conferir no laboratório a edição Community do Visual Studio, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_011.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação: os baús do jogo (papel) | 12 min |
| AT02 | Fixação com gameficação: o jogo "o vetor humano" (equipes, com cartões) | 20 min |
| AT03 | Prática guiada: os gols jogo a jogo, com a posição que não existe (Visual Studio) | 40 min |
| AT04 | Prática guiada: o ranking da rodada (papel e Visual Studio) | 25 min |
| AT05 | **Desafio profissional da SA3:** as leituras do turno num vetor (Visual Studio e Terminal) | 70 min |
| AT06 | Complementar, para quem terminar a AT05 antes: o artilheiro do time | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com as telas esperadas | 70 min, no lugar do enunciado da AT05 |

Anexos:

- a pasta `Codigo_Fonte/` (5 exemplos e os pontos de partida da AT03 e da AT04);
- a pasta `Atividades/drawio/` (o fluxograma do exemplo das camisas);
- `Atividades/Cartoes_AT02.pdf`, a folha de cartões do jogo;
- as tabelas da AT01 a AT05, o registro de decisões e a página do semáforo, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_011.md`. A avaliação é **formativa** (plano de ensino, linha LOG-A011). O resultado final de cada critério da SA3 é registrado na Aula 16.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| As leituras no vetor (LOG-CB10, CB03): segunda verificação do LOG-SA3-CR01 e preparação do CR02 | Formativa | Lista V1 a V6 (MSEP p. 129-133), itens V1 a V5 | O programa executando os testes 1 a 4 |
| Versionamento (LOG-CB14), preparação do LOG-SA3-CR05 | Formativa | Lista V1 a V6, item V6 | `git log --oneline` com pelo menos 3 commits; `git status` |
| O ajuste da Etapa 1 | Formativa, no **portfólio** (MSEP p. 128) | Visto do docente na folha | O programa com o ajuste feito |
| Jogo "o vetor humano" (LOG-CB10, CB03) | Formativa, gameficação (MSEP p. 123) | Placar e tabela de respostas; o placar não vira nota | Cartões e explicações das equipes |
| Autonomia (LOG-CS04), LOG-SA3-CR06 | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127) | O ajuste feito a partir da devolutiva; o registro de decisões |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página do semáforo no caderno |
| AT01, AT03, AT04 e AT06 | Formativa por observação | Contagem no roteiro do docente | Tabelas e programas |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 23/12/2026)

1. **As contas ficam direto no programa, sem métodos** (autorizado em 23/12/2026). A evidência "funções de estatística com vetores" do plano de ensino é atendida com a média, a máxima, a mínima e a contagem dos alertas. Na Aula 14, elas viram métodos.
2. **A quantidade de leituras vai de 1 a 8:** uma por hora, num turno fictício de 8 horas. Fora disso, o programa recusa. A Aula 10 tinha deixado a quantidade sem recusa.
3. **Alerta é temperatura de 70 °C ou mais:** o começo da faixa ATENÇÃO da P-07, regra fictícia da LOG-SA2 (seção 9). A lista não separa ATENÇÃO de CRÍTICO.
4. **Só a temperatura e só a P-07 entram hoje.** As outras máquinas entram com a matriz, na Aula 12. A vibração não está na descrição da Etapa 2 e fica fora, para não aumentar o projeto.
5. **O nome da variável da posição é `i`**, como previsto na Aula 10. Na tela aparece sempre `i + 1`. As exceções são o exemplo dos armários, que já são numerados a partir do 0, e a AT06, que guarda a posição para usar dentro do programa.
6. **O vetor começa vazio, com `new double[0]`,** antes do menu. É a forma mais simples de as três opções usarem as mesmas leituras.
7. **As contas passam da opção 1 para a opção 2.** O aluno mexe em código que já funciona, com teste antes e depois. Quem não conseguir deixa as contas na opção 1 e faz o ajuste depois (Critérios, seção 2).
8. **`foreach`, `List` e métodos prontos, como `Max()`, não são ensinados.** Se um aluno usar, precisa explicar a conta com o `for`.
9. **A palavra "matriz"** aparece nas páginas da Microsoft e em mensagens do Visual Studio com o sentido de vetor. O material avisa e reserva "matriz" para a tabela da Aula 12.
10. **Não há folha nova do portfólio hoje.** O docente dá o visto do ajuste da Etapa 1. A Etapa 2 é preenchida na Aula 12.
11. **LOG-CS04 sem nível hoje:** só anotações.
12. **O placar da AT02 não vira nota nem menção.**
13. **Casos de dúvida da lista V1 a V6** (Critérios, seção 2): contas certas, mas ainda feitas na opção 1, deixam V4 em "ainda não".

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (devolutivas, cartões, quadros, ponto de partida);
    - o passo a passo de cada atividade, com telas reais;
    - a demonstração ao vivo e os erros que vão aparecer;
    - os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_011.md` — respostas de todas as atividades, com as saídas reais e as versões com erro testadas.
- `Gabaritos/Codigo/` — as soluções da AT03, da AT04, da AT05 (`SA3_MonitorDeTurno_aula11`) e da AT06.
- `Gabaritos/drawio/` e `Gabaritos/img/` — os fluxogramas das soluções da AT04 e da AT05.
- `Demonstracao_Camisas` — o projeto da demonstração da E2.
- `PontoDePartida_Etapa1` — a Etapa 1 pronta, para quem chegar sem ela.
- `../Avaliacao/` — critérios e instrumentos da aula (lista V1 a V6, observação da autonomia, registro).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha LOG-A011 do plano de ensino aprovado: LOG-CB10 (PC p. 30) e LOG-CB03 (PC p. 29); socioemocional LOG-CS04 (PC p. 30); 3.6 Vetores (PC p. 30). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Projeto (p. 118), estratégias (p. 121), gameficação (p. 123), avaliação (p. 125, 127-133), portfólio (p. 128), plano de aula (p. 143), mediação (p. 152), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 29-30). |
| O tempo das atividades é realista? | Em princípio sim. Risco: a AT05, com cinco partes em 70 min. As partes A a C já são uma entrega que funciona; a D pode ser terminada no início da Aula 12. A AT07 traz as telas esperadas. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 4 exemplos resolvidos, o exemplo da posição que não existe e a seção nova do Guia do Visual Studio. |
| Existem exemplos práticos? | Sim: camisas do vestiário, passos da semana, voltas da corrida, gols do futsal e artilheiro (esporte); baús do jogo e ranking da rodada (videogame). Todos executados. |
| Existem atividades contextualizadas? | Sim: jogos, futsal da escola e o Monitor de Turno da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 23/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a lista V1 a V6, ligada aos LOG-SA3-CR01, CR02 e CR05; a observação do LOG-SA3-CR06. |
| Existem instrumentos de avaliação? | Sim: lista de verificação, visto no portfólio, placar do jogo, ficha de observação, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 23/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: um assunto novo só, o vetor; papel e jogo antes do código; uma parte de cada vez no desafio; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: a faixa ATENÇÃO da Aula 7, o menu da Aula 9, e o `for`, o recorde e a recusa da Aula 10. |
| Está registrada no cronograma? | Sim, LOG-A011 no cronograma mestre (ENC-0053, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| — | 23/12/2026 | Formato autorizado pelo docente: os armários numerados no papel, o vetor humano, os gols e o ranking, a posição que não existe e as leituras da P-07. Contas direto no programa, com métodos só na Aula 14. |
| v0.1 | 23/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 23/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
