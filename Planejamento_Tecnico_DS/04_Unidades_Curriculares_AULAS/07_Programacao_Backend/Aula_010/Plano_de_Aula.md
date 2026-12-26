# BE-A010 — Perguntas para a lista: consultas, tipo anônimo e classe aninhada

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 25/12/2026 · **Validação:** aprovada pelo docente responsável em 26/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA2, aprovada em 24/12/2026.
> - BE-A001 a BE-A009 v0.1, aprovadas em 25/12/2026.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula começa por **três `foreach` quase iguais**: a turma acha o esqueleto que se repete;
> - os gestos da consulta aparecem primeiro em **cartas de jogadores**, na mesa: separar, pôr em fila, contar, somar e fazer montes;
> - as **mesmas 12 cartas** estão no programa do treino; depois, a oficina responde a **cinco cartões do supervisor**;
> - um conceito por vez: a seta, a lista nova, a fila, os montes e, por último, o tipo sem nome.
>
> Empresa, pessoas, times e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A010 |
| Número da aula | 10 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 18/06/2027 (sexta-feira) no cronograma mestre (ENC-0095). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). No mesmo cronograma, a Aula 9 é na **véspera**, e a Aula 11, em 24/06/2027. |
| Modalidade | Presencial. A atividade não presencial BE-NP1b, entregue na Aula 9, está em andamento. |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 37,5 h das 195 h presenciais da UC |
| Tema | Consultas na lista (LINQ), classe interna e tipo anônimo |
| Situação de aprendizagem | BE-SA2 — Uma oficina, muitos equipamentos. **Aula 4 de 6 da SA** (Aula 10 da UC): Etapa 4, "Consultar a lista de ordens" (BE-SA2, seção 13). **Em dupla.** |
| Pré-requisitos | A oficina da Aula 9, no repositório da dupla, com as listas `equipamentos`, `inspecoes` e `ordens`. Back-End, Aulas 1 a 9: `List` e `foreach`, propriedades, métodos que respondem, a interface. De Lógica: contador e acumulador (Aula 10). |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; Git para Windows e Terminal do Windows (PowerShell); GitHub, no navegador; as cartas da AT02, um jogo para cada quatro alunos; os cartões da AT05, uma folha por dupla; caderno impresso. **A AT05 usa internet** para o `git pull` e o `git push`, e há um plano B. A confirmação dos softwares e do acesso com a TI está pendente (PEN-05), e a das contas do GitHub também (PEN-10). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **reconhecer**, em três `foreach` diferentes, o esqueleto que se repete;
- **escolher** o gesto certo para uma pergunta: separar, pôr em fila, contar, somar, fazer montes ou copiar só o que interessa;
- **escrever** a consulta com a seta e **ler em voz alta** a pergunta que ela faz para cada item;
- **distinguir** a resposta que é uma lista, com `ToList()`, da que é um número;
- **copiar** só os dados que interessam para um tipo anônimo, sem criar uma classe;
- **dizer** quem pode usar uma classe com nome, uma classe aninhada e um tipo anônimo;
- **responder**, em dupla, a cinco perguntas do supervisor sobre a lista de ordens e a uma pergunta de outra dupla.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | PC p. 48 | As perguntas são feitas a uma lista de objetos, pelos dados e pelos métodos deles; a classe aninhada e o tipo anônimo |
| BE-CT03 | Aplicar técnicas de código limpo (clean code) | PC p. 48 | O contador e o acumulador feitos à mão saem do programa; uma consulta por pergunta, com um gesto em cada linha e um nome que explica a resposta |

São as capacidades da linha BE-A010 do plano de ensino aprovado.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 4.3.3 | Anônima | PC p. 49 | Desenvolvido na forma do C\#: o **tipo** anônimo, com `Select` e `new { }`, no treino e na oficina |
| 4.3.2 | Interna | PC p. 49 | Apresentado: a classe aninhada `Gol`, dentro da `Partida`, para ler, executar e testar o acesso |

**Uma diferença entre as linguagens.** A ementa fala em classe **anônima**. No Java, ela é uma classe sem nome que cumpre um contrato. O C\# tem o tipo anônimo, que só guarda dados. A BE-SA2 já traz essa observação: a aula mostra a diferença, sem pedir que o aluno a decore (Material Teórico, seção 11).

**As consultas (LINQ)** não têm um item próprio na ementa. Estão na linha BE-A010 do plano de ensino aprovado: são o meio de percorrer listas de objetos e de criar o tipo anônimo.

**Fora do recorte de hoje:** gravar as ordens em arquivo (Aula 11); a escrita de consulta com `from` e `select`; a execução adiada, o desempate e a fila de montes, que só aparecem se alguém perguntar (Gabarito, seção 8).

### Capacidades socioemocionais

O plano de ensino aprovado não traz capacidade socioemocional na linha BE-A010. A capacidade da SA2 é **BE-CS03 — Demonstrar inteligência emocional** (PC p. 49). A dupla continua, com os papéis trocados: há uma **quarta observação, sem nível**, com a mesma ficha. O fato novo de hoje é a conversa entre duas duplas quando as respostas não batem.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Raciocínio Lógico e Análise de Dados | Traduzir uma pergunta em gestos (AT02, AT05 e o jogo do fechamento); prever quais respostas mudam quando um dado muda (AT05, T1) |
| Leitura e Comunicação | Ler a seta em voz alta (AT03); escrever uma pergunta que outra dupla entenda (AT05, Parte D) |
| Relações no trabalho | O cartão 4 mostra ordens por técnico. A conversa: um número não diz quem trabalha melhor |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: distinguir os times pela cor | Daltonismo | O nome do time está escrito em cada carta |
| AT02: ler as cartas | Baixa visão | Imprimir uma folha ampliada, em A3, ou entregar o arquivo no computador da pessoa |
| AT02: a pressa do jogo | Tempo de resposta ou ansiedade | Tirar o ponto do primeiro grupo; vale só o acerto |
| AT02: mexer nas cartas | Coordenação motora | A pessoa diz para onde vai cada carta, e o grupo move |
| AT03: ler a seta em voz alta | Fala ou timidez | Ler em dupla, ou apontar as partes da frase no slide |
| AT05: ler a pergunta e escolher o gesto | Leitura | Outra pessoa lê o cartão; os seis gestos ficam no quadro o tempo todo |
| AT05: trabalhar em dupla e trocar com outra dupla | Dificuldade de interação | Manter o arranjo combinado na Aula 7; trocar o cartão por escrito |
| Letra pequena no projetor | Baixa visão | Entregar o caderno ampliado e, depois da AT02, o PDF dos slides |
| AT05: 76 minutos de trabalho | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo; parar no cartão 3 já cumpre o principal |
| Jogo do fechamento: mostrar o número com os dedos | Mobilidade das mãos | Escrever o número no papel ou dizer em voz alta |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - O supervisor recebe a resposta, e não a lista inteira. Isso é **usabilidade**. O dado muda, e as respostas mudam junto, sem mexer no código. Isso é **qualidade**.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - **Boas práticas:** uma consulta por pergunta, com nome claro. **Versionamento:** um commit que apaga mais do que escreve.
- **Na indústria:** loja virtual, painel de fábrica e banco de dados (Material Teórico, seção 16).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 48, 49 e 51 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Situação-problema e estratégia desafiadora | MSEP p. 116 e 137 |
| Exposição dialogada, atividade prática | MSEP p. 121 |
| Gameficação | MSEP p. 123 |
| Funções da avaliação (diagnóstica e formativa) | MSEP p. 125 |
| Instrumentos: ficha de observação e autoavaliação | MSEP p. 127 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Diagnóstico e mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E3 e E4.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+22 | 22 | O caminho de hoje (2); a frase com mais vermelhos e as dúvidas da BE-NP1b (4); AT01, três perguntas (14); o esqueleto repetido (2) | Exposição dialogada; atividade prática; avaliação diagnóstica |
| E2 | T+22 a T+44 | 22 | AT02, as cartas do campeonato (14); os gestos têm nome (3); quem passou do limite (5) | **Gameficação**; exposição dialogada; demonstração |
| E3 | T+44 a T+85 | 41 | AT03, as perguntas do campeonato (38); qual `foreach` fica (3) | Atividade prática guiada; exposição dialogada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E4 | T+85 a T+117 | 32 | AT04, montes, mural e súmula (28); três lugares para uma classe (4) | Atividade prática guiada; exposição dialogada |
| E5 | T+117 a T+202 | 85 | O pedido do supervisor (3); do treino para a oficina (2); limpar antes de perguntar (2); os papéis invertem (2); AT05 (76) | **Situação-problema**; atividade prática em dupla com mediação (desafio) |
| E6 | T+202 a T+225 | 23 | Qual é a consulta? (5); resumo (4); semáforo da aula e da dupla (6); BE-NP1b e próxima aula (5); sair da conta (3) | Gameficação; exposição dialogada; autoavaliação |

**Conferência do tempo:** 22 + 22 + 41 + 32 + 85 + 23 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- retomada (E1): 22 min;
- o jogo e os dois treinos (E2 a E4): 95 min;
- desafio em dupla (E5): 85 min;
- fechamento (E6): 23 min.

### E1 — Três perguntas, três foreach (T+0 a T+22, 22 min)

- **Docente:**
    - mostra o caminho do dia (2 min);
    - retoma a frase do semáforo da Aula 9 com mais vermelhos e ouve as dúvidas da BE-NP1b (4 min);
    - aplica a **AT01** (14 min: papel 7, tela 3, conversa 4) e conta as mãos;
    - mostra os três blocos lado a lado, com a pergunta em amarelo (2 min).
- **Alunos:** traduzem cada bloco para uma pergunta em português; executam e conferem; circulam o que muda.
- **Recursos:** slides 1 a 7; caderno (AT01); `Codigo_Fonte/AT01_TresPerguntas`; Material Teórico, seção 1.
- **Resultado esperado:** a turma diz que o esqueleto é sempre o mesmo e que só a pergunta muda.

### E2 — As cartas do campeonato (T+22 a T+44, 22 min)

- **Docente:** explica as regras e distribui as cartas (2 min); lê as cinco ordens, uma por rodada, e confere as mesas (10 min); fecha com o placar e as três perguntas (2 min); dá os nomes dos gestos e lê a seta com a turma (3 min); mostra quem passou do limite, dos dois jeitos (5 min).
- **Alunos:** separam, põem em fila, contam, somam e fazem montes com as cartas; percebem que fizeram a mesma pergunta para cada uma e que nenhuma sumiu.
- **Recursos:** slides 8 a 14; `Atividades/Cartas_AT02.pdf`; caderno (AT02); `Codigo_Fonte/Exemplo_QuemPassouDoLimite`; Material Teórico, seções 2, 3 e 12.
- **Resultado esperado:** a turma liga cada gesto a um comando e lê a seta como uma pergunta.

A gameficação usa elementos de jogo com um objetivo de aprendizagem claro (MSEP p. 123). Aqui o objetivo é um só: fazer a mesma pergunta para cada carta. Os pontos não viram nota.

### E3 — As perguntas do campeonato (T+44 a T+85, 41 min)

- **Docente:** conduz a **AT03** (38 min: separar 12, quebrar de propósito 6, contar e somar 8, pôr em fila 8, a sua pergunta 4); fecha com o `foreach` que fica e o que sai (3 min).
- **Alunos:** escrevem as consultas das rodadas 1 a 4; veem que a lista continua com 12; leem os erros de quem esquece o `ToList()` e a comparação; escrevem a lista de faltas sozinhos; inventam uma pergunta.
- **Recursos:** slides 15 a 22; `Codigo_Fonte/AT03_PerguntasDoCampeonato`; as cartas; Material Teórico, seções 2 a 7 e 13.
- **Resultado esperado:** a tela dá os mesmos números da mesa.

### Intervalo (15 min, não letivo)

O slide 23 fica na tela.

### E4 — Montes, mural e súmula (T+85 a T+117, 32 min)

- **Docente:** conduz a **AT04** (28 min: Parte A, os montes, 10; Parte B, só o que interessa, 12; Parte C, a classe de dentro, 6); completa com a turma a tabela dos três lugares para uma classe (4 min).
- **Alunos:** repetem a rodada 5 no programa; copiam só nome e gols para o mural; tentam mostrar o time e leem o erro; trocam os gols pelo saldo; tentam criar um gol fora da partida.
- **Recursos:** slides 24 a 31; o projeto do aluno da AT03; `Codigo_Fonte/Exemplo_SumulaDoJogo`; Material Teórico, seções 8 a 11.
- **Resultado esperado:** o mural mostra só o que foi pedido, sem classe nova. A turma diz quem pode usar cada tipo de classe.

### E5 — Os cartões do supervisor, em dupla (T+117 a T+202, 85 min)

- **Docente:**
    - conta o pedido do supervisor e mostra em que etapa da SA2 a turma está (3 min); liga o treino à oficina (2 min); mostra o que dá para limpar (2 min); inverte os papéis (2 min);
    - acompanha a **AT05**, indica a AT07 a quem travar e confere V1 a V8 (76 min: preparação 8, Parte A 12, Parte B 22, Parte C 22, Parte D 12).
- **Alunos:** dizem o gesto de cada cartão antes de programar; trocam o contador e o acumulador por consultas; respondem aos cinco cartões; preveem o que muda quando uma ordem é iniciada; trocam uma pergunta com outra dupla; gravam e enviam, cada pessoa a sua parte.
- **Recursos:** slides 32 a 47; o repositório da dupla; `Atividades/Cartoes_AT05.pdf`; `Codigo_Fonte/AT05_BlocoParaCopiar.txt`; `Material_do_Docente/PontoDePartida_Aula9`; Material Teórico, seções 3 a 13; Guia do Git, seções 23 e 38; AT06; AT07.
- **Resultado esperado:** as cinco respostas na tela, cada uma vinda de uma consulta. Quem parar no cartão 3 já usou a consulta inteira.

### E6 — Fechamento (T+202 a T+225, 23 min)

- **Docente:** faz o jogo "Qual é a consulta?" (5 min); faz o resumo com a turma completando (4 min); aplica o semáforo da aula e da dupla e recolhe (6 min); lembra a BE-NP1b e apresenta a Aula 11 (5 min); lembra de sair da conta do GitHub (3 min).
- **Alunos:** mostram com os dedos o número do gesto; completam o resumo; marcam o semáforo, individualmente; saem da conta no computador da escola.
- **Recursos:** slides 48 a 52; caderno (fechamento); Material Teórico, seção 17; Guia do Git, seção 27.
- **Resultado esperado:** a turma escolhe o gesto antes de pensar no comando. Nenhuma conta fica aberta no laboratório.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 18 seções curtas:

1. onde paramos: um `foreach` para cada pergunta;
2. a mesma pergunta para cada um;
3. como ler a seta;
4. a resposta é uma lista nova;
5. contar e somar;
6. pôr em fila;
7. um gesto em cada linha;
8. fazer montes;
9. só o que interessa: o tipo anônimo;
10. a classe de dentro;
11. três lugares para uma classe;
12. do campeonato para a oficina;
13. código limpo: qual `foreach` sai e qual fica;
14. outras perguntas prontas;
15. erros comuns, com os testes reais;
16. indústria;
17. resumo e palavras novas;
18. verificação.

As saídas do console são as das execuções reais. As duas telas do Visual Studio são capturas reais.

**Apresentação:** `Apresentacao.pptx`, 52 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides, **depois da aula**.
- Os slides **não** trazem as respostas da AT02 nem o código pronto da AT05: isso fica nas anotações e no gabarito.

**Guias das ferramentas:** os mesmos de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10. |
| Como criar o projeto | Os dois projetos já vêm prontos: `Codigo_Fonte/Exemplo_QuemPassouDoLimite` (E2) e `Codigo_Fonte/Exemplo_SumulaDoJogo` (E4). O docente copia as pastas para o computador do projetor e abre (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 3, E2 ("Demonstração — Quem passou do limite?") e E4 (Parte C da AT04). |
| Código-fonte completo | Nas pastas dos projetos: uma classe por arquivo e o `Program.cs`. A classe `Gol` fica dentro da `Partida.cs`, de propósito. |
| Explicação do código | No primeiro, a mesma pergunta aparece com `foreach` e com `Where`. No segundo, só a partida conhece o gol. |
| Resultado esperado | A turma vê a mesma resposta com menos linhas e aponta onde a classe de dentro está escrita. |
| Exemplos de entrada e saída | Os programas não pedem nada pelo teclado. As telas estão abaixo. |
| Possíveis erros e correção | Apague o `.ToList()` do trecho 2: aparece o CS0266. Os outros erros da aula estão no Material Teórico, seção 15, e no Gabarito, seção 8. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

A mesma pergunta, em uma linha:

```csharp
List<Prensa> quentes = prensas.Where(prensa => prensa.Leitura > prensa.Limite).ToList();
```

Execuções reais:

```text
Com foreach: 3 acima do limite
Com LINQ: 3 acima do limite
- PRENSA-08: 20 °C acima
- PRENSA-02: 6 °C acima
- PRENSA-11: 3 °C acima
De antes de 2016: 2
```

```text
Azul x Verde
- 8 min, Bia
- 15 min, Iara
- 31 min, Bia
```

**Validação técnica:**

- 60 programas da aula foram testados com o .NET SDK 10.0.100 em 25/12/2026: os exemplos, os pontos de partida, os passos das atividades, as partes da AT05 nos dois cartões da prova (X e Y), o teste T1, a lista sem nenhuma ordem, as soluções, o cartão extra, os programas do Material Teórico e as versões com erro.
- 43 compilaram e se comportaram como previsto, inclusive o que para com a lista vazia, de propósito. Os outros 17 não compilam, também de propósito: são as mensagens que o aluno vai ver.
- O roteiro de Git da dupla (quatro envios de duas pessoas, com `git pull`) foi executado com o Git 2.51.2 (`_fontes/codigo_be_a010.py testar`), com **duas pastas e um repositório no próprio computador**.
- As cartas da AT02 e a lista da AT03 saem dos mesmos dados (`_fontes/figuras_be_a010.py`), e as telas do material foram comparadas, linha por linha, com as execuções (`_fontes/confere_textos_be.py`).
- Os erros CS0266 e CS1061 foram vistos no Visual Studio, em 25/12/2026.

**Não testado:**

- a edição Community do Visual Studio (as telas são da Enterprise);
- o que o Visual Studio mostra quando o mouse para em cima do `var` (AT04, item 2). **Faça uma vez antes da aula**;
- o envio **deste** projeto ao GitHub com as contas de dois alunos. O `push` e o `pull` com o GitHub de verdade foram testados com uma conta, nas Aulas 18 e 19 de Lógica;
- os tempos com uma turma real;
- a impressão e o recorte das cartas e dos cartões.

**Pendente (PEN-05 e PEN-10):** conferir no laboratório o Visual Studio com o .NET 10, o Git, o acesso ao GitHub e as contas dos alunos, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_010.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação e retomada: três perguntas, três foreach (papel e Visual Studio) | 14 min |
| AT02 | Em equipe: o jogo das cartas do campeonato | 14 min |
| AT03 | Prática guiada: as perguntas do campeonato (Visual Studio) | 38 min |
| AT04 | Prática guiada: montes, mural e súmula (Visual Studio) | 28 min |
| AT05 | **Desafio profissional da SA2, em dupla:** os cartões do supervisor (Visual Studio, Terminal e GitHub) | 76 min |
| AT06 | Complementar, para quem terminar a AT05 antes: a biblioteca de jogos | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com o código para completar | 76 min, no lugar do enunciado da AT05 |

**Atividade não presencial:** nenhuma nova. A BE-NP1b, entregue na Aula 9, continua em andamento: hoje há um momento para dúvidas (E1) e um lembrete (E6). A devolutiva é na Aula 11.

Anexos:

- a pasta `Codigo_Fonte/` (2 exemplos, 3 pontos de partida e o bloco de ordens para copiar e colar);
- `Atividades/Cartas_AT02.pdf`, 1 página por grupo: 12 cartas;
- `Atividades/Cartoes_AT05.pdf`, 1 página por dupla: cinco perguntas do supervisor e um cartão em branco;
- as tabelas da AT01 à AT05 e a página de fechamento, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_010.md`. A avaliação é **formativa**, com os cartões de pergunta e resposta, como está na linha BE-A010 do plano de ensino. O resultado de cada critério da SA2 é registrado na Aula 12.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Ler um `foreach` e dizer o que ele pergunta | Diagnóstica, sem nota (MSEP p. 125 e 152) | Folha da AT01 e contagem das mãos | A tabela preenchida antes de executar |
| Os gestos da consulta (BE-CT01) | Formativa | Tabela da AT02 e a mesa arrumada | As cinco respostas do grupo |
| As consultas e o tipo anônimo na oficina (BE-CT01) | Formativa | Cartões da AT05 e lista V1 a V8, itens V2 a V7 (MSEP p. 129-133) | As cinco respostas na tela, iguais às do cartão |
| O código sem repetição, **segunda verificação** do BE-SA2-CR04 (BE-CT03) | Formativa | Lista V1 a V8, itens V1 a V6 | A Parte A com a mesma tela; uma consulta por pergunta |
| O trabalho da dupla, **quarta observação** do BE-SA2-CR05 (BE-CS03) | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127), itens V7 e V8 e semáforo da dupla | A conversa entre as duplas; os commits das duas pessoas |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página de fechamento do caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 26/12/2026)

1. **A consulta entra pela repetição.** Três `foreach` quase iguais mostram o que cansa, antes de qualquer comando novo.
2. **Os gestos vêm antes dos nomes em inglês.** A turma separa, conta e faz montes com cartas. Só depois ouve `Where`, `Count` e `GroupBy`.
3. **As mesmas 12 cartas estão no programa da AT03.** O aluno confere a tela na mesa.
4. **O jogo dá pontos, mas não dá nota.** É a gameficação da linha BE-A010 do plano de ensino.
5. **A seta usa o nome inteiro** (`jogador => jogador.Gols`), e não uma letra só, para ler como uma frase.
6. **Uma regra para o `ToList()`:** resposta que é lista termina com ele. A execução adiada fica para quem perguntar.
7. **Uma regra para o `var`:** só quando o nome do tipo é comprido demais ou não existe. No resto, o tipo fica escrito.
8. **O tipo anônimo entra pelo mural,** que só quer dois dados. A diferença para a classe anônima do Java é contada em três linhas, sem cobrança.
9. **A classe aninhada é leitura de 6 minutos,** com a súmula do jogo. A oficina não ganha uma: nada nela pede.
10. **A Parte A limpa o que a dupla já tinha:** um contador e um acumulador viram consultas, e a tela não muda.
11. **O bloco de cinco ordens novas vem pronto.** Com cinco ordens só, as perguntas seriam fáceis demais de responder no olho.
12. **O cartão 4 mostra um monte sem nome, de propósito.** O aluno descobre que precisa separar antes de agrupar.
13. **A avaliação usa os cartões:** a dupla responde a lápis, programa, compara e troca uma pergunta com outra dupla.
14. **Os papéis invertem:** a Pessoa 2 digita as Partes A e C (34 min), e a Pessoa 1, as Partes B e D (34 min).
15. **O diagrama não muda hoje:** nenhuma classe nova entrou na oficina. Só quem fizer o cartão extra anota um método a mais.
16. **Nenhum critério da SA2 é fechado hoje,** e a inteligência emocional (BE-CS03) fica sem nível.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (cartas, cartões, arquivos, teste no laboratório);
    - o passo a passo de cada atividade;
    - as demonstrações e os erros que vão aparecer;
    - o plano B sem internet, os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_010.md` — respostas de todas as atividades, com as saídas reais dos cartões X e Y, o teste T1, o cartão extra e as versões com erro.
- `Gabaritos/Codigo/` — as soluções da AT03, da AT04 e da AT06; em `Turno_X` e `Turno_Y`, a oficina da AT05 para quem veio do cartão X ou do Y; em `Cartao_Extra`, a segunda promessa do contrato.
- `PontoDePartida_Aula9/SA1_CadastroDaOficina` — a oficina como ficou na Aula 9 (cartão X), para a dupla que está sem projeto.
- `../Avaliacao/` — critérios e instrumentos da aula.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A010 do plano de ensino aprovado: BE-CT01 e BE-CT03 (PC p. 48); 4.3.2 e 4.3.3 (PC p. 49). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Situação-problema (p. 116), estratégias (p. 121), gameficação (p. 123), avaliação (p. 125, 127 e 129-133), estratégia desafiadora (p. 137), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 49). A diferença entre a classe anônima e o tipo anônimo do C\# está explicada na seção B. |
| O tempo das atividades é realista? | Em princípio sim. Riscos: as Partes B e C da AT05 (22 min cada) e a Parte B da AT04 (12 min). A AT07 traz o código para completar, e a Parte D pode ficar de fora. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 2 programas inteiros, 7 figuras e 2 telas do Visual Studio. |
| Existem exemplos práticos? | Sim: o campeonato, as prensas acima do limite, a súmula do jogo, a biblioteca de jogos e a corrida de rua. Todos executados. |
| Existem atividades contextualizadas? | Sim: o campeonato, a biblioteca de jogos e a oficina da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a segunda verificação do BE-SA2-CR04 e a observação do CR05, com a lista V1 a V8. |
| Existem instrumentos de avaliação? | Sim: folha da retomada com tabela de decisão, cartões de pergunta e resposta, lista de verificação, ficha de observação da dupla, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 25/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: os gestos aparecem na mesa antes do código; dois treinos com a mesma forma do desafio; apoio (AT07) e extra (AT06 e cartão extra). |
| Possui conexão com as aulas anteriores? | Sim: o contador e o acumulador de Lógica viram `Count` e `Sum`; a pergunta que fechou a Aula 9 ("quais estão acima do limite?") abre a demonstração; as listas da oficina respondem às perguntas. |
| Está registrada no cronograma? | Sim, BE-A010 no cronograma mestre (ENC-0095, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 25/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 26/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
