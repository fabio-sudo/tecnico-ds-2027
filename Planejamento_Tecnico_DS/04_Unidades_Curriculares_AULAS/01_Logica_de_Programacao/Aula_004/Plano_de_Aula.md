# LOG-A004 — Variáveis, tipos e cálculos do turno — entrega da SA1

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 18/12/2026 a 22/12/2026 · **Validação:** aprovada pelo docente responsável em 22/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
> Plano de ensino de LOG v0.2 aprovado em 15/12/2026. Aulas 1, 2 e 3 aprovadas (17/12/2026, 18/12/2026 e 18/12/2026). Recorte definido pelo docente em 18/12/2026: **ensino com exemplo, depois prova** (cerca de 110 min de ensino com exemplos de esporte e videogame e 80 min de prova individual, em que o aluno continua a AT05 da Aula 3 e programa os quatro indicadores); **o programa lê do teclado** (`Convert.ToInt32(Console.ReadLine())`, como pede o desafio da SA1: "leia os dados do turno"; só números inteiros, sem validação, que é da SA2); **CR01 e CR02 avaliados nos trabalhos das Aulas 2 e 3** (fluxograma e pseudocódigo da AT05 da Aula 2, revisados na Aula 3), sem tempo de prova. Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas: **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023); **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A004 |
| Número da aula | 4 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 01/03/2027 (segunda-feira) no cronograma mestre (ENC-0019). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária (hipótese do cronograma; horário real pendente, PEN-03). |
| Carga horária acumulada | 15,00 h de 75 h (20 %) |
| Tema | Variáveis, tipos e cálculos do turno — entrega da SA1 |
| Situação de aprendizagem | LOG-SA1 — Fechamento do turno na linha de estampagem. Aula 4 de 4 da SA: **entrega e avaliação somativa**. |
| Pré-requisitos | Aula 2: fluxograma e pseudocódigo do fechamento do turno, revisados com o feedback. Aula 3: criar, compilar e executar no Visual Studio; `Console.WriteLine`; o projeto `LOG\Aula03\AT05_BoasVindasTurno`. |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10, IDE principal no plano de ensino aprovado; calculadora do Windows. Confirmação dos softwares do laboratório com a TI: PEN-05. |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá **implementar em C# um programa de console que lê números do teclado, guarda-os em variáveis de tipo adequado, usa constantes e calcula com os operadores aritméticos**, sem cair na divisão de inteiros, e **testá-lo com casos de teste**, entregando o programa do fechamento do turno da SA1 com os quatro indicadores corretos nos três casos fornecidos.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB05 | Utilizar variáveis para armazenar valores durante a execução de um programa | PC p. 29 | Ficha do personagem (demonstração); AT01; variáveis lidas do teclado (AT03 e prova) |
| LOG-CB06 | Utilizar operadores aritméticos para realizar cálculos em expressões numéricas | PC p. 29 | Média no basquete; AT02 (percentual); AT04 (erros de cálculo); os quatro indicadores (prova) |
| LOG-CB12 | Manipular os diferentes tipos de dados na elaboração de programas | PC p. 30 | `int`, `double`, `string`; divisão de inteiros; conversão do texto digitado (`Convert.ToInt32`); CR03 da prova |
| LOG-CB09 | Utilizar lógica de programação para a resolução de problemas | PC p. 29 | Entrada, processamento e saída; casos de teste (AT03, AT04); o fechamento do turno (prova, CR04) |
| LOG-CB13 | Utilizar o ambiente integrado de desenvolvimento (IDE) | PC p. 30 | Criar, compilar e executar os projetos; Lista de Erros; CR05 da prova |

### Conhecimentos relacionados (ementa, PC p. 29)

| Item | Conhecimento | Profundidade nesta aula |
|---|---|---|
| 3 | Lógica de programação | Desenvolvido: entrada, processamento e saída num programa real |
| 3.1 | Variáveis | Desenvolvido: declarar, atribuir, nomear; tipos `int`, `double` e `string` |
| 3.2 | Constantes | Desenvolvido: `const` para valores fixos (meta, duração do turno, metros por volta) |
| 3.3 | Operadores | Introduzido: o que é um operador; ordem das contas e parênteses |
| 3.3.1 | Atribuição | Desenvolvido: o `=` guarda; `moedas = moedas + 10` |
| 3.3.2 | Aritméticos | Desenvolvido: `+`, `-`, `*`, `/`, `%`; divisão de inteiros; multiplicar por `100.0` antes de dividir |

O conhecimento 4.3 (Recursos e interfaces da IDE, PC p. 30), da Aula 3, é retomado no uso do Visual Studio. Operadores relacionais e lógicos e as decisões (`if`) são da SA2 (plano de ensino aprovado): por isso o programa não valida os números digitados.

### Capacidades socioemocionais

**LOG-CS01 — Demonstrar autogestão** (PC p. 30): **avaliada hoje**, critério gradual LOG-SA1-CR06 ("Autogestão: organiza as etapas da SA e cumpre o prazo de entrega (rubrica de 4 níveis)"), com as observações das Aulas 1 a 4 e a entrega da prova no prazo. Instrumento: ficha de observação com a rubrica (MSEP p. 127 e 129-133).

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.1 "Utilizando linguagens de programação". Hoje o programa da SA1 fica completo: lê os dados, calcula e mostra.
- **Na indústria:** indicadores do turno viram decisões de produção. Uma conta errada, como a divisão de inteiros que transforma 3 % de refugo em 0 %, esconde um problema da linha; por isso o programa é testado com casos conhecidos antes do uso, e os valores fixos ficam em constantes com nome.

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 29-30 |
| Elementos do plano de aula | MSEP p. 143 |
| Situação-problema da SA1 (entrega) | MSEP p. 116 |
| Exposição dialogada, demonstração, atividade prática, trabalho em grupo | MSEP p. 121 |
| Funções da avaliação (formativa e somativa) | MSEP p. 125 |
| Instrumentos: ficha de observação, prova prática, autoavaliação | MSEP p. 127, 128 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Mediação na prática docente | MSEP p. 152 |
| Menção (conversão depende do Regimento, PEN-04) | MSEP p. 153-157 |
| Feedback e recuperação | MSEP p. 157-158 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E3 e E4.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+10 | 10 | Devolutiva da Aula 3; as atividades de hoje; como vai ser a prova e os critérios | Exposição dialogada; feedback coletivo |
| E2 | T+10 a T+40 | 30 | Variáveis, tipos, constantes, nomes e atribuição; demonstração da ficha do personagem; AT01 | Exposição dialogada com demonstração; atividade prática |
| E3 | T+40 a T+75 | 35 | Operadores, divisão de inteiros, percentual e `:F1`; demonstração da média no basquete; AT02 | Exposição dialogada com demonstração; atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E4 | T+75 a T+110 | 35 | Ler do teclado; demonstração do treino de corrida; casos de teste; erros comuns; AT03; AT04 | Exposição dialogada com demonstração; atividade prática; trabalho em grupo (duplas) |
| E5 | T+110 a T+195 | 85 | Orientação (5 min) e **prova prática da SA1** (80 min): AT05 (AT07 apoio; AT06 complementar) | Avaliação prática individual com mediação |
| E6 | T+195 a T+225 | 30 | Entrega (5); correção com a solução executada (10); autoavaliação da SA1 (10); a SA1 em quatro aulas e próxima aula (5) | Exposição dialogada; feedback coletivo; autoavaliação |

**Conferência do tempo:** 10 + 30 + 35 + 35 + 85 + 30 = **225 min letivos**. Intervalo: 15 min, fora da soma. Ensino (E1 a E4): 110 min; prova e fechamento (E5 e E6): 115 min.

### E1 — Devolutiva e como vai ser a prova (T+0 a T+10, 10 min)

- **Docente:** comenta o que mais apareceu na lista C1 a C4 da Aula 3; retoma em 2 min um item do semáforo da Aula 3 com mais de 5 vermelhos, se houver; mostra as atividades de hoje; explica a prova (80 min, individual, consulta ao material e aos próprios projetos, sem consulta a colegas) e os critérios CR01 a CR06, dizendo que CR01 e CR02 já foram avaliados.
- **Alunos:** criam a pasta `LOG\Aula04`; abrem o projeto `LOG\Aula03\AT05_BoasVindasTurno` para conferir que está lá.
- **Recursos:** slides 1 a 5; registro rápido da Aula 3.
- **Resultado esperado:** a turma sabe como a aula e a prova vão funcionar; pasta criada.

### E2 — Variáveis e tipos (T+10 a T+40, 30 min)

- **Docente:** explica variável com o canto da tela de um jogo; a declaração (`int vidas = 3;`); os tipos `int`, `double` e `string` (ponto no código, vírgula na tela); a constante e as regras de nomes (12 min); demonstra o `Exemplo_FichaPersonagem` no Visual Studio, pedindo que a turma preveja os valores depois das atribuições (10 min); aplica e corrige a AT01 (8 min).
- **Alunos:** dizem o tipo de cada número da ficha do turno; preveem a tela do exemplo; fazem a AT01.
- **Recursos:** slides 6 a 13; `Codigo_Fonte/Exemplo_FichaPersonagem`; Material Teórico, seções 1 a 6.
- **Resultado esperado:** a maioria acerta 8 dos 10 itens da AT01.

### E3 — Contas no programa (T+40 a T+75, 35 min)

- **Docente:** apresenta os operadores e a ordem das contas (5 min); demonstra o `Exemplo_MediaBasquete` (int / int = 20; com `3.0`, 20,3), pedindo que a turma aposte antes (7 min); mostra o percentual com `100.0` e o `:F1` (5 min); conduz a AT02, fazendo junto: primeiro a versão errada (0,0 %), a explicação da turma e a correção (18 min).
- **Alunos:** apostam no resultado do exemplo; digitam, executam, explicam e corrigem a AT02.
- **Recursos:** slides 14 a 19; `Codigo_Fonte/Exemplo_MediaBasquete`; Material Teórico, seções 7 a 9.
- **Resultado esperado:** todos têm `AT02_Aproveitamento` mostrando 25,0 % e sabem explicar por que a primeira versão mostrou 0.

### Intervalo (15 min, não letivo)

Slide 20.

### E4 — Ler do teclado e testar (T+75 a T+110, 35 min)

- **Docente:** explica as duas linhas da leitura (`Console.Write` e `Convert.ToInt32(Console.ReadLine())`) e demonstra o `Exemplo_TreinoCorrida`, digitando 10 e 20 e depois 12 e 30; mostra a tabela de casos de teste e os erros comuns, com o CS0266 e a `FormatException` ao vivo (8 min); conduz a AT03 individual (12 min) e a AT04 em dupla, com 5 min de correção dentro dos 15 (15 min).
- **Alunos:** fazem a pontuação na corrida e conferem os dois casos; em dupla, calculam o esperado, executam, encontram e corrigem os dois erros da campanha.
- **Recursos:** slides 21 a 29; `Codigo_Fonte/Exemplo_TreinoCorrida`; `Codigo_Fonte/AT04_CampanhaComErros`; calculadora; Material Teórico, seções 10 a 13.
- **Resultado esperado:** a maioria termina a AT03 com os dois casos conferindo; as duplas encontram os dois erros e percebem que um caso só não basta.

### E5 — Prova prática da SA1 (T+110 a T+195, 85 min)

- **Docente:** orienta a prova (5 min, slides 30 a 36): o plano vira C#, o que fazer, as regras da fábrica, a tabela dos três turnos e os critérios; entrega a AT07 a quem precisa de apoio; atende primeiro, por 5 min, quem não atendeu C2 ou C3 na Aula 3 (recuperação contínua prevista na Aula 3); durante a prova, responde com perguntas, sem ditar código; confere com cada aluno que termina (cerca de 3 min por aluno), pelo procedimento da avaliação, e marca a lista de verificação.
- **Alunos:** criam `SA1_FechamentoTurno` em `LOG\Aula04` a partir do projeto da Aula 3, declaram as constantes, leem os três números, calculam e mostram os quatro indicadores, testam os três casos e preenchem a tabela (AT05 ou AT07); quem é conferido faz a AT06.
- **Recursos:** slides 30 a 36 (o 36 fica no projetor); caderno de atividades (AT05, AT06, AT07); `Codigo_Fonte/SA1_ponto_de_partida.txt`; lista de verificação da prova.
- **Resultado esperado:** `SA1_FechamentoTurno` compila e mostra os quatro indicadores certos nos três casos (CR03 a CR05).

### E6 — Entrega, correção e autoavaliação (T+195 a T+225, 30 min)

- **Docente:** recolhe os projetos ainda não conferidos (cópia da pasta para `Entrega_SA1`, com o nome do aluno) e as tabelas, **antes** de mostrar a solução (5 min); executa a solução no projetor com os três casos e discute os erros que o teste encontra, incluindo o arredondamento de 92,25 (10 min); aplica a autoavaliação da SA1 (10 min); fecha a SA1 e apresenta a Aula 5 (5 min).
- **Alunos:** entregam; comparam com a solução; preenchem a autoavaliação.
- **Recursos:** slides 37 a 42; `Material_do_Docente/Gabaritos/Codigo/SA1_FechamentoTurno`; folha `Atividades/Autoavaliacao_SA1`.
- **Resultado esperado:** todos os projetos entregues; autoavaliações recolhidas para o feedback individual da Aula 5.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 17 seções curtas: retomada da Aula 3; variável; tipos de dados; constantes; nomes; atribuição, com o exemplo da ficha do personagem; operadores aritméticos; a armadilha da divisão de inteiros, com o exemplo da média no basquete; mostrar números na tela; ler números do teclado, com o exemplo do treino de corrida; testar o programa; erros comuns com variáveis e tipos (mensagens reais); do pseudocódigo ao C#; indústria; resumo; palavras novas; verificação. As telas de código são capturas reais do Visual Studio.

**Guia da ferramenta:** `../Ferramentas/Guia_Visual_Studio.md`, da Aula 3, sem alteração. Seções usadas hoje: 2 a 5, 7, 9, 10 e 12.

**Apresentação:** `Apresentacao.pptx`, 42 slides em sequência didática (cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir), com anotações do apresentador, para uso do docente. Para os alunos, distribua `Apresentacao.pdf`, só com os slides. Os slides não trazem o código da solução da prova.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 Community com o .NET SDK 10. |
| Como criar o projeto | Os exemplos já vêm prontos em `Codigo_Fonte/` (abrir o `.csproj`, Guia do Visual Studio, seção 10). Os projetos das atividades são criados como na Aula 3: **Criar um projeto** > **Aplicativo do Console** (C#) > nome e local `LOG\Aula04` > **.NET 10.0** > **Criar** (Guia, seções 2 a 5). |
| Passo a passo | Tutorial do docente, E2 a E4. |
| Código-fonte completo | `Codigo_Fonte/Exemplo_TreinoCorrida/Program.cs`, reproduzido abaixo (as outras duas demonstrações: `Exemplo_FichaPersonagem` e `Exemplo_MediaBasquete`, no Material Teórico, seções 6 e 8). |
| Explicação do código | `const int MetrosPorVolta = 400;` declara um valor fixo. Cada par `Console.Write` / `Convert.ToInt32(Console.ReadLine())` mostra a pergunta, espera o número e o guarda numa variável `int`. As contas usam `1000.0` e `60.0` para o resultado ter casas decimais e ficam em variáveis `double`. `{quilometros:F1}` mostra o valor com uma casa decimal. |
| Resultado esperado | Com 10 voltas e 20 minutos: `Distância: 4000 metros (4,0 km)` e `Velocidade média: 12,0 km/h`. |
| Exemplos de entrada e saída | Abaixo: dois casos, com as saídas reais. |
| Possíveis erros e correção | Material Teórico, seção 12; tutorial do docente, seção 4; Gabarito, seção 5 (erros da prova). |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade, com as telas do Visual Studio de cada projeto (início e solução). |

Código da demonstração (`Exemplo_TreinoCorrida/Program.cs`):

```csharp
// Exemplo resolvido: o treino de corrida na pista
// O programa lê os números digitados, faz as contas e mostra o resultado.
const int MetrosPorVolta = 400;

// Entrada
Console.Write("Voltas na pista: ");
int voltas = Convert.ToInt32(Console.ReadLine());
Console.Write("Minutos de treino: ");
int minutos = Convert.ToInt32(Console.ReadLine());

// Processamento
int metros = voltas * MetrosPorVolta;
double quilometros = metros / 1000.0;
double horas = minutos / 60.0;
double velocidade = quilometros / horas;

// Saída
Console.WriteLine($"Distância: {metros} metros ({quilometros:F1} km)");
Console.WriteLine($"Velocidade média: {velocidade:F1} km/h");
```

Saídas reais (o número depois dos dois-pontos nas duas primeiras linhas é o digitado):

```text
Voltas na pista: 10
Minutos de treino: 20
Distância: 4000 metros (4,0 km)
Velocidade média: 12,0 km/h
```

```text
Voltas na pista: 12
Minutos de treino: 30
Distância: 4800 metros (4,8 km)
Velocidade média: 9,6 km/h
```

**Validação técnica.** Os 9 projetos da aula (3 exemplos, o projeto inicial da AT04 e 5 soluções: AT02, AT03, AT04 corrigido, SA1 e recuperação) são gerados por `_fontes/codigo_a004.py` e foram compilados com o .NET SDK 10.0.100 em 18/12/2026 e de novo em 22/12/2026: **0 erros e 0 avisos** nos 9, e todas as execuções com as entradas do material terminaram sem erro, com as saídas mostradas no material (inclusive os três casos da prova, o caso de parada total da AT06 e os três casos da recuperação). As fórmulas erradas da tabela de erros típicos (Gabarito, seção 5), a primeira versão da AT02 e as correções separadas da AT04 também foram executadas com o .NET 10. As mensagens dos erros CS0266, CS0029, CS0103, CS0165, CS0128 e CS0131 e a `FormatException` foram obtidas do compilador e do .NET em português em 18/12/2026. No **Visual Studio 2026 (versão 18) Enterprise**, de onde vêm as telas, o `Exemplo_FichaPersonagem` foi executado, e os demais projetos (com o exemplo do erro CS0266) foram abertos no editor; a execução com digitação no console do Visual Studio **não** foi capturada. **Pendente:** conferir o roteiro na edição Community do laboratório (PEN-05), inclusive a digitação no console e o comportamento da `FormatException` na depuração.

## F. Atividades

`Atividades/Atividades_Aula_004.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação | 8 min |
| AT02 | Prática guiada (Visual Studio, junto com o docente) | 18 min |
| AT03 | Individual (Visual Studio) | 12 min |
| AT04 | Dupla (Visual Studio) | 15 min, com 5 de correção |
| AT05 | Desafio profissional: **prova prática da SA1** (Visual Studio) | 80 min |
| AT06 | Complementar, para quem entregar antes (caso-limite: parada total) | 10 min |
| AT07 | Apoio, para alunos com dificuldade: a mesma prova com roteiro | 80 min, no lugar do enunciado da AT05 |

Anexos: a pasta `Codigo_Fonte/` (3 exemplos resolvidos, o projeto inicial da AT04 e o `SA1_ponto_de_partida.txt`), a imagem do código da AT04 em `Atividades/img/` e a folha `Atividades/Autoavaliacao_SA1.md`.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_004.md`.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| CR03, CR04 e CR05 da SA1 (LOG-CB05, CB06, CB09, CB12, CB13) | **Somativa** | Prova prática com lista de verificação (MSEP p. 128) | Projeto `SA1_FechamentoTurno`; console dos três casos; tabela preenchida |
| CR01 e CR02 da SA1 (LOG-CB01, CB04) | Somativa, sobre o trabalho das Aulas 2 e 3 | Lista de verificação do fluxograma | Arquivos da AT05 da Aula 2, revisados |
| CR06 da SA1 (LOG-CS01) | Somativa, gradual | Ficha de observação com rubrica de 4 níveis (MSEP p. 127) | Pastas e prazos das Aulas 1 a 4 |
| Percepção do aluno | Autoavaliação, sem nota | Folha de autoavaliação da SA1 (MSEP p. 129) | Folha preenchida, comparada com a lista no feedback |
| AT01 a AT04 | Formativa por observação | Contagem no roteiro do docente | Respostas e projetos |
| Recuperação paralela | Mesmos critérios | `Avaliacao/Recuperacao_SA1_Embalagem.md` | Projeto `Recuperacao_SA1_Embalagem` |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04): este material não define nota mínima, peso nem data da recuperação.

### Decisões da prova (propostas na v0.1 e aprovadas com ela em 22/12/2026)

1. **A tabela da prova traz os valores esperados** dos três casos, e o aluno anota o obtido. Alternativa: dar só as entradas e pedir o esperado na calculadora (mais exigente, cerca de 10 min a mais).
2. **Consulta permitida** ao Material Teórico, aos exemplos e aos próprios projetos; consulta a colegas, não.
3. **Interpretação do CR03:** minutos de parada como `int` ou `double` atendem; a constante da duração do turno é pedida, mas só a meta por hora é exigida; o `:F1` não é exigido (CR04 confere valores). No caso 3, 92,2, 92,25 e 92,3 atendem.
4. **AT07 (roteiro)** vale como prova, com os mesmos critérios, e o uso fica registrado na ficha de observação.
5. **Projetos não conferidos na aula** são recolhidos antes de a solução aparecer e conferidos depois, com o mesmo procedimento.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**: sequência didática, preparação, passo a passo de cada atividade com as telas do Visual Studio, condução da prova, erros esperados, perguntas de mediação, problemas de laboratório e registro.
- `Gabaritos/Gabarito_Aula_004.md` — respostas de todas as atividades, código de referência da prova, saídas reais dos três casos, tabela de erros típicos conferida, AT06 e recuperação.
- `Gabaritos/Codigo/` — os 5 projetos de solução (AT02, AT03, AT04 corrigido, SA1_FechamentoTurno e Recuperacao_Embalagem).
- `img/tutorial_*.png` — telas do Visual Studio usadas no tutorial e no gabarito.
- `../Avaliacao/` — critérios e instrumentos da SA1 (listas, rubrica, registro) e o caso da recuperação, entregue só a quem precisa.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. Capacidades LOG-CB05, LOG-CB06, LOG-CB09 (PC p. 29), LOG-CB12, LOG-CB13 e LOG-CS01 (PC p. 30); conhecimentos 3, 3.1, 3.2, 3.3, 3.3.1 e 3.3.2 (PC p. 29), os da linha LOG-A004 do plano de ensino aprovado. |
| Está fundamentada na MSEP? | Sim. Plano de aula (p. 143), estratégias (p. 116 e 121), avaliação (p. 125, 127-133), mediação (p. 152), menção (p. 153-157), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 29). |
| O tempo das atividades é realista? | Em princípio sim: o ensino foi reduzido ao essencial (três tipos, um comando de leitura). Risco: a conferência individual da prova (cerca de 3 min por aluno) cabe nos 80 min se os alunos terminarem em momentos diferentes; se muitos terminarem juntos, o restante é conferido depois da aula. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim, `Material_Teorico.md`, com três exemplos resolvidos e as telas reais. |
| Existem exemplos práticos? | Sim: ficha do personagem (videogame), média no basquete e treino de corrida (esporte), executados e com as saídas reais. |
| Existem atividades contextualizadas? | Sim: futsal, corrida do videogame e campanha do time (esporte e videogame) e o fechamento do turno na Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 18/12/2026 e 22/12/2026 (seção E). Conferência na edição Community do laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: os critérios CR01 a CR06 da SA1, com a interpretação aprovada em 22/12/2026 (seção G). |
| Existem instrumentos de avaliação? | Sim: prova prática com lista de verificação, lista do fluxograma, ficha de observação com rubrica, autoavaliação e registro da SA1. |
| As referências são verificáveis? | Sim. Endereços eletrônicos conferidos em 18/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: três tipos, uma forma de leitura, sem validação; apoio com roteiro (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: o programa da prova parte do projeto da Aula 3 e do pseudocódigo da Aula 2; as regras são as da ficha do turno da Aula 2; o arredondamento de 92,25 foi anunciado na Aula 1. |
| Está registrada no cronograma? | Sim, LOG-A004 no cronograma mestre (ENC-0019, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| — | 18/12/2026 | Recorte definido pelo docente: ensino com exemplo e depois prova; leitura pelo teclado; CR01 e CR02 avaliados nos trabalhos das Aulas 2 e 3. |
| v0.1 | 22/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 22/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da prova da seção G. |
