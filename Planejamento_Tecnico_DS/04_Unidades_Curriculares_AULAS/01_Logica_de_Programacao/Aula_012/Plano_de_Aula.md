# LOG-A012 — Matrizes: máquinas × horas (Etapa 2)

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 23/12/2026 · **Validação:** aprovada pelo docente responsável em 24/12/2026 ("Aprovo as quatro"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
>
> **Base:**
>
> - Plano de ensino de LOG v0.2, aprovado em 15/12/2026.
> - LOG-SA3, aprovada em 15/12/2026.
> - Aulas 1 a 11 aprovadas (de 17/12 a 23/12/2026).
>
> **Formato:** o mesmo molde das aulas anteriores, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possível pensando na didática e organização para o professor trabalhar com os exemplos como esta montado"):
>
> - a aula começa pela pergunta que ficou aberta: "e se forem três prensas, com quatro leituras cada uma?";
> - a matriz é apresentada no papel, como uma **tabela com linhas e colunas numeradas**, e depois num **jogo de batalha naval**;
> - treino com **esporte e videogame**; depois, as três prensas;
> - a **linha trocada com a coluna** é provocada de propósito, para ler a mensagem do programa;
> - as contas continuam direto no programa. Os métodos são da Aula 14, como combinado na Aula 11.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A012 |
| Número da aula | 12 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 26/04/2027 (segunda-feira) no cronograma mestre (ENC-0057). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 45 h de 75 h (60 %) |
| Tema | Matrizes: máquinas × horas — Etapa 2 |
| Situação de aprendizagem | LOG-SA3 — Monitor de turno: histórico de leituras das prensas. **Aula 4 de 8 da SA** (Aulas 9 a 16): **entrega da Etapa 2** (LOG-SA3, seções 10 e 13). |
| Pré-requisitos | Aula 10: o laço `for`, o contador, o acumulador e a recusa. Aula 11: o vetor, a posição que começa em 0 e a `IndexOutOfRangeException`. |
| Nível de complexidade | Alta (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; Git para Windows e Terminal do Windows (PowerShell); a folha da batalha naval, uma por dupla; os quadros dos grupos; caderno impresso; a folha do portfólio da SA3. A confirmação dos softwares do laboratório com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **achar** um valor numa matriz pela linha e pela coluna, nesta ordem, com as duas contagens começando em 0;
- **criar** uma matriz em C#, com os valores prontos ou com o tamanho;
- **percorrer** a matriz com um laço dentro do outro e **mostrar** a tabela alinhada;
- **calcular** a média, a contagem e o total por linha e por coluna;
- **interpretar** a mensagem `IndexOutOfRangeException` quando a linha foi trocada com a coluna;
- **entregar a Etapa 2:** a tabela das três prensas no Monitor de Turno, com a média e os alertas de cada prensa e os alertas de cada hora.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB10 | Utilizar vetores e matrizes na elaboração do programa | PC p. 30 | A matriz em todas as atividades. O vetor guarda os nomes das linhas e, no Monitor, as leituras digitadas |
| LOG-CB12 | Manipular os diferentes tipos de dados na elaboração de programas | PC p. 30 | O vetor de textos (`string[]`), a matriz de inteiros (`int[,]`) e a de números com casas decimais (`double[,]`); a soma em `double` para a média não perder as casas; o ponto no código e a vírgula no teclado |

São as duas capacidades da linha LOG-A012 do plano de ensino aprovado. São retomadas, sem conteúdo novo:

- LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29): o `for`, agora um dentro do outro;
- LOG-CB06 — Utilizar operadores aritméticos para realizar cálculos em expressões numéricas (PC p. 29): a soma, a média e os contadores. É a segunda capacidade do critério LOG-SA3-CR02;
- LOG-CB08 — Utilizar estruturas condicionais para executar instruções com base em uma condição (PC p. 29): o alerta;
- LOG-CB14 (PC p. 30): o quarto commit no repositório da SA3.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 3.7 | Matrizes | PC p. 30 | Desenvolvido: linha, coluna e valor; criar, mudar e percorrer; total por linha e por coluna |
| 3.6 | Vetores | PC p. 30 | Retomado: os nomes das linhas e as leituras digitadas |

**Fora do recorte de hoje:** a leitura do arquivo do coletor, que é da Aula 13. A matriz de três dimensões, o vetor de vetores (`int[][]`), o `foreach` e os métodos prontos não aparecem na ementa e não são ensinados. O `GetLength` é citado só no gabarito, como outro jeito que funciona. Os métodos criados pelo aluno entram na Aula 14 (LOG-SA3, seção 17).

### Capacidades socioemocionais

**LOG-CS04 — Demonstrar autonomia** (PC p. 30), capacidade socioemocional da SA3.

- Critério gradual LOG-SA3-CR06: "Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis)."
- **Hoje: quarta observação, sem nível.** O aluno usa um exemplo resolvido (os passos do grupo) para resolver um problema parecido e escreve, na folha do portfólio, o que já funciona e o que aprendeu.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Raciocínio Lógico e Análise de Dados | A leitura da tabela por linha e por coluna. Na E6, a pergunta "o problema é da prensa ou da hora?". O total conferido por dois caminhos |
| Planejamento e Organização do Trabalho | O quadro da SA3 (E1 e E7); a entrega da Etapa 2, com o portfólio preenchido |
| Relações Socioprofissionais | O jogo entre duplas, em que uma depende da fala exata da outra (AT02); a apresentação da tabela a um colega (E7) |

O tema Cidadania e Ética está proposto para as Aulas 13, 15 e 18.

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: marcar o tiro na folha e falar | Coordenação motora, fala ou audição | Escrever os tiros no computador; mostrar o tiro escrito em vez de falar; um colega da dupla marca e o outro escolhe |
| AT01 e AT04: preencher tabelas à mão | Coordenação motora | Preencher no computador ou responder falando, com um colega anotando |
| Linha laranja e coluna azul nos desenhos | Daltonismo | As palavras "linha" e "coluna" estão escritas nos desenhos. A cor é só um reforço |
| Tabela lida por leitor de tela | Baixa visão ou cegueira | Entregar as tabelas em texto (`.md`); ler uma linha por vez, com o nome da coluna antes do valor. O leitor de tela depende da escola |
| A mensagem da exceção está em inglês | Quem não lê inglês | A tradução está no Material Teórico da Aula 11, seção 10, e no slide 30 |
| Letra pequena no projetor e no Visual Studio | Baixa visão | Entregar o PDF dos slides antes; aumentar o zoom do editor (Ctrl + roda do mouse) |
| AT05: 70 minutos de trabalho individual | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo; combinar a entrega para o início da Aula 13 |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - A tabela alinhada, com título e totais, é um cuidado de **usabilidade**: a supervisão lê a tela sem ajuda.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - Hoje entram a **depuração** (ler a exceção com dois números) e o **versionamento**.
- **Objetivo da UC** (PC p. 29): "desenvolver algoritmos, por meio de lógica de programação e versionamento, para resolução de problemas".
- **Na indústria:** painel de supervisão, comparação de máquinas e de horários (Material Teórico, seção 14).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 29-30 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Projeto: etapas, entregas e prazos espaçados, acompanhamento | MSEP p. 118 |
| Exposição dialogada, atividade prática, trabalho em grupo | MSEP p. 121 |
| Gameficação: o jogo de batalha naval (AT02) | MSEP p. 123 |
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
| E1 | T+0 a T+15 | 15 | A frase com mais vermelhos (4); a pergunta que ficou (4); o quadro da SA3 (4); pasta `LOG\Aula12` e arquivos (3) | Feedback coletivo; exposição dialogada |
| E2 | T+15 a T+45 | 30 | E se fossem 10 jogadoras? (3); linhas e colunas (5); AT01, o mapa do jogo (12); demonstração: de três vetores para uma matriz (10) | Exposição dialogada com demonstração; atividade prática |
| E3 | T+45 a T+65 | 20 | AT02, batalha naval (20) | **Gameficação** (trabalho em grupo) |
| E4 | T+65 a T+105 | 40 | AT03, a tabela do campeonato: matriz, tabela, total por linha, erro de propósito e mais uma turma (40) | Atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+105 a T+130 | 25 | AT04, o placar das fases: o total de cada coluna (25) | Atividade prática guiada |
| E6 | T+130 a T+210 | 80 | A tela que a supervisão quer (3); o exemplo dos passos do grupo (7); AT05, a tabela das prensas (70) | Projeto; atividade prática individual com mediação (desafio) |
| E7 | T+210 a T+225 | 15 | Mostrar a um colega (4); quadro (4); semáforo (4); próxima aula (3) | Trabalho em dupla; autoavaliação |

**Conferência do tempo:** 15 + 30 + 20 + 40 + 25 + 80 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- linha, coluna, dois laços e totais, nos treinos (E2 a E5): 115 min;
- projeto: a tabela das prensas e a entrega da Etapa 2 (E6): 80 min;
- retomada e fechamento (E1 e E7): 30 min.

### E1 — A pergunta que ficou (T+0 a T+15, 15 min)

- **Docente:**
    - retoma a frase do semáforo da Aula 11 com mais vermelhos, com um exemplo curto no quadro (4 min);
    - refaz a pergunta: "e se forem três prensas, com quatro leituras cada uma?" (4 min);
    - pede que os grupos atualizem o quadro com os cartões da Etapa 2 (4 min);
    - pede a pasta `LOG\Aula12` com os arquivos da aula; quem não terminou a Parte D da Aula 11 recebe o ponto de partida (3 min).
- **Alunos:** respondem à pergunta; atualizam o quadro; criam a pasta e copiam os arquivos.
- **Recursos:** slides 1 a 7; quadros da SA3; `Material_do_Docente/PontoDePartida_Aula11`.
- **Resultado esperado:** a turma percebe que três prensas com quatro leituras formam uma tabela, e todos têm um Monitor de Turno que executa.

### E2 — Linhas e colunas (T+15 a T+45, 30 min)

- **Docente:**
    - mostra o programa com três vetores e três laços e pergunta: "e se fossem 10 jogadoras?" (3 min);
    - desenha a tabela com as linhas e as colunas numeradas e fixa a ordem: primeiro a linha, depois a coluna (5 min);
    - conduz a **AT01**, o mapa do jogo (12 min: Parte A 6, Parte B 3, Parte C 3);
    - **demonstra** no Visual Studio, com o `Demonstracao_Cestas`: troca os três vetores por uma matriz e os três laços por um laço dentro do outro (10 min).
- **Alunos:** respondem o que há em cada quadrado; mudam os valores do mapa; somam cada linha.
- **Recursos:** slides 8 a 17; caderno (AT01); `Material_do_Docente/Demonstracao_Cestas`; Material Teórico, seções 2 a 7.
- **Resultado esperado:** a maioria responde que `mapa[0, 2]` é 8, que `mapa[2, 0]` é 7 e que `mapa[3, 0]` não existe.

### E3 — Jogo: batalha naval (T+45 a T+65, 20 min)

- **Docente:** forma os grupos e explica as regras (3 min); conduz o treino com o mapa do slide (3 min); acompanha o jogo, dupla contra dupla (12 min); fecha com a contagem dos navios de uma linha (2 min).
- **Alunos:** escondem 6 navios; escrevem cada tiro como código e só depois falam; anotam a resposta.
- **Recursos:** slides 18 a 23; `Atividades/Folha_BatalhaNaval_AT02.pdf`, uma por dupla; caderno (AT02).
- **Resultado esperado:** no fim do jogo, a maioria dos tiros está escrita com a linha primeiro, e nenhuma dupla atira em lugar que não existe.

### E4 — A tabela do campeonato (T+65 a T+105, 40 min)

- **Docente:** conduz a **AT03** fazendo junto: um laço para cada turma (4 min); a matriz e os dois laços (10 min); a forma de tabela (8 min); o total de cada turma (8 min); a linha trocada com a coluna, a leitura da exceção e a turma nova (10 min).
- **Alunos:** fazem a AT03 passo a passo e leem a mensagem do Visual Studio.
- **Recursos:** slides 24 a 31; `Codigo_Fonte/AT03_TabelaDoCampeonato`; Guia do Visual Studio, seção 17; Material Teórico, seções 5 a 8 e 11.
- **Resultado esperado:** a tabela alinhada, com os totais 6, 4 e 7; com a turma 1D, o total 7, sem mexer nos laços.

### Intervalo (15 min, não letivo)

O slide 32 fica na tela.

### E5 — O placar das fases (T+105 a T+130, 25 min)

- **Docente:** conduz a **AT04**: papel (6 min); executar o ponto de partida (3 min); escrever o código (10 min); testar (4 min); "o que mudou de um par de laços para o outro?" (2 min).
- **Alunos:** somam as colunas no papel; escrevem os laços com a fase por fora; testam com dois conjuntos de pontos.
- **Recursos:** slides 33 a 36; `Codigo_Fonte/AT04_PlacarDasFases`; Material Teórico, seção 9.
- **Resultado esperado:** teste 1, 550, 950 e 600, com total 2100; teste 2, 100, 100 e 100, com total 300.

### E6 — A tabela das prensas (T+130 a T+210, 80 min)

- **Docente:**
    - mostra a tela esperada e pergunta: "o problema é da prensa ou da hora?" (3 min);
    - apresenta o exemplo dos passos do grupo, a correspondência com o Monitor e o cuidado com o ponto no código (7 min);
    - acompanha a **AT05**: confere V1 a V6 quando o aluno chama e indica a AT07 a quem travar (70 min: Parte A 8, Parte B 16, Parte C 16, Parte D 14, Parte E 8, conferência e portfólio 8).
- **Alunos:** escrevem a matriz com os dados do turno; criam a opção 4; calculam a média e os alertas por prensa e os alertas por hora; fazem os quatro testes; gravam o commit; preenchem a Etapa 2 do portfólio.
- **Recursos:** slides 37 a 46; `Codigo_Fonte/Exemplo_PassosDoGrupo`; Material Teórico, seções 7 a 13; Guia do Git, seção 20; AT06; AT07; folha `../Aula_010/Avaliacao/Portfolio_SA3.md`.
- **Resultado esperado:** a maioria chega à Parte E, com os quatro testes certos, pelo menos 4 commits e a folha do portfólio entregue.

### E7 — Fechamento (T+210 a T+225, 15 min)

- **Docente:**
    - pede que cada um mostre a opção 4 a um colega e explique uma linha e uma coluna (4 min);
    - pede que os grupos atualizem o quadro e movam os cartões da Etapa 2 (4 min);
    - aplica o semáforo (4 min);
    - apresenta a Aula 13: ler os dados de um arquivo do coletor (3 min).
- **Alunos:** explicam a tabela; movem os cartões; marcam o semáforo.
- **Recursos:** slides 47 a 50; quadros; caderno (semáforo).
- **Resultado esperado:** o semáforo e as folhas do portfólio recolhidos. A devolutiva da Etapa 2 é entregue no início da Aula 13.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 16 seções curtas:

1. retomada;
2. um vetor para cada jogadora?;
3. a matriz: uma tabela com linhas e colunas;
4. primeiro a linha, depois a coluna;
5. dois jeitos de criar uma matriz;
6. percorrer a tabela: um laço dentro do outro, com o exemplo resolvido das cestas;
7. mostrar em forma de tabela;
8. o total de cada linha;
9. o total de cada coluna: os laços trocam de lugar;
10. média, contagem e total, com o exemplo resolvido dos passos do grupo;
11. a linha trocada com a coluna;
12. a tabela das prensas;
13. erros comuns, com os testes reais;
14. indústria;
15. resumo e palavras novas;
16. verificação.

O fluxograma é um arquivo real do draw.io, exportado como imagem. As saídas do console são as das execuções reais. A tela da exceção é uma captura real do Visual Studio.

**Guia da ferramenta (seção nova, acrescentada sem mudar as anteriores):**

- `../Ferramentas/Guia_Visual_Studio.md`, seção 17: a linha trocada com a coluna e como ler a exceção com dois números, com uma tela real.

**Apresentação:** `Apresentacao.pptx`, 50 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem as respostas das atividades nem o código pronto da AT05: isso fica nas anotações e no gabarito.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10. |
| Como criar o projeto | O projeto da demonstração já vem pronto: `Material_do_Docente/Demonstracao_Cestas`. O docente copia a pasta para `LOG\Demonstracao` e abre o projeto (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 3, E2 ("Demonstração — As cestas de três jogadoras"). |
| Código-fonte completo | Abaixo. Os exemplos prontos estão em `Codigo_Fonte/Exemplo_CestasComVetores` e `Codigo_Fonte/Exemplo_CestasComMatriz` (Material Teórico, seções 2 e 6). |
| Explicação do código | Três vetores viram as três linhas de uma matriz. O que era o **nome** do vetor passa a ser o **número da linha**. Por isso, um laço por fora consegue passar de uma jogadora para a outra. |
| Resultado esperado | A mesma tela nas duas versões: três linhas com quatro números alinhados. |
| Exemplos de entrada e saída | Abaixo: as execuções reais. O programa não lê nada do teclado. |
| Possíveis erros e correção | Linha trocada com coluna (o programa para com `IndexOutOfRangeException`), `WriteLine` no lugar de `Write` (um valor embaixo do outro), falta do `Console.WriteLine();` (tudo numa linha só), o mesmo nome nos dois laços (não compila). Todos testados: Material Teórico, seção 13; Gabarito, seção 8. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade, com telas reais. |

Código do ponto de partida (`Demonstracao_Cestas/Program.cs`), sem os comentários:

```csharp
int[] ana = { 4, 9, 2, 7 };
int[] bia = { 6, 3, 8, 5 };
int[] lia = { 1, 10, 0, 12 };

for (int jogo = 0; jogo < 4; jogo++)
{
    Console.Write($"{ana[jogo],4}");
}

Console.WriteLine();

for (int jogo = 0; jogo < 4; jogo++)
{
    Console.Write($"{bia[jogo],4}");
}

Console.WriteLine();

for (int jogo = 0; jogo < 4; jogo++)
{
    Console.Write($"{lia[jogo],4}");
}

Console.WriteLine();
```

Depois da demonstração (o mesmo código de `Codigo_Fonte/Exemplo_CestasComMatriz`):

```csharp
int[,] cestas =
{
    { 4, 9, 2, 7 },
    { 6, 3, 8, 5 },
    { 1, 10, 0, 12 }
};

for (int linha = 0; linha < 3; linha++)
{
    for (int coluna = 0; coluna < 4; coluna++)
    {
        Console.Write($"{cestas[linha, coluna],4}");
    }

    Console.WriteLine();
}
```

Execução real, igual nas duas versões:

```text
   4   9   2   7
   6   3   8   5
   1  10   0  12
```

**Validação técnica:**

- 55 programas da aula foram testados com o .NET SDK 10.0.100 em 23/12/2026: os exemplos, os pontos de partida, a demonstração, os programas da AT01 e da AT02, os passos da AT03, as partes da AT05, as soluções e as versões com erro, que estão no Gabarito.
- 48 compilaram com 0 erros e se comportaram como previsto: 8 deles param no meio, de propósito, para mostrar a exceção. Os outros 7 não compilam, também de propósito: são as mensagens que o aluno vai ver (CS0022, CS0103, CS0136, CS0623 e CS0847).
- O roteiro de Git da AT05 (o quarto commit) foi executado com o Git 2.51.2 (`_fontes/codigo_a012.py testar`).
- A tela da exceção e as telas do editor do Visual Studio são capturas reais.

**Não testado:**

- a edição Community do Visual Studio (as telas são da Enterprise).

**Pendente (PEN-05):** conferir no laboratório a edição Community do Visual Studio, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_012.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação: o mapa do jogo (papel) | 12 min |
| AT02 | Fixação com gameficação: batalha naval (duplas, com a folha do jogo) | 20 min |
| AT03 | Prática guiada: a tabela do campeonato, com a linha trocada com a coluna (Visual Studio) | 40 min |
| AT04 | Prática guiada: o placar das fases (papel e Visual Studio) | 25 min |
| AT05 | **Desafio profissional da SA3:** a tabela das prensas, entrega da Etapa 2 (Visual Studio e Terminal) | 70 min |
| AT06 | Complementar, para quem terminar a AT05 antes: a batalha naval no computador | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com as telas esperadas | 70 min, no lugar do enunciado da AT05 |

Anexos:

- a pasta `Codigo_Fonte/` (5 exemplos e os pontos de partida da AT03 e da AT04);
- a pasta `Atividades/drawio/` (o fluxograma dos dois laços);
- `Atividades/Folha_BatalhaNaval_AT02.pdf`, a folha do jogo;
- as tabelas da AT01 a AT05, o registro de decisões e a página do semáforo, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_012.md`. A avaliação é **formativa, no portfólio, Etapa 2** (plano de ensino, linha LOG-A012). O resultado final de cada critério da SA3 é registrado na Aula 16.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Vetor, matriz, média, máxima, mínima e totais (LOG-CB10, CB06): **LOG-SA3-CR02** | Formativa, no **portfólio** (MSEP p. 128) | Lista V1 a V6 (MSEP p. 129-133), itens V1 a V4, e a folha `Portfolio_SA3`, Etapa 2 | O programa executando os testes 1 a 4 |
| Tipos de dados (LOG-CB12) | Formativa | Lista V1 a V6, itens V2 e V3 | A matriz em `double[,]`; a média com casa decimal |
| Versionamento (LOG-CB14), preparação do LOG-SA3-CR05 | Formativa | Lista V1 a V6, item V6 | `git log --oneline` com pelo menos 4 commits; `git status` |
| Jogo de batalha naval (LOG-CB10) | Formativa, gameficação (MSEP p. 123) | A folha do jogo; o placar não vira nota | Os tiros escritos como código |
| Autonomia (LOG-CS04), LOG-SA3-CR06 | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127) | O uso do exemplo dos passos; o registro de decisões; a folha do portfólio |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página do semáforo no caderno |
| AT01, AT03, AT04 e AT06 | Formativa por observação | Contagem no roteiro do docente | Tabelas e programas |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 24/12/2026)

1. **Os dados das três prensas vêm escritos no código.** Digitar 12 leituras a cada teste tomaria o tempo da aula. Na Aula 13, os mesmos dados passam a vir do arquivo do coletor.
2. **Os "totais" da Etapa 2 são os alertas**, por prensa, por hora e do turno. Somar temperaturas não tem sentido na fábrica. A soma existe só para chegar à média.
3. **Linha é prensa; coluna é hora.** A turma usa a mesma escolha em todo o projeto.
4. **O tamanho da tabela fica em variáveis** (`maquinas` e `horas`), e não em `GetLength`. É mais fácil de ler, e a troca de linha com coluna aparece nos nomes. Quem usar `GetLength` e souber explicar está certo.
5. **As opções 1, 2 e 3 do Monitor não mudam.** Elas mostram o vetor (média, máxima e mínima); a opção 4 mostra a matriz (média e totais). Juntas, atendem ao texto do LOG-SA3-CR02.
6. **A linha da P-07 tem os mesmos números do teste 2 da Aula 11.** O aluno confere a opção 4 com a opção 2.
7. **As três prensas são fictícias**, da mesma linha de estampagem. A P-03 já apareceu nas Aulas 1 e 2, a P-07 vem desde a SA2, e a P-09 é nova.
8. **Alerta continua sendo 70 °C ou mais** nas três prensas. É uma simplificação: na indústria, cada máquina pode ter o seu limite.
9. **`foreach`, `int[][]`, `List` e métodos prontos não são ensinados.** Se um aluno usar, precisa explicar a conta com os dois laços.
10. **O critério LOG-SA3-CR02 é conferido hoje na folha do portfólio**, com devolutiva no início da Aula 13 e ajuste antes da Etapa 3. O registro final é da Aula 16.
11. **LOG-CS04 sem nível hoje:** só anotações.
12. **O placar da AT02 não vira nota nem menção.**

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (folha do jogo, quadros, ponto de partida);
    - o passo a passo de cada atividade, com telas reais;
    - a demonstração ao vivo e os erros que vão aparecer;
    - os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_012.md` — respostas de todas as atividades, com as saídas reais e as versões com erro testadas.
- `Gabaritos/Codigo/` — as soluções da AT03, da AT04, da AT05 (`SA3_MonitorDeTurno_etapa2`) e da AT06.
- `Gabaritos/drawio/` e `Gabaritos/img/` — os fluxogramas das Partes C e D da AT05.
- `Demonstracao_Cestas` — o projeto da demonstração da E2.
- `PontoDePartida_Aula11` — o Monitor com as leituras no vetor, para quem chegar sem ele.
- `../Avaliacao/` — critérios e instrumentos da aula (lista V1 a V6, portfólio, observação da autonomia, registro).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha LOG-A012 do plano de ensino aprovado: LOG-CB10 e LOG-CB12 (PC p. 30); socioemocional LOG-CS04 (PC p. 30); 3.7 Matrizes (PC p. 30). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Projeto (p. 118), estratégias (p. 121), gameficação (p. 123), avaliação (p. 125, 127-133), portfólio (p. 128), plano de aula (p. 143), mediação (p. 152), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 29-30). |
| O tempo das atividades é realista? | Em princípio sim. Risco: a AT05, com cinco partes em 70 min, na primeira aula de complexidade alta da SA3. As partes A a C já são uma entrega que funciona; a D pode ser terminada no início da Aula 13. A AT07 traz as telas esperadas. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 4 exemplos resolvidos, o exemplo da linha trocada e a seção nova do Guia do Visual Studio. |
| Existem exemplos práticos? | Sim: cestas, campeonato e passos do grupo (esporte); mapa do jogo, batalha naval e placar das fases (jogos). Todos executados. |
| Existem atividades contextualizadas? | Sim: jogos, campeonato da escola e o Monitor de Turno da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 23/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a lista V1 a V6, ligada aos LOG-SA3-CR02, CR01 e CR05; a observação do LOG-SA3-CR06. |
| Existem instrumentos de avaliação? | Sim: lista de verificação, folha do portfólio, folha do jogo, ficha de observação, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 23/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: um assunto novo só, a matriz; papel e jogo antes do código; um exemplo resolvido com a mesma forma do desafio; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: o acumulador e o contador da Aula 10; o vetor, a posição e a exceção da Aula 11; o alerta de 70 °C da P-07. |
| Está registrada no cronograma? | Sim, LOG-A012 no cronograma mestre (ENC-0057, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 23/12/2026 | Primeira versão completa, enviada para validação. Feita no molde das aulas anteriores, por orientação do docente. |
| v0.1 | 24/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo as quatro", para as Aulas 12 a 15), com as decisões da seção G. |
