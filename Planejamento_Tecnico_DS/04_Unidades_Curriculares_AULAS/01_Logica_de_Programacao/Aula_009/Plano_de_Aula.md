# LOG-A009 — Projeto Monitor de Turno: planejamento e laço while

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 22/12/2026 · **Validação:** aprovada pelo docente responsável em 22/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
>
> **Base:**
>
> - Plano de ensino de LOG v0.2, aprovado em 15/12/2026.
> - LOG-SA3, aprovada em 15/12/2026.
> - Aulas 1 a 8 aprovadas (17/12, 18/12, 18/12, 22/12, 22/12, 22/12, 22/12 e 22/12/2026).
>
> **Formato autorizado pelo docente em 22/12/2026 ("Pode começar"):**
>
> - **um comando novo só**, o `while`; o `for`, os contadores e os totais ficam para a Aula 10;
> - **primeiro no papel e no fluxograma**, com jogo, e depois no Visual Studio;
> - a turma **provoca o programa que nunca para**, encerra e corrige;
> - **o planejamento é em grupo**, num quadro de papel, e **o programa é individual**, no repositório de cada aluno.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A009 |
| Número da aula | 9 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 05/04/2027 (segunda-feira) no cronograma mestre (ENC-0043). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 33,75 h de 75 h (45 %) |
| Tema | Projeto Monitor de Turno: planejamento e laço `while` |
| Situação de aprendizagem | LOG-SA3 — Monitor de turno: histórico de leituras das prensas. **Aula 1 de 8 da SA** (Aulas 9 a 16): apresentação do projeto, planejamento em etapas e o menu, que inicia a Etapa 1 (LOG-SA3, seções 10 e 13). |
| Pré-requisitos | Aula 5: criar um repositório e gravar um commit. Aula 6: o losango no fluxograma e o operador `!=`. Aula 7: `if / else if / else`. |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; draw.io no navegador; Git para Windows e Terminal do Windows (PowerShell); folha grande, post-its de duas cores e canetão; caderno impresso. A confirmação dos softwares do laboratório com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **prever quantas vezes** um laço `while` repete, inclusive quando ele não começa ou nunca para;
- **representar a repetição no fluxograma**, com a seta que volta para a pergunta;
- **escrever um laço `while`** em C# com as três peças: o valor de antes, a pergunta e a mudança dentro do laço;
- **encerrar e corrigir** um programa que nunca para;
- **planejar em grupo** a primeira etapa de um projeto, em tarefas pequenas com condição de pronto;
- **criar o menu do Monitor de Turno**, que volta a aparecer até o usuário escolher Sair, num repositório próprio.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB03 | Criar estruturas de repetição para executar um conjunto de instruções várias vezes | PC p. 29 | O `while`: demonstração, AT01, AT02, AT03, AT05 e AT06 |
| LOG-CB09 | Utilizar lógica de programação para a resolução de problemas | PC p. 29 | Seguir a repetição no papel (AT01); achar por que o programa não para (AT03); dividir o projeto em tarefas (AT04); decidir o que fica dentro e fora do laço (AT05) |

São as duas capacidades da linha LOG-A009 do plano de ensino aprovado. São retomadas, sem conteúdo novo:

- LOG-CB04 — Representar algoritmos por meio de fluxogramas, seguindo as convenções de símbolos e conexões (PC p. 29): o losango com a seta que volta;
- LOG-CB08 — Utilizar estruturas condicionais para executar instruções com base em uma condição (PC p. 29): o `if / else if / else` dentro do laço;
- LOG-CB13 e LOG-CB14 (PC p. 30): o projeto novo no Visual Studio e o repositório da SA3, com os comandos da Aula 5.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 1.2.3 | Repetição | PC p. 29 | Desenvolvido: a ideia de "enquanto", a pergunta, o que se repete, o que vem depois |
| 3.5 | Laços de repetição | PC p. 29 | Introduzido: as três peças do laço, a volta, o laço infinito |
| 3.5.2 | Condicional (while) | PC p. 29-30 | Desenvolvido: a forma do `while`, a leitura dentro do laço, a decisão dentro do laço |

**Fora do recorte de hoje:** 3.5.1 Contador (for), que é da Aula 10. O `do ... while` não aparece na ementa e não é ensinado.

**Quadro A fazer, Fazendo, Feito.** É um recurso da SA3 ("Quadro Kanban simples da turma", LOG-SA3, seção 12), usado para acompanhar as etapas do projeto (LOG-SA3, seção 17). O conhecimento "Metodologia Kanban" pertence à UC de Levantamento de Requisitos (PC p. 33) e não é ensinado aqui.

### Capacidades socioemocionais

**LOG-CS04 — Demonstrar autonomia** (PC p. 30), capacidade socioemocional da SA3.

- Critério gradual LOG-SA3-CR06: "Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis)."
- **Hoje: primeira observação, sem nível.** O aluno conhece a ordem de busca (mensagem, material ou guia, colega, docente) e preenche o primeiro registro de decisões (AT05).

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - Hoje entram o **repositório** próprio do projeto e o **versionamento** da primeira tarefa pronta.
- **Objetivo da UC** (PC p. 29): "desenvolver algoritmos, por meio de lógica de programação e versionamento, para resolução de problemas".
- **Na indústria:** painéis de máquina mostram um menu que volta depois de cada operação; equipes de desenvolvimento dividem o trabalho em entregas pequenas e acompanham num quadro (Material Teórico, seção 11).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 29-30 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Projeto: etapas, entregas e prazos espaçados, acompanhamento | MSEP p. 118 |
| Exposição dialogada, atividade prática, trabalho em grupo | MSEP p. 121 |
| Gameficação: o jogo "quantas vezes?" (AT02) | MSEP p. 123 |
| Funções da avaliação (formativa) | MSEP p. 125 |
| Instrumentos: ficha de observação, portfólio, autoavaliação | MSEP p. 127, 128 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação (devolutiva da SA2) | MSEP p. 157-158 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E4 e E5.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+15 | 15 | Momentos da aula (2); devolutiva da SA2 (8); pasta `LOG\Aula09` e arquivos (5) | Feedback individual escrito e coletivo |
| E2 | T+15 a T+55 | 40 | A ideia de repetir (5); a seta que volta (4); AT01, a senha da fase, no papel e no draw.io (15); a forma do `while` (3); demonstração das vidas no Visual Studio (10); AT01, parte C (3) | Exposição dialogada com demonstração; atividade prática |
| E3 | T+55 a T+75 | 20 | AT02, o jogo "quantas vezes?" (20) | **Gameficação** (trabalho em grupo) |
| E4 | T+75 a T+105 | 30 | AT03, o narrador da partida, com o programa que nunca para (30) | Atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+105 a T+135 | 30 | A SA3 (6); o quadro (2); AT04, o planejamento em grupo (22) | Projeto; trabalho em grupo |
| E6 | T+135 a T+205 | 70 | O menu de hoje (3); AT05, o menu que volta até Sair (67) | Projeto; atividade prática individual com mediação |
| E7 | T+205 a T+225 | 20 | Um programa no projetor (5); o quadro (4); `git log` (3); semáforo (4); próxima aula (4) | Feedback coletivo; autoavaliação |

**Conferência do tempo:** 15 + 40 + 20 + 30 + 30 + 70 + 20 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- laço `while` nos treinos (E2, E3 e E4): 90 min;
- projeto: apresentação e planejamento (E5): 30 min;
- projeto: o menu e o repositório (E6): 70 min;
- devolutiva da SA2 e fechamento (E1 e E7): 35 min.

### E1 — Devolutiva da SA2 (T+0 a T+15, 15 min)

- **Docente:**
    - apresenta os momentos da aula e as atividades (2 min);
    - entrega a cada aluno a devolutiva da SA2, em papel: o resultado por critério, um ponto forte, um critério a melhorar e o que fazer, com a autoavaliação comentada (8 min);
    - conversa em voz baixa com quem vai para a recuperação, sem prometer data (PEN-04);
    - pede a pasta `LOG\Aula09` com os arquivos da aula (5 min).
- **Alunos:** leem a devolutiva; escrevem nela a frase "Na SA3 eu vou..."; criam a pasta e copiam os arquivos.
- **Recursos:** slides 1 a 5; folhas da devolutiva da SA2.
- **Resultado esperado:** cada aluno sabe um ponto forte e um ponto a melhorar, e tem os arquivos da aula.

### E2 — A repetição: papel, fluxograma e `while` (T+15 a T+55, 40 min)

- **Docente:**
    - pergunta quando um jogo "faz a mesma coisa de novo" e escreve a regra "enquanto houver vidas, a partida continua" (5 min);
    - mostra a seta que volta no fluxograma e compara com o `if` (4 min);
    - conduz a **AT01**, partes A e B (15 min: papel 5, draw.io 10);
    - mostra a forma do `while` (3 min);
    - **demonstra** no Visual Studio, com o `Demonstracao_Vidas`: o programa pergunta uma vez só; com o `while`, repete (10 min);
    - pede que executem o `AT01_SenhaDaFase` e comparem com a tabela (3 min).
- **Alunos:** respondem; preenchem a tabela da senha; ligam as caixas e desenham a seta que volta; preveem cada saída da demonstração; conferem.
- **Recursos:** slides 6 a 16; `Atividades/drawio/`; `Material_do_Docente/Demonstracao_Vidas`; `Codigo_Fonte/AT01_SenhaDaFase`; Guia do draw.io, seção 14; Material Teórico, seções 2 a 5.
- **Resultado esperado:** a maioria acerta que o programa pergunta 4 vezes e lê 3, e desenha a seta do último passo até a pergunta.

### E3 — Jogo: quantas vezes? (T+55 a T+75, 20 min)

- **Docente:** apresenta a atividade e as regras (2 min); conduz 7 rodadas de 2 min, com placar no quadro (14 min); faz a pergunta bônus (3 min); fecha com as três peças do laço (1 min).
- **Alunos:** em equipes de 4, preveem quantas vezes a mensagem aparece e respondem com os dedos, ao mesmo tempo.
- **Recursos:** slides 17 a 26; caderno (AT02); placar no quadro.
- **Resultado esperado:** a maioria das equipes acerta 5 das 7 rodadas e explica a 3 (zero vezes) e a 6 (nunca para).

### E4 — O narrador da partida (T+75 a T+105, 30 min)

- **Docente:** conduz a **AT03** fazendo junto: executar o ponto de partida (5 min); escrever o `while` em volta das linhas que já existem (10 min); provocar o programa que nunca para, encerrar e corrigir (10 min); marcar as três peças (5 min).
- **Alunos:** fazem a AT03 passo a passo; preenchem a tabela de testes; encerram com Parar Depuração.
- **Recursos:** slides 27 a 32; `Codigo_Fonte/AT03_NarradorDaPartida`; Guia do Visual Studio, seção 15; Material Teórico, seções 6 a 8.
- **Resultado esperado:** todos encerram um programa que nunca para, e a maioria tem o narrador repetindo até o lance 0.

### Intervalo (15 min, não letivo)

O slide 32 fica na tela.

### E5 — A SA3 e o planejamento em grupo (T+105 a T+135, 30 min)

- **Docente:**
    - apresenta o pedido do supervisor, as 4 etapas e as aulas das entregas (6 min);
    - explica o quadro A fazer, Fazendo, Feito e o combinado: o quadro é do grupo, o programa é de cada um (2 min);
    - conduz a **AT04** (22 min: ler 3, etapas 5, tarefas 8, quadro 3, andamento 3).
- **Alunos:** em grupos de 4, leem o pedido, escrevem os cartões das etapas e das tarefas e montam o quadro.
- **Recursos:** slides 33 a 38; folha grande, post-its de duas cores e canetão; Material Teórico, seção 9.
- **Resultado esperado:** cada grupo tem o quadro com 4 etapas e pelo menos 4 tarefas, com verbo e "Pronto quando".

### E6 — O menu que volta até Sair (T+135 a T+205, 70 min)

- **Docente:**
    - mostra a tela esperada e o que o programa faz com cada opção (3 min);
    - acompanha a **AT05**, conferindo M1 a M6 quando o aluno chama e indicando a AT07 a quem travar (67 min: Parte A 10, Parte B 20, Parte C 17, Parte D 15, conferência e quadro 5).
- **Alunos:** criam o projeto; escrevem o menu uma vez, testam e só depois colocam o `while`; criam o repositório e gravam o primeiro commit; põem as iniciais nos cartões; preenchem o registro de decisões.
- **Recursos:** slides 39 a 45; Material Teórico, seções 4 a 10; Guias do Visual Studio (seções 2 a 5 e 15) e do Git (seção 19); AT06; AT07.
- **Resultado esperado:** a maioria tem o menu voltando até o 0 e o repositório da SA3 com 1 commit.

### E7 — Fechamento (T+205 a T+225, 20 min)

- **Docente:**
    - executa no projetor o programa de um voluntário e pede à turma as três peças do laço (5 min);
    - pede que os grupos atualizem o quadro e recolhe os quadros ou marca o lugar deles na parede (4 min);
    - pede o `git log --oneline` e o `git status` de todos (3 min);
    - aplica o semáforo (4 min);
    - apresenta a Aula 10: o laço `for`, contadores e totais, e a entrega da Etapa 1 (4 min).
- **Alunos:** apontam as peças do laço; movem os cartões; conferem o próprio repositório; marcam o semáforo.
- **Recursos:** slides 46 a 49; quadros; caderno (semáforo); Terminal.
- **Resultado esperado:** o quadro mostra o que falta; o semáforo é recolhido; a turma sabe o que entrega na Aula 10.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 14 seções curtas:

1. retomada;
2. repetir "enquanto": a ideia;
3. a seta que volta no fluxograma;
4. o laço `while` em C#, com o exemplo resolvido das vidas e as três peças;
5. o exemplo resolvido das voltas do treino;
6. o programa que nunca para;
7. onde fica cada linha: antes, dentro ou depois do laço;
8. a decisão dentro da repetição;
9. a SA3: o projeto, as etapas, o quadro e o menu;
10. erros comuns, com os testes reais;
11. indústria;
12. resumo;
13. palavras novas;
14. verificação.

Os fluxogramas são arquivos reais do draw.io, exportados como imagem. As saídas do console são as das execuções reais.

**Guias das ferramentas (seções novas, acrescentadas no fim, sem mudar as anteriores):**

- `../Ferramentas/Guia_drawio.md`, seção 14: a seta que volta, com 5 telas reais;
- `../Ferramentas/Guia_Visual_Studio.md`, seção 15: como encerrar e corrigir o programa que nunca para, com 2 telas reais novas;
- `../Ferramentas/Guia_Git.md`, seção 19: o repositório novo da SA3, com 3 telas reais do Terminal.

**Apresentação:** `Apresentacao.pptx`, 49 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem as respostas da AT01 e da AT02 nem o código pronto do menu: isso fica nas anotações e no gabarito.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10. |
| Como criar o projeto | O projeto da demonstração já vem pronto: `Material_do_Docente/Demonstracao_Vidas`. O docente copia a pasta para `LOG\Demonstracao` e abre o projeto (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 3, E2 ("Demonstração — As vidas do jogo"). |
| Código-fonte completo | Abaixo. O exemplo pronto está em `Codigo_Fonte/Exemplo_Vidas` (Material Teórico, seção 4). |
| Explicação do código | O ponto de partida pergunta uma vez e termina, mesmo com 2 vidas. O `while (vidas > 0)` e as chaves fazem o mesmo trecho repetir até `vidas` chegar a 0. |
| Resultado esperado | Antes: com 2, mostra uma vez a mensagem e FIM DE JOGO. Depois: com 2, 1 e 0, mostra a mensagem três vezes e FIM DE JOGO uma vez. |
| Exemplos de entrada e saída | Abaixo: as execuções reais. |
| Possíveis erros e correção | A leitura fora das chaves (nunca para), o `;` depois do `while (...)` (nada aparece), a falta das chaves e o `int` repetido dentro do laço (CS0136). Todos testados: Material Teórico, seção 10; Gabarito, seção 8. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade, com telas reais. |

Código do ponto de partida (`Demonstracao_Vidas/Program.cs`), sem os comentários:

```csharp
int vidas = 3;

Console.WriteLine("A partida continua!");
Console.Write("Quantas vidas restaram? ");
vidas = Convert.ToInt32(Console.ReadLine());

Console.WriteLine("FIM DE JOGO");
```

Depois da demonstração (o mesmo código de `Codigo_Fonte/Exemplo_Vidas`):

```csharp
int vidas = 3;

while (vidas > 0)
{
    Console.WriteLine("A partida continua!");
    Console.Write("Quantas vidas restaram? ");
    vidas = Convert.ToInt32(Console.ReadLine());
}

Console.WriteLine("FIM DE JOGO");
```

Execuções reais:

| Versão | Valores digitados | "A partida continua!" | "FIM DE JOGO" |
|---|---|---|---|
| Ponto de partida | 2 | 1 vez | 1 vez |
| Com o `while` | 2, 1, 0 | 3 vezes | 1 vez |
| Com o `while` | 0 | 1 vez | 1 vez |
| Com o `while` | 3, 3, 1, 0 | 4 vezes | 1 vez |

**Validação técnica:**

- 29 programas da aula foram testados com o .NET SDK 10.0.100 em 22/12/2026: os exemplos, os pontos de partida, a demonstração, os programas das 7 rodadas da AT02, as soluções e as versões com erro, que estão no Gabarito.
- 27 compilaram com 0 erros. Os outros 2 (o `int` repetido dentro do laço e o `=` no lugar da comparação) não compilam de propósito: os erros CS0136 e CS0029 são os que o aluno vai ver. Um dos 27, o do `;` depois do `while (...)`, compila com o aviso CS0642, também de propósito.
- Os programas que nunca param foram executados por alguns segundos e encerrados pelo teste. O encerramento com Ctrl + C foi testado com o narrador que nunca para: ele terminou com o código 0xC000013A.
- O roteiro de Git da AT05 (1 commit, 4 arquivos) foi executado com o Git 2.51.2 (`_fontes/codigo_a009.py testar`).
- As telas do Terminal, do editor do Visual Studio e do draw.io são capturas reais. A sequência da seta que volta foi feita de verdade no draw.io.

**Não testado:**

- o botão Parar Depuração com o programa que nunca para, dentro do Visual Studio (a tela dos botões é a da Aula 7);
- a edição Community do Visual Studio (as telas são da Enterprise).

**Pendente (PEN-05):** conferir no laboratório a edição Community do Visual Studio, a versão do draw.io e o encerramento do programa que nunca para, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_009.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação: a senha da fase (papel, draw.io e conferência no Visual Studio) | 18 min |
| AT02 | Fixação com gameficação: o jogo "quantas vezes?" (equipes, com os dedos) | 20 min |
| AT03 | Prática guiada: o narrador da partida e o programa que nunca para (Visual Studio) | 30 min |
| AT04 | Equipe: o quadro do Monitor de Turno (papel e post-it) | 22 min |
| AT05 | **Desafio profissional da SA3:** o menu que volta até Sair, com o primeiro commit (Visual Studio e Terminal) | 67 min |
| AT06 | Complementar, para quem terminar a AT05 antes: adivinhe a camisa do craque | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com as telas esperadas | 67 min, no lugar do enunciado da AT05 |

Anexos:

- a pasta `Codigo_Fonte/` (2 exemplos resolvidos, o programa da AT01 e o ponto de partida da AT03);
- a pasta `Atividades/drawio/` (os 2 fluxogramas dos exemplos e as caixas da AT01);
- as tabelas da AT01 a AT05, o registro de decisões e a página do semáforo, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_009.md`. Toda a avaliação de hoje é **formativa**: nenhum critério da SA3 recebe registro. A Etapa 1 entra no portfólio na Aula 10 (plano de ensino, linha LOG-A010).

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Menu funcionando (LOG-CB03, CB09), a evidência da linha LOG-A009 e preparação do LOG-SA3-CR01 | Formativa | Lista M1 a M6 (MSEP p. 129-133), itens M1 a M4 | O programa executando os testes 1 a 5 |
| Repositório da SA3 (LOG-CB14), preparação do LOG-SA3-CR05 | Formativa | Lista M1 a M6, item M5 | `git log --oneline` com 1 commit; `git status` |
| Quadro de etapas (LOG-CB09), a evidência da linha LOG-A009 | Formativa, do grupo | Conferência Q1 a Q4 | O quadro do grupo |
| Jogo "quantas vezes?" (LOG-CB03) | Formativa, gameficação (MSEP p. 123) | Placar e tabela de respostas; o placar não vira nota | Respostas e explicações das equipes |
| Autonomia (LOG-CS04), LOG-SA3-CR06 | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127) | O registro de decisões da AT05 |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página do semáforo no caderno |
| AT01, AT03 e AT06 | Formativa por observação | Contagem no roteiro do docente | Tabelas, fluxogramas e programas |
| Resultado da SA2 | Feedback e recuperação (MSEP p. 157-158) | Folha da devolutiva | Registro da SA2 (Critérios da Aula 8) |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (para validação)

1. **O Monitor de Turno tem pasta e repositório próprios** (`LOG\SA3_MonitorDeTurno`), separados do repositório da SA1 e da SA2. É esse repositório que vai para o GitHub na Aula 15.
2. **Um padrão só de laço:** a variável começa com um valor que deixa entrar, a pergunta vem no `while` e a leitura fica dentro. O `do ... while` não é ensinado, porque não está na ementa.
3. **O valor de antes no menu é -1** ("ainda não escolheu nenhuma opção"), já usado no narrador da AT03.
4. **Na AT05, o menu é escrito primeiro uma vez, sem `while`**, e testado. O laço entra depois, em volta do que já funciona.
5. **As opções 1 e 2 respondem "em construção".** O registro das leituras entra nas próximas etapas.
6. **O quadro é de papel, um por grupo**, e fica na sala até a Aula 16. Nenhum aluno precisa criar conta em site.
7. **O cartão vai para Feito quando todos do grupo testaram a tarefa**, com as iniciais no cartão, porque o programa é individual.
8. **A seta que volta pode ficar reta:** vale de onde sai e aonde chega. O desenho com cantos é ensinado, mas não é exigido.
9. **Letras no lugar do número ainda param o programa** (`FormatException`, teste real). O material avisa o aluno; o tratamento fica para outra aula da SA3.
10. **LOG-CS04 sem nível hoje:** só anotações, a partir do registro de decisões.
11. **O placar da AT02 não vira nota nem menção.**
12. **Casos de dúvida da lista M1 a M6** (Critérios, seção 2): menu copiado várias vezes não atende M1; "Opção inválida" depois do 0 não atende M2; repositório criado dentro da pasta da SA1 não atende M5.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (materiais do quadro, devolutivas da SA2, teste do laço infinito);
    - o passo a passo de cada atividade, com telas reais;
    - a demonstração ao vivo e os erros que vão aparecer;
    - os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_009.md` — respostas de todas as atividades, com as saídas reais e as versões com erro testadas.
- `Gabaritos/Codigo/` — as soluções da AT03, da AT05 (`SA3_MonitorDeTurno_aula9`) e da AT06.
- `Gabaritos/drawio/` e `Gabaritos/img/` — os fluxogramas das soluções da AT01, da AT03 e da AT05.
- `Demonstracao_Vidas` — o projeto da demonstração da E2.
- `../Avaliacao/` — critérios e instrumentos da aula (lista M1 a M6, conferência do quadro, observação da autonomia, registro) e a folha em branco da devolutiva da SA2.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha LOG-A009 do plano de ensino aprovado: LOG-CB03 e CB09 (PC p. 29); socioemocional LOG-CS04 (PC p. 30); 1.2.3, 3.5 e 3.5.2 (PC p. 29-30). |
| Está fundamentada na MSEP? | Sim. Projeto (p. 118), estratégias (p. 121), gameficação (p. 123), avaliação (p. 125, 127-133), plano de aula (p. 143), mediação (p. 152), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 29-30). O quadro é recurso da SA3; a Metodologia Kanban é de outra UC (PC p. 33). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: o desenho da seta que volta no draw.io e a AT05, que cria projeto e repositório. A seta reta é aceita, e a AT07 traz as telas esperadas. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 2 exemplos resolvidos, o teste de mesa do laço, o programa que nunca para e as seções novas dos três guias. |
| Existem exemplos práticos? | Sim: as vidas do jogo e a senha da fase (videogame); as voltas do treino, o narrador da partida e a camisa do craque (esporte). Todos executados. |
| Existem atividades contextualizadas? | Sim: jogos, futsal da escola e o Monitor de Turno da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 22/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a lista M1 a M6, ligada aos LOG-SA3-CR01 e CR05; a conferência do quadro; a observação do LOG-SA3-CR06. |
| Existem instrumentos de avaliação? | Sim: lista de verificação, conferência do quadro, placar do jogo, ficha de observação, semáforo, folha da devolutiva e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 22/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: um comando novo; papel e fluxograma antes do código; o menu funciona uma vez antes de repetir; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: devolve o resultado da SA2; usa o losango da Aula 6, o `if / else if / else` da Aula 7 e os comandos do Git da Aula 5. |
| Está registrada no cronograma? | Sim, LOG-A009 no cronograma mestre (ENC-0043, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| — | 22/12/2026 | Formato autorizado pelo docente: só o `while`; papel e fluxograma antes do código; o programa que nunca para; planejamento em grupo e programa individual. |
| v0.1 | 22/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 22/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
