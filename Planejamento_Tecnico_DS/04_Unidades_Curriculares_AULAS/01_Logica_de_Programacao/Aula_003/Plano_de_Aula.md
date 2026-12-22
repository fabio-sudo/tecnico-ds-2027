# LOG-A003 — Do algoritmo ao programa: linguagens, .NET e Visual Studio

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 18/12/2026 · **Validação:** aprovada pelo docente responsável em 18/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
> Plano de ensino de LOG v0.2 aprovado em 15/12/2026. Aulas 1 e 2 aprovadas (17/12/2026 e 18/12/2026). Recorte definido pelo docente em 18/12/2026: **Visual Studio primeiro** (todos criam e executam o projeto no Visual Studio; o docente demonstra `dotnet new console` e `dotnet run`, que os alunos repetem na AT06) e **o programa só mostra mensagens** (`Console.WriteLine`; entrada de dados e variáveis ficam para a Aula 4). Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas: **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023); **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A003 |
| Número da aula | 3 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 22/02/2027 no cronograma mestre. **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária (hipótese do cronograma; horário real pendente, PEN-03). |
| Carga horária acumulada | 11,25 h de 75 h (15 %) |
| Tema | Do algoritmo ao programa: linguagens, .NET e Visual Studio |
| Situação de aprendizagem | LOG-SA1 — Fechamento do turno na linha de estampagem. Aula 3 de 4 da SA. |
| Pré-requisitos | Aula 2: fluxograma, pseudocódigo com `leia`, `<-` e `escreva`, e o fechamento do turno (versão 1) salvo em `LOG\Aula02\AT05_fechamento.txt`. |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | Visual Studio 2026 Community com a carga de trabalho de desenvolvimento da área de trabalho do .NET e o .NET 10, IDE principal no plano de ensino aprovado; Terminal do Windows e Bloco de Notas (AT06). Confirmação dos softwares do laboratório com a TI: PEN-05. |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá **criar, compilar e executar no Visual Studio um programa de console em C#** que mostra mensagens na tela, na ordem pedida, **corrigindo os erros de compilação** com a Lista de Erros, e **explicar a diferença entre linguagem compilada e interpretada**, situando o C#, o .NET e o Visual Studio.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB13 | Utilizar o ambiente integrado de desenvolvimento (IDE) | PC p. 30 | Criar o projeto, executar e alterar (AT02); Lista de Erros (AT04); desafio no Visual Studio (AT05); terminal com `dotnet` (AT06) |
| LOG-CB09 | Utilizar lógica de programação para a resolução de problemas | PC p. 29 | Sequência das instruções até a tela ficar igual à pedida (AT03, AT05, AT07); pseudocódigo da Aula 2 como plano do programa (AT05); compilada × interpretada (AT01) |

### Conhecimentos relacionados (ementa, PC p. 29-30)

| Item | Conhecimento | Profundidade nesta aula |
|---|---|---|
| 2 | Linguagem de programação | Introduzido: o que é e por que o pseudocódigo não basta |
| 2.1 | Princípios | Instruções precisas; regras de escrita rígidas (sintaxe) |
| 2.2 | Caraterísticas (grafia do PC) | Vocabulário pequeno, sintaxe rígida, diferença entre maiúsculas e minúsculas, comentários |
| 2.3 | Tipos | Compiladas e interpretadas, com exemplos |
| 2.3.1 | Compilada | Desenvolvido: o compilador confere o código todo antes de rodar; erros de compilação no Visual Studio |
| 2.3.2 | Interpretada | Introduzido: comparação com a compilada (AT01) |
| 4 | Ambiente de desenvolvimento | Desenvolvido: o Visual Studio como IDE |
| 4.1 | Instalação e configuração | Carga de trabalho do .NET; escolha do .NET 10 ao criar o projeto; `dotnet --version` |
| 4.3 | Recursos e interfaces | Editor, Gerenciador de Soluções, Executar, indicador de problemas, Saída e Lista de Erros; terminal com `dotnet new` e `dotnet run` |

Variáveis, tipos de dados e leitura do teclado são da Aula 4 (conhecimento 3, plano de ensino aprovado). Hoje o programa só mostra mensagens.

### Capacidades socioemocionais

**LOG-CS01 — Demonstrar autogestão** (PC p. 30): continua em observação, sem registro avaliativo. Comportamentos observáveis hoje: criar os projetos em `LOG\Aula03` com os nomes pedidos; revisar o pseudocódigo da Aula 2 com o feedback antes de programar; cumprir os tempos. Avaliação na Aula 4 (critério LOG-SA1-CR06).

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.1 "Utilizando linguagens de programação". Hoje é o primeiro passo dessa codificação: o programa em C#, criado e executado na IDE.
- **Na indústria:** programas de chão de fábrica conversam com o operador por mensagens na tela. A mensagem clara e sem erro, e o erro de compilação encontrado antes de o programa chegar à linha de produção, são parte da qualidade.

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 29-30 |
| Elementos do plano de aula | MSEP p. 143 |
| Situação-problema da SA1 (continuação) | MSEP p. 116 |
| Exposição dialogada, demonstração, atividade prática, trabalho em grupo | MSEP p. 121 |
| Avaliação formativa (função) | MSEP p. 125 |
| Mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157-158 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E3 e E4.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+20 | 20 | Acolhimento; devolutiva do desafio da Aula 2; correção do pseudocódigo; as atividades de hoje | Exposição dialogada; feedback individual e coletivo |
| E2 | T+20 a T+50 | 30 | Linguagem de programação: princípios, características, compilada e interpretada, C#, .NET e IDE; AT01 | Exposição dialogada; atividade prática |
| E3 | T+50 a T+90 | 40 | O Visual Studio: criar, conhecer a tela, executar e alterar (demonstração); AT02; o mesmo pelo terminal | Exposição dialogada com demonstração; atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E4 | T+90 a T+120 | 30 | O primeiro programa por dentro: `Console.WriteLine`, aspas, `;`, linha em branco, comentário; do pseudocódigo ao C#; exemplos resolvidos; AT03 | Exposição dialogada; atividade prática |
| E5 | T+120 a T+145 | 25 | Erros de compilação e Lista de Erros; AT04 | Exposição dialogada; trabalho em grupo (duplas) |
| E6 | T+145 a T+200 | 55 | AT05 — desafio (AT07 apoio; AT06 complementar) | Atividade prática individual com mediação |
| E7 | T+200 a T+225 | 25 | Correção com a solução executada, autoavaliação e próxima aula | Exposição dialogada; feedback coletivo |

**Conferência do tempo:** 20 + 30 + 40 + 30 + 25 + 55 + 25 = **225 min letivos**. Intervalo: 15 min, fora da soma.

### E1 — Acolhimento e devolutiva (T+0 a T+20, 20 min)

- **Docente:** entrega o feedback escrito do desafio da Aula 2 (um comentário por critério "não atende"); se algum item do semáforo da Aula 2 teve mais de 5 vermelhos, retoma-o em 3 min; mostra as cinco atividades de hoje.
- **Alunos:** leem o feedback e corrigem o próprio `AT05_fechamento.txt` (recuperação contínua); criam a pasta `LOG\Aula03`.
- **Recursos:** slides 1 a 4; feedback escrito da Aula 2; arquivos dos alunos em `LOG\Aula02`.
- **Resultado esperado:** pseudocódigo da Aula 2 revisado; pasta `LOG\Aula03` criada.

### E2 — Linguagem de programação (T+20 a T+50, 30 min)

- **Docente:** explica por que o pseudocódigo não basta; os dois princípios (instruções precisas e sintaxe rígida, com o golpe especial do videogame); as características; compilada e interpretada (livro traduzido inteiro × intérprete da entrevista do jogador); C#, .NET e Visual Studio (22 min); aplica e corrige a AT01 (8 min).
- **Alunos:** respondem a perguntas orais; fazem a AT01.
- **Recursos:** slides 5 a 11; Material Teórico, seções 1 a 6.
- **Resultado esperado:** a turma diferencia compilada e interpretada e sabe o papel do C#, do .NET e do Visual Studio.

### E3 — O Visual Studio (T+50 a T+90, 40 min)

- **Docente:** demonstra ao vivo, no projetor, a criação do projeto `BoasVindas` (quatro telas), as cinco áreas da tela, a execução e a troca da mensagem (15 min); conduz a AT02, tela por tela (20 min); mostra o mesmo pelo terminal, com `dotnet --version`, `dotnet new console` e `dotnet run` (5 min).
- **Alunos:** acompanham; criam, executam e alteram o próprio projeto.
- **Recursos:** slides 12 a 18; Visual Studio; Terminal; Guia do Visual Studio, seções 1 a 8 e 11; tutorial do docente.
- **Resultado esperado:** todos têm `LOG\Aula03\BoasVindas` executando com as duas linhas novas.

### Intervalo (15 min, não letivo)

Slide 19.

### E4 — O primeiro programa por dentro (T+90 a T+120, 30 min)

- **Docente:** explica cada pedaço de `Console.WriteLine("Hello, World!");`, a execução de cima para baixo, a linha em branco e o comentário; mostra a correspondência `escreva` → `Console.WriteLine`; executa os dois exemplos resolvidos (tela inicial do jogo e ficha do treino), pedindo que a turma preveja a tela antes (15 min); conduz a AT03 (15 min).
- **Alunos:** nomeiam os pedaços da linha; preveem a tela dos exemplos; fazem o placar do jogo.
- **Recursos:** slides 20 a 26; `Codigo_Fonte/Exemplo_TelaInicialJogo` e `Codigo_Fonte/Exemplo_FichaTreino`; Material Teórico, seções 7 a 9.
- **Resultado esperado:** `AT03_Placar` compila e mostra a tela esperada.

### E5 — Erros de compilação (T+120 a T+145, 25 min)

- **Docente:** mostra os três avisos de erro (linha marcada, indicador e Lista de Erros) e os erros mais comuns (5 min); forma duplas e conduz a AT04 (15 min); corrige com a turma (5 min).
- **Alunos:** em dupla, encontram e corrigem os três erros pela Lista de Erros e preenchem a tabela.
- **Recursos:** slides 27 a 30; `Codigo_Fonte/AT04_CacaAosErros`; Guia do Visual Studio, seções 9 e 10.
- **Resultado esperado:** a maioria das duplas corrige os 3 erros e executa o aviso de 4 linhas.

### E6 — Desafio profissional (T+145 a T+200, 55 min)

- **Docente:** apresenta o desafio, a tela esperada e os critérios (5 min); indica a AT07 para quem precisa de apoio e a AT06 para quem termina antes; circula fazendo perguntas, sem dar a resposta (40 min); nos últimos 10 min, ajuda quem está com a Lista de Erros cheia e confere se todos salvaram em `LOG\Aula03`.
- **Alunos:** fazem a AT05 (ou a AT07); quem termina faz a AT06 (15 min).
- **Recursos:** slides 31 a 34; Visual Studio; o `AT05_fechamento.txt` revisado na E1; caderno de atividades.
- **Resultado esperado:** `AT05_BoasVindasTurno` compila sem erros e mostra a tela de boas-vindas; o pseudocódigo da Aula 2 está no código como comentário.

### E7 — Fechamento (T+200 a T+225, 25 min)

- **Docente:** executa a solução no projetor e confere com a turma, linha por linha (12 min); conduz o semáforo (5 min); antecipa a Aula 4 (3 min); confere nas pastas os projetos da AT05/AT07 (5 min).
- **Alunos:** comparam a própria tela com a do projetor; fazem a autoavaliação.
- **Recursos:** slides 35 a 37; `Material_do_Docente/Gabaritos/Codigo/AT05_BoasVindasTurno`.
- **Resultado esperado:** cada aluno sabe o que acertou e o que revisar; o docente tem o retrato da turma para a Aula 4.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 15 seções curtas: retomada da Aula 2; o que é uma linguagem de programação; características; compilada e interpretada; C# e .NET; a IDE Visual Studio (instalação, configuração e as cinco áreas); o primeiro programa por dentro; dois exemplos resolvidos (videogame e esporte); do pseudocódigo ao C#; erros de compilação; boas práticas; indústria; resumo; palavras novas; verificação.

**Guia da ferramenta:** `../Ferramentas/Guia_Visual_Studio.md` (e PDF, 9 páginas), novo, com 12 seções e as telas reais capturadas em 18/12/2026: instalação, criar o projeto, as áreas da tela, executar, alterar, erros, abrir um projeto pronto, terminal e problemas comuns.

**Apresentação:** `Apresentacao.pptx`, 37 slides em sequência didática (cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir), com anotações do apresentador, para uso do docente. Para os alunos, distribua `Apresentacao.pdf`, só com os slides.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 Community com a carga de trabalho de desenvolvimento da área de trabalho do .NET; .NET SDK 10; Terminal do Windows (só na AT06). |
| Como criar o projeto | No Visual Studio: **Criar um projeto** > modelo **Aplicativo do Console** (C#) > nome `BoasVindas`, local `LOG\Aula03` > Estrutura **.NET 10.0** > **Criar** (Guia, seções 2 a 5). Pelo terminal: `dotnet new console -n PlacarCLI` (Guia, seção 11). |
| Passo a passo | Guia do Visual Studio, seções 2 a 8; tutorial do docente, E3. |
| Código-fonte completo | `Material_do_Docente/Demonstracao_BoasVindas/Program.cs`, reproduzido abaixo. |
| Explicação do código | A linha com `//` é um comentário, ignorado pelo computador. Cada `Console.WriteLine("...")` escreve o texto entre as aspas e pula para a linha de baixo. As linhas são executadas de cima para baixo. Toda instrução termina com `;`. |
| Resultado esperado | Duas linhas no console, reproduzidas abaixo. |
| Exemplos de entrada e saída | Entrada: nenhuma (o programa só mostra mensagens; a leitura de dados é da Aula 4). Saídas: a da demonstração (abaixo) e as dos exemplos resolvidos (Material Teórico, seção 8). |
| Possíveis erros e correção | Material Teórico, seção 10; Guia do Visual Studio, seções 9 e 12; tutorial do docente, seção 4. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade, com as telas do Visual Studio de cada projeto (início e solução). |

Código da demonstração (`Demonstracao_BoasVindas/Program.cs`):

```csharp
// Meu primeiro programa em C#
Console.WriteLine("Olá, turma de Desenvolvimento de Sistemas!");
Console.WriteLine("Este é o nosso primeiro programa em C#.");
```

Saída real:

```text
Olá, turma de Desenvolvimento de Sistemas!
Este é o nosso primeiro programa em C#.
```

**Validação técnica (18/12/2026):** os 9 projetos da aula (2 exemplos, 2 projetos iniciais de atividade, 4 soluções e a demonstração) são gerados por `_fontes/codigo_a003.py` e foram compilados com o .NET SDK 10.0.100. Os 7 projetos que devem compilar compilaram com 0 erros e 0 avisos, e as saídas conferem com as telas do material; `AT04_CacaAosErros` e `AT07_BoasVindas_Lacunas` não compilam, como planejado. No **Visual Studio 2026 (versão 18) Enterprise**, de onde vêm as telas, foram executados a demonstração, o exemplo do jogo e as soluções da AT03, AT04, AT05 e AT07, e foram abertos os projetos iniciais da AT04 e da AT07, com a Lista de Erros. O `Exemplo_FichaTreino` foi executado só com `dotnet run`. A AT06 foi executada no Terminal do Windows. **Pendente:** conferir o mesmo roteiro na edição Community instalada no laboratório (PEN-05).

## F. Atividades

`Atividades/Atividades_Aula_003.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação | 8 min |
| AT02 | Prática guiada (Visual Studio) | 20 min |
| AT03 | Individual (Visual Studio) | 15 min |
| AT04 | Dupla (Visual Studio) | 15 min + 5 de correção |
| AT05 | Desafio profissional (Visual Studio) | 40 min |
| AT06 | Complementar, para alunos avançados (Terminal) | 15 min |
| AT07 | Apoio, para alunos com dificuldade | 40 min, no lugar da AT05 |

Anexos: a pasta `Codigo_Fonte/` (2 exemplos resolvidos e 2 projetos iniciais) e as telas esperadas em `Atividades/img/`.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_003.md`.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| LOG-CB13 e LOG-CB09 na tela de boas-vindas | Formativa por observação (sem nota) | Lista de verificação C1 a C4 | Projeto `AT05_BoasVindasTurno` (ou `AT07`); console; Lista de Erros vazia |
| Prática guiada e caça aos erros | Observação (sem registro individual) | Contagem no roteiro do docente | Projetos `BoasVindas` e `AT04` executando |
| LOG-CS01 | Observação (sem registro) | Rubrica de 4 níveis (Guia do docente) | Projetos na pasta com o nome pedido; pseudocódigo revisado; tempos cumpridos |
| Percepção do aluno | Autoavaliação | Semáforo | Contagem de cores por item |

O critério LOG-SA1-CR05 ("O projeto é criado, compilado e executado na IDE sem erros de compilação.") é treinado hoje (C2) e cobrado na Aula 4.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir):

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**: sequência didática, preparação, passo a passo de cada atividade com as telas do Visual Studio, erros esperados, perguntas, intervenções e rubrica.
- `Gabaritos/Gabarito_Aula_003.md` — respostas de todas as atividades, com as telas das soluções.
- `Gabaritos/Codigo/` — os 4 projetos de solução (AT03, AT04 corrigido, AT05 e AT07 completo).
- `Demonstracao_BoasVindas/` — o projeto da demonstração da E3.
- `img/tutorial_*.png` — telas do Visual Studio e do Terminal usadas no tutorial e no gabarito.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. Capacidades LOG-CB13 (PC p. 30) e LOG-CB09 (PC p. 29); conhecimentos 2, 2.1, 2.2, 2.3, 2.3.1, 2.3.2 (PC p. 29) e 4, 4.1, 4.3 (PC p. 30), conferidos com a ementa. |
| Está fundamentada na MSEP? | Sim. Elementos do plano de aula (p. 143), estratégias (p. 116 e 121), avaliação (p. 125 e 152), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 29-30), na grafia do PC. |
| O tempo das atividades é realista? | Sim para uma turma iniciante, com 10 min de folga na E6. A E3 depende de os computadores abrirem o Visual Studio rápido; reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim, `Material_Teorico.md`, mais o novo Guia do Visual Studio. |
| Existem exemplos práticos? | Sim: tela inicial de um jogo (videogame), ficha do treino de futsal (esporte) e a demonstração das boas-vindas da turma. |
| Existem atividades contextualizadas? | Sim: esporte e videogame (placar, jogo favorito) e fábrica (aviso da estampagem, boas-vindas do fechamento do turno), na Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 18/12/2026 (seção E). Conferência na edição Community do laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim, `Avaliacao/Criterios_e_Instrumentos_Aula_003.md`. |
| Existem instrumentos de avaliação? | Sim: lista de verificação do desafio, contagem da observação e semáforo. |
| As referências são verificáveis? | Sim. Endereços eletrônicos conferidos em 18/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: um comando só (`Console.WriteLine`), sem variáveis nem leitura do teclado, com apoio (AT07) e desafio extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: começa pela correção do pseudocódigo da Aula 2 e o leva para dentro do programa, como comentário, para a Aula 4. |
| Está registrada no cronograma? | Sim, LOG-A003 no cronograma mestre (data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| — | 18/12/2026 | Recorte definido pelo docente: Visual Studio primeiro (terminal demonstrado e repetido na AT06); o programa só mostra mensagens. Autorizada a captura das telas reais do Visual Studio. |
| v0.1 | 18/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 18/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"). |
