# LOG-A006 — Decisões: if/else, operadores lógicos e tabela-verdade

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 22/12/2026 · **Validação:** aprovada pelo docente responsável em 22/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
>
> **Base:**
>
> - Plano de ensino de LOG v0.2, aprovado em 15/12/2026.
> - LOG-SA2, aprovada em 15/12/2026.
> - Aulas 1 a 5 aprovadas (17/12, 18/12, 18/12, 22/12 e 22/12/2026).
>
> **Recorte definido pelo docente em 22/12/2026:**
>
> - **Só CRÍTICO ou não:** o programa da SA2 decide com um `if/else` com `||` se a leitura é CRÍTICA. A faixa ATENÇÃO e o `else if` (conhecimento 3.4.3) ficam para a Aula 7.
> - **Cartões V/F por equipe:** a gameficação da tabela-verdade é um jogo de rodadas nos slides, com cartões de papel V, F, E e OU e placar no quadro, sem aplicativo.
> - **Recusa de leituras inválidas na Aula 7**, junto com o `else if`.
> - **O código da SA2 fica no repositório da SA1**, como um projeto novo na mesma solução.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A006 |
| Número da aula | 6 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 15/03/2027 (segunda-feira) no cronograma mestre (ENC-0029). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 22,5 h de 75 h (30 %) |
| Tema | Decisões: if/else, operadores lógicos e tabela-verdade |
| Situação de aprendizagem | LOG-SA2 — Alerta de condição da prensa P-07. Aula 2 de 4 da SA (Aulas 5 a 8): **etapas 2, 3 e 4** (LOG-SA2, seção 13), no recorte "CRÍTICO ou não". |
| Pré-requisitos | Aula 2: fluxograma no draw.io. Aula 4: variáveis, `Convert.ToInt32` e o projeto da SA1. Aula 5: o repositório `LOG\Aula04\SA1_FechamentoTurno` com 3 commits e a tabela das faixas da P-07 no papel. |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10 (IDE principal no plano de ensino aprovado); draw.io no navegador; Git para Windows e Terminal do Windows (PowerShell); cartões de papel. A confirmação dos softwares do laboratório com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **avaliar condições** com operadores relacionais e com os operadores lógicos E, OU e NÃO, justificando o resultado pela tabela-verdade;
- **implementar decisões simples e compostas** em C# (`if` e `if/else`), testando os valores-limite;
- **representar a decisão no fluxograma** com o losango e as saídas Sim e Não, na mesma ordem do código;
- **classificar a leitura da prensa P-07 em CRÍTICO ou NÃO CRÍTICO**, com o fluxograma e o programa versionados no repositório da SA1.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB07 | Aplicar operadores lógicos para avaliar e combinar condições booleanas | PC p. 29 | Tabela-verdade; AT01 (jogo V/F); AT02 (`\|\|`); AT04 (o `&&` errado); AT05, Parte A; AT06 (`&&`) |
| LOG-CB08 | Utilizar estruturas condicionais para executar instruções com base em uma condição | PC p. 29 | Exemplos da barra, do "Passa de fase?" e dos cartões; AT02; AT04; AT05, Parte C |
| LOG-CB02 | Utilizar tomada de decisão para elaboração do algoritmo | PC p. 29 | AT05: decompor a regra da faixa CRÍTICO em duas condições |
| LOG-CB04 | Representar algoritmos por meio de fluxogramas, seguindo as convenções de símbolos e conexões | PC p. 29 | O losango; AT03; AT05, Parte B |

São as quatro capacidades da linha LOG-A006 do plano de ensino aprovado. A AT05 usa também os comandos do Git da Aula 5 (LOG-CB14, PC p. 30) para os dois commits de hoje, sem conteúdo novo de Git.

### Conhecimentos relacionados (ementa, PC p. 29)

| Item | Conhecimento | Profundidade nesta aula |
|---|---|---|
| 1.2.2 | Seleção | Desenvolvido: o programa escolhe um caminho conforme a condição |
| 1.3 | Fluxogramas | Retomado e ampliado: o losango de decisão, com as saídas rotuladas Sim e Não e o ponto de encontro |
| 3.3.3 | Lógicos | Desenvolvido: `&&`, `\|\|` e `!`; a tabela-verdade de E, OU e NÃO |
| 3.4 | Condicionais | Introduzido: a condição como expressão `bool` |
| 3.4.1 | Simples | Desenvolvido: `if` sem `else` (o aviso da barra de energia) |
| 3.4.2 | Composta | Desenvolvido: `if/else` (passa de fase, cartões, bônus, fim da partida, faixa CRÍTICO) |

Ficam para a Aula 7: 3.4.3 Encadeada (`else if`) e 4.3 Recursos e interfaces (o depurador), conforme a linha LOG-A007 do plano de ensino.

**Operadores relacionais** (`>`, `>=`, `<`, `<=`, `==`, `!=`): não aparecem nominalmente no item 3.3 da ementa. Eles são tratados como conhecimento instrumental para 3.4 Condicionais, como orienta a LOG-SA2, seção 17.

**Recurso de apoio:** o `Convert.ToDouble`, para ler as leituras com casas decimais da P-07. É o mesmo uso do `Convert.ToInt32` da Aula 4, com o tipo `double` escolhido na Aula 5.

### Capacidades socioemocionais

**LOG-CS02 — Demonstrar pensamento analítico** (PC p. 30), capacidade socioemocional da SA2.

- Critério gradual LOG-SA2-CR06: "Pensamento analítico: decompõe a regra em condições e justifica a ordem dos testes (rubrica de 4 níveis)."
- **Hoje: segunda observação, sem nível**, como na Aula 5: o docente anota o que observa na AT04 e na AT05, Parte A. O nível é atribuído na Aula 8 (Critérios, seção 4).

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - Hoje entram a **documentação** (o fluxograma coerente com o código) e o **versionamento** (um commit por etapa).
- **Objetivo da UC** (PC p. 29): "desenvolver algoritmos, por meio de lógica de programação e versionamento, para resolução de problemas".
- **Na indústria:** alarmes de máquina, inspeção de qualidade e intertravamentos de segurança são decisões com E e OU. Trocar um OU por um E num alarme faz o sistema avisar só quando os dois sensores estão ruins (Material Teórico, seção 14).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 29-30 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Situação-problema da SA2 (etapas 2 a 4) | MSEP p. 116 |
| Exposição dialogada, demonstração, atividade prática, trabalho em grupo | MSEP p. 121 |
| Gameficação: o jogo de cartas da tabela-verdade (AT01), com objetivos definidos pelas capacidades | MSEP p. 123 |
| Funções da avaliação (diagnóstica e formativa) | MSEP p. 125 |
| Instrumentos: ficha de observação, lista de verificação, autoavaliação | MSEP p. 127 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação (devolutiva da Aula 5) | MSEP p. 157-158 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E3 e E4.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+20 | 20 | Devolutiva da tabela das faixas e do semáforo da Aula 5; conferência do repositório da SA1 | Feedback coletivo; conferência individual |
| E2 | T+20 a T+55 | 35 | Condição e `bool`; operadores relacionais; E, OU, NÃO; tabela-verdade (17); AT01, o jogo V/F (18) | Exposição dialogada; **gameficação** (trabalho em grupo) |
| E3 | T+55 a T+105 | 50 | `if` e `if/else`; a barra de energia; demonstração "Passa de fase?" ao vivo; os cartões do futsal (25); AT02 (25) | Exposição dialogada com demonstração; atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E4 | T+105 a T+150 | 45 | O losango; do código ao fluxograma; o draw.io (7); AT03 (20); AT04 (18) | Demonstração; atividade prática individual; trabalho em grupo (duplas) |
| E5 | T+150 a T+200 | 50 | A SA2 hoje: CRÍTICO ou não; `Convert.ToDouble`; dois projetos na solução (5); AT05 (45) | Situação-problema; atividade prática individual com mediação |
| E6 | T+200 a T+225 | 25 | Correção da Parte A (8); conferência do repositório (6); o que o programa ainda não faz (4); semáforo (4); próxima aula (3) | Feedback coletivo; autoavaliação |

**Conferência do tempo:** 20 + 35 + 50 + 45 + 50 + 25 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- operadores e tabela-verdade (E2): 35 min;
- `if` e `if/else` em C# (E3 e AT04): 68 min;
- fluxograma com decisão (E4 sem a AT04): 27 min;
- SA2 (E5 e a correção da E6): 58 min;
- devolutiva, conferência e fechamento: 37 min.

### E1 — Devolutiva da Aula 5 (T+0 a T+20, 20 min)

- **Docente:**
    - apresenta os momentos da aula e as atividades (3 min);
    - devolve as fichas da AT05 da Aula 5 e mostra, sem expor ninguém, as leituras com mais erros (5 min);
    - retoma a frase do semáforo da Aula 5 com mais vermelhos (3 min);
    - pede o `git log --oneline` e o `git status` no repositório da SA1 e confere R1 a R6 de quem não foi conferido na Aula 5 (9 min).
- **Alunos:** comparam a ficha com a correção; abrem o Terminal na pasta da solução; criam a pasta `LOG\Aula06` e copiam os arquivos da aula.
- **Recursos:** slides 1 a 5; fichas da AT05 da Aula 5; Guia do Git, seção 17 (tela `git_13`).
- **Resultado esperado:** cada aluno tem o repositório da SA1 com 3 commits e `working tree clean`; quem não tem está anotado para a AT07 da Aula 5 no início da E5.

### E2 — Perguntas de verdadeiro ou falso (T+20 a T+55, 35 min)

- **Docente:**
    - parte da pergunta "o que o jogo precisa saber para mostrar GAME OVER?" e apresenta a condição e o `bool` (3 min);
    - mostra os seis operadores relacionais com `vidas = 3` e os dois cuidados: `=` e `==`; `>` e `>=` no limite (6 min);
    - apresenta E, OU e NÃO e como escolher lendo a regra em voz alta (6 min);
    - monta no quadro, com a turma, a tabela-verdade, e aplica ao futsal (2 min);
    - conduz a **AT01**: equipes de 4, 10 rodadas de V ou F e uma rodada bônus de E ou OU, com placar no quadro (18 min).
- **Alunos:** respondem em equipe, levantam os cartões ao sinal, explicam a resposta quando chamados.
- **Recursos:** slides 6 a 24; Material Teórico, seções 2 a 4; cartões V, F, E e OU (um jogo por equipe); caderno (AT01).
- **Resultado esperado:** a maioria das equipes acerta 8 das 10 rodadas e explica a resposta pela tabela-verdade.

### E3 — `if` e `if/else` (T+55 a T+105, 50 min)

- **Docente:**
    - apresenta o `if` (decisão simples) e o `if/else` (decisão composta), com a barra de energia da Aula 5 agora em código (11 min);
    - **demonstra** no Visual Studio, com o `Demonstracao_PassaDeFase`, a escrita ao vivo do `if (moedas >= 100 && energia > 0)` e as 4 execuções, com a turma prevendo cada saída (10 min);
    - mostra o exemplo dos cartões do futsal com `||` (4 min);
    - conduz a **AT02** fazendo cada passo junto com a turma: o `if` simples, a segunda condição com `||`, o `else` e a tabela de testes (25 min).
- **Alunos:** acompanham a demonstração prevendo as saídas; fazem a AT02 passo a passo, executando a cada passo.
- **Recursos:** slides 25 a 34; `Material_do_Docente/Demonstracao_PassaDeFase`; `Codigo_Fonte/AT02_BonusArtilheiro`; Material Teórico, seções 5 a 8; Guia do Visual Studio, seção 10.
- **Resultado esperado:** a maioria tem o programa da AT02 com o `if/else` e a tabela dos 5 casos certa.

### Intervalo (15 min, não letivo)

Sem slide próprio: o slide 34 fica na tela.

### E4 — A decisão no fluxograma (T+105 a T+150, 45 min)

- **Docente:**
    - apresenta o losango, a pergunta terminada com `?` e as saídas rotuladas (2 min);
    - compara, lado a lado, o código e o fluxograma do "Passa de fase?" (2 min);
    - mostra no draw.io como pôr o losango, escrever a pergunta e rotular as setas (3 min);
    - conduz a **AT03** (o fluxograma da AT02), circulando com a lista F1 a F4 (20 min);
    - conduz a **AT04** em dupla (o fim da partida de basquete 3x3) e a correção, com o teste real de corrigir um erro só (18 min).
- **Alunos:** desenham o fluxograma na ordem do código; em dupla, preveem pela regra, executam, comparam e corrigem.
- **Recursos:** slides 35 a 41; `Atividades/drawio`; `Codigo_Fonte/AT04_FimDePartida`; Guia do draw.io, seção 12; Material Teórico, seção 9.
- **Resultado esperado:** a maioria salva o `AT03_BonusArtilheiro.drawio` com F1 a F4; as duplas encontram o `&&` e o `>` e explicam qual caso mostrou cada erro.

### E5 — A SA2 hoje (T+150 a T+200, 50 min)

- **Docente:**
    - retoma a regra das faixas e apresenta o recorte de hoje (só a faixa CRÍTICO) e as etapas 2, 3 e 4 da SA2 (2 min);
    - mostra o `Convert.ToDouble` e o cuidado com a vírgula (2 min);
    - mostra que o programa da SA2 entra na mesma solução da SA1, como segundo projeto (1 min);
    - acompanha a **AT05**, conferindo S1 a S6 quando o aluno chama e indicando a AT07 a quem travar (45 min: Parte A 10, Parte B 15, Parte C 20).
- **Alunos:** montam a tabela-verdade no caderno; desenham o fluxograma e fazem o commit; criam o projeto `SA2_AlertaP07` no Terminal, escrevem o `if/else`, testam as leituras e fazem o segundo commit.
- **Recursos:** slides 42 a 49; Material Teórico, seções 10 a 12; `AT05_P07_inicio.drawio`; `SA2_ponto_de_partida.txt`; Guias do draw.io (seção 12), do Visual Studio (seção 13) e do Git (seção 17); AT07.
- **Resultado esperado:** a maioria cumpre S1 a S6: o repositório com 5 commits e o programa dando CRÍTICO nas leituras 5 e 7.

### E6 — Fechamento (T+200 a T+225, 25 min)

- **Docente:**
    - corrige a Parte A no quadro, com a turma ditando (8 min);
    - pede o `git log --oneline` de todos e confere S6 de quem ainda não foi visto (6 min);
    - mostra o que o programa ainda não faz, com os testes reais: a leitura 6 dá NÃO CRÍTICO, mas é ATENÇÃO; -300 °C dá NÃO CRÍTICO (4 min);
    - aplica o semáforo (4 min) e apresenta a Aula 7 (3 min).
- **Alunos:** corrigem a própria ficha; conferem o próprio histórico; dizem o que falta no programa; marcam o semáforo.
- **Recursos:** slides 50 a 54; caderno (Parte A e semáforo); Terminal.
- **Resultado esperado:** a Parte A corrigida; o histórico com 5 commits conferido; a turma sabe que a Aula 7 traz a faixa ATENÇÃO e a recusa de leituras inválidas.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 17 seções curtas:

1. retomada;
2. condições, `bool` e operadores relacionais;
3. E, OU, NÃO;
4. a tabela-verdade;
5. `if`;
6. `if/else` e o exemplo resolvido da barra de energia;
7. o exemplo resolvido "Passa de fase?" (`&&`);
8. o exemplo resolvido dos cartões do futsal (`||`);
9. o losango no fluxograma;
10. `Convert.ToDouble` e a vírgula;
11. a SA2 hoje;
12. dois projetos na mesma solução;
13. erros comuns, com as mensagens reais do compilador;
14. indústria;
15. resumo;
16. palavras novas;
17. verificação.

Os fluxogramas são arquivos reais do draw.io, exportados como imagem. As saídas do console são as das execuções reais.

**Guias das ferramentas (seções novas, acrescentadas no fim, sem mudar as anteriores):**

- `../Ferramentas/Guia_drawio.md`, seção 12: o losango e as saídas Sim e Não, com 3 telas reais;
- `../Ferramentas/Guia_Visual_Studio.md`, seção 13: dois projetos na mesma solução e o projeto de inicialização, com 2 telas reais;
- `../Ferramentas/Guia_Git.md`, seção 17: um projeto novo na mesma solução, com 4 telas reais do Terminal.

**Apresentação:** `Apresentacao.pptx`, 54 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem as respostas das rodadas da AT01 nem da correção da AT05: elas ficam nas anotações.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10. |
| Como criar o projeto | O projeto da demonstração já vem pronto, com as leituras e **sem** a decisão: `Material_do_Docente/Demonstracao_PassaDeFase`. O docente copia a pasta para `LOG\Demonstracao` e abre o projeto (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 3, E3 ("Demonstração — Passa de fase?"). |
| Código-fonte completo | Abaixo. O exemplo pronto, com a decisão, está em `Codigo_Fonte/Exemplo_PassaDeFase` (Material Teórico, seção 7). |
| Explicação do código | O programa lê as moedas e a energia (`int`). A condição `moedas >= 100 && energia > 0` só é verdadeira quando as duas partes são verdadeiras. O `if` mostra "PASSOU DE FASE!"; o `else`, "Ainda não: tente de novo.". |
| Resultado esperado | As 4 execuções da tabela abaixo, com a turma prevendo cada saída antes de o docente apertar Enter. |
| Exemplos de entrada e saída | Abaixo: as 4 execuções reais. |
| Possíveis erros e correção | O `;` depois do `)` (CS8641 num `if/else`; CS0642 num `if` simples); `=` no lugar de `==` (CS0029); a chave faltando (CS1513). Todos testados: Material Teórico, seção 13; `_fontes/erros_a006.py`. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade, com as telas reais do draw.io, do Visual Studio e do Terminal. |

Código do ponto de partida (`Demonstracao_PassaDeFase/Program.cs`):

```csharp
// Demonstração do docente (E3): passa de fase?
// Regra do jogo: passa de fase quem juntou pelo menos 100 moedas E ainda tem energia.
// As leituras já estão prontas. A decisão é escrita ao vivo, com a turma.

Console.Write("Moedas juntadas: ");
int moedas = Convert.ToInt32(Console.ReadLine());
Console.Write("Energia: ");
int energia = Convert.ToInt32(Console.ReadLine());
```

A decisão escrita ao vivo:

```csharp
if (moedas >= 100 && energia > 0)
{
    Console.WriteLine("PASSOU DE FASE!");
}
else
{
    Console.WriteLine("Ainda não: tente de novo.");
}
```

Execuções reais (`Codigo_Fonte/Exemplo_PassaDeFase`, mesmo código):

| Moedas | Energia | `moedas >= 100` | `energia > 0` | Saída |
|---|---|---|---|---|
| 120 | 50 | V | V | PASSOU DE FASE! |
| 100 | 1 | V | V | PASSOU DE FASE! |
| 99 | 80 | F | V | Ainda não: tente de novo. |
| 150 | 0 | V | F | Ainda não: tente de novo. |

```text
Moedas juntadas: 100
Energia: 1
PASSOU DE FASE!
```

**Validação técnica:** os 15 programas da aula foram compilados e executados com o .NET SDK 10.0.100 em 22/12/2026, com 0 erros e 0 avisos. São os exemplos, os pontos de partida, a demonstração, as soluções, os passos intermediários da AT02 e da AT04 e as versões erradas da SA2 (`&&` e `>`), que estão no Gabarito. O roteiro de Git da AT05 foi executado com o Git 2.51.2 (`_fontes/codigo_a006.py testar`), e as telas do Terminal e do Visual Studio são capturas reais.

**Não testado:** a execução da SA2 pelo botão verde do Visual Studio não foi capturada em tela. As leituras foram executadas com `dotnet run --project SA2_AlertaP07`, que roda o mesmo programa. As telas do Visual Studio mostram a escolha do projeto de inicialização e o código.

**Pendente (PEN-05):** conferir no laboratório:

- a edição Community do Visual Studio (as telas são da Enterprise);
- a versão do draw.io (a interface mudou desde as telas das Aulas 1 e 2);
- a tecla da barra vertical `|` nos teclados.

## F. Atividades

`Atividades/Atividades_Aula_006.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação com gameficação: jogo verdadeiro ou falso (equipes, cartões) | 18 min |
| AT02 | Prática guiada: o bônus do artilheiro (Visual Studio, junto com o docente) | 25 min |
| AT03 | Individual: o fluxograma do bônus do artilheiro (draw.io) | 20 min |
| AT04 | Dupla: fim da partida de basquete 3x3, caça aos erros (Visual Studio) | 18 min, com 5 de correção |
| AT05 | **Desafio profissional da SA2:** CRÍTICO ou não (caderno, draw.io, Terminal e Visual Studio); etapas 2 a 4 | 53 min (45 na E5 e 8 de correção na E6) |
| AT06 | Complementar, para quem terminar a AT05 antes: quando a prensa está NORMAL? (`&&`) | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com as telas esperadas | 45 min, no lugar das Partes B e C da AT05 |

Anexos:

- a pasta `Codigo_Fonte/` (3 exemplos resolvidos, os pontos de partida da AT02 e da AT04 e o `SA2_ponto_de_partida.txt`);
- a pasta `Atividades/drawio/` (legenda com o losango, os 3 fluxogramas dos exemplos e os arquivos iniciais da AT03 e da AT05);
- os cartões da AT01 e a página do semáforo no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_006.md`. Toda a avaliação de hoje é **formativa**: o resultado da SA2 é registrado na Aula 8.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Fluxograma com decisões (LOG-CB04), preparação do LOG-SA2-CR03; a evidência da linha LOG-A006 do plano de ensino | Formativa | Lista S1 a S6 (MSEP p. 129-133), itens S2 e S3 | `SA2_Fluxograma_P07.drawio` no repositório |
| Operador lógico e `if/else` da faixa CRÍTICO (LOG-CB07, CB08, CB02), preparação do LOG-SA2-CR01 e CR02 | Formativa | Lista S1 a S6, itens S1, S4 e S5 | Ficha da Parte A; o programa executando as leituras 5 e 7 |
| Repositório (LOG-CB14), preparação do LOG-SA2-CR05 | Formativa | Lista S1 a S6, item S6 | `git log --oneline` com 5 commits; `git status` |
| Jogo V/F (LOG-CB07) | Formativa, gameficação (MSEP p. 123) | Placar e tabela de respostas; o placar não vira nota | Respostas e explicações das equipes |
| Pensamento analítico (LOG-CS02), LOG-SA2-CR06 | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127) | AT04 e AT05, Parte A |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página do semáforo no caderno |
| AT02, AT03, AT04 e AT06 | Formativa por observação | Contagem no roteiro do docente | Programas e fluxogramas |
| Devolutiva da Aula 5 | Feedback e recuperação (MSEP p. 157-158) | Fichas da AT05 devolvidas; semáforo; conferência R1 a R6 | Fichas e repositórios |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (para validação)

1. **As respostas da AT01 e da correção da AT05 ficam só nas anotações dos slides**, porque o PDF da apresentação vai para os alunos ("Não disponibilize os gabaritos junto ao material do aluno").
2. **O projeto da SA2 é criado no Terminal** (`dotnet new console` e `dotnet sln add`), com o Visual Studio fechado. O Visual Studio abre a solução depois, já com os dois projetos, e é usado para escrever o código e executar. O motivo: é o mesmo Terminal dos commits da Aula 5, e os comandos têm a saída real documentada.
3. **Dois commits hoje** (o fluxograma e o código), um por etapa da SA2. O repositório chega a 5, acima dos 4 do LOG-SA2-CR05.
4. **A leitura 6 (60,0 e 7,0) sai NÃO CRÍTICO hoje**, e isso é dito à turma: ela é ATENÇÃO na regra completa, que entra na Aula 7. O slide 52 usa esse caso e uma leitura impossível para motivar a Aula 7.
5. **LOG-CS02 sem nível na Aula 6**, como na Aula 5: só anotações. O nível é atribuído na Aula 8.
6. **Casos de dúvida da lista S1 a S6** (Critérios, seção 2):
    - mensagens diferentes das sugeridas atendem se descrevem a mudança;
    - um commit só para o fluxograma e o código não atende S3, mas não é desfeito;
    - um fluxograma com dois losangos atende S2 só se o código também tiver dois `if`.
7. **O placar da AT01 não vira nota nem menção.** É só do jogo.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (inclusive a impressão dos cartões e o placar);
    - o passo a passo de cada atividade, com as telas reais do draw.io, do Visual Studio e do Terminal;
    - a demonstração ao vivo e os erros que vão aparecer, com as mensagens reais;
    - os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_006.md` — respostas de todas as atividades, com as saídas reais, inclusive as rodadas da AT01, os passos intermediários da AT02 e da AT04, as versões erradas da SA2 e o roteiro de Git da AT05.
- `Gabaritos/Codigo/` — as soluções da AT02, da AT04, da AT05 (`SA2_AlertaP07`) e da AT06.
- `Gabaritos/drawio/` e `Gabaritos/img/` — os fluxogramas das soluções da AT03 e da AT05.
- `Demonstracao_PassaDeFase` — o projeto da demonstração da E3, sem a decisão.
- `img/tutorial_01` a `tutorial_05` — as telas do draw.io usadas no tutorial.
- `../Avaliacao/` — critérios e instrumentos da aula (lista S1 a S6, observação do pensamento analítico, registro).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. Capacidades LOG-CB02, LOG-CB04, LOG-CB07 e LOG-CB08 (PC p. 29); socioemocional LOG-CS02 (PC p. 30); conhecimentos 1.2.2, 1.3, 3.3.3, 3.4, 3.4.1 e 3.4.2 (PC p. 29), os da linha LOG-A006 do plano de ensino aprovado. |
| Está fundamentada na MSEP? | Sim. Plano de aula (p. 143), situação-problema (p. 116), estratégias (p. 121), gameficação (p. 123), avaliação (p. 125, 127, 129-133), mediação (p. 152), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 29). Os operadores relacionais estão marcados como instrumentais (LOG-SA2, seção 17); o `Convert.ToDouble`, como recurso de apoio. O 3.4.3 fica para a Aula 7. |
| O tempo das atividades é realista? | Em princípio sim. Risco: a AT05 tem três partes e duas ferramentas novas na mesma etapa (o `dotnet sln add` e o projeto de inicialização). A AT07, o roteiro com telas, e a conclusão no início da Aula 7 cobrem quem não terminar. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 3 exemplos resolvidos, fluxogramas reais e os erros com as mensagens reais, e as seções novas dos três guias. |
| Existem exemplos práticos? | Sim: a barra de energia e o "Passa de fase?" (videogame), os cartões do futsal, o bônus do artilheiro e o fim da partida de basquete 3x3 (esporte). Todos executados, com as saídas reais. |
| Existem atividades contextualizadas? | Sim: o jogo de cartas, o campeonato de futsal da escola e a partida de basquete 3x3; a prensa P-07 da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 22/12/2026, com 0 erros e 0 avisos (seção E). Conferência no laboratório pendente (PEN-05). A execução pelo botão verde do Visual Studio não foi capturada (seção E). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a lista S1 a S6, ligada aos LOG-SA2-CR01, CR02, CR03 e CR05, e a observação do LOG-SA2-CR06 (seção G). |
| Existem instrumentos de avaliação? | Sim: lista de verificação S1 a S6, placar do jogo, ficha de observação, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas do Microsoft Learn e do draw.io conferidas em 22/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: uma estrutura nova por vez (`if`, depois `else`, depois o losango); a AT02 feita junto; exemplos de jogo e esporte; apoio com roteiro (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: a barra de energia da Aula 5 vira código; o losango completa os símbolos das Aulas 1 e 2; o `Convert.ToDouble` segue o `Convert.ToInt32` da Aula 4; o programa da SA2 entra no repositório da Aula 5. |
| Está registrada no cronograma? | Sim, LOG-A006 no cronograma mestre (ENC-0029, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| — | 22/12/2026 | Recorte definido pelo docente: só CRÍTICO ou não; cartões V/F por equipe; recusa de leituras inválidas na Aula 7; o código da SA2 no repositório da SA1. |
| v0.1 | 22/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 22/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
