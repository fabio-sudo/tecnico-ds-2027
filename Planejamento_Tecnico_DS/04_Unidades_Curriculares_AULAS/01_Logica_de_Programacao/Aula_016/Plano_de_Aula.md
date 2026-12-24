# LOG-A016 — Entrega e apresentação do Monitor de Turno (Etapa 4)

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 24/12/2026 · **Validação:** aprovada pelo docente responsável em 24/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
>
> **Base:**
>
> - Plano de ensino de LOG v0.2, aprovado em 15/12/2026.
> - LOG-SA3, aprovada em 15/12/2026.
> - Aulas 1 a 15 aprovadas (de 17/12 a 24/12/2026).
>
> **Formato:** o da Aula 8, que o docente escolheu para fechar a SA2, com a apresentação prevista na SA3. Foi feito por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a turma lê a rubrica e joga com ela **antes** de ser avaliada;
> - o docente apresenta um programa em 5 minutos, e cada aluno repete o caminho com o seu Monitor;
> - as apresentações são em **bancas de quatro**, todas ao mesmo tempo;
> - a prova prática usa um **turno novo** e o programa que o aluno já tem: nada de código novo;
> - a aula fecha com a correção, a autoavaliação e a recuperação já preparada.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A016 |
| Número da aula | 16 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 24/05/2027 (segunda-feira) no cronograma mestre (ENC-0077). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 60 h de 75 h (80 %) |
| Tema | Entrega e apresentação do Monitor de Turno |
| Situação de aprendizagem | LOG-SA3 — Monitor de turno: histórico de leituras das prensas. **Aula 8 de 8 da SA** (Aulas 9 a 16): fim da **Etapa 4** e **avaliação somativa** (LOG-SA3, seções 10, 13 e 15). |
| Pré-requisitos | O Monitor de Turno com as quatro etapas, no computador e no GitHub (Aulas 9 a 15). Quem chega com alguma parte faltando apresenta e entrega até onde o programa vai. |
| Nível de complexidade | Alta (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; Git para Windows, com o Git Credential Manager, e Terminal do Windows (PowerShell); GitHub, no navegador; as cartas da rubrica, um jogo por equipe de quatro; caderno impresso; a folha do portfólio da SA3; um pendrive com o conferidor (opcional); um cronômetro na tela. **Precisa de internet** no envio final. A confirmação com a TI está pendente (PEN-05), e a das contas dos alunos também (PEN-10). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **reconhecer** o nível de um código na rubrica de código limpo e mostrar a linha que prova;
- **fazer** o último ajuste no próprio programa, com commit e envio;
- **apresentar** o produto em 5 minutos: o problema, o programa executando, o achado, um trecho do código e o repositório;
- **executar** o Monitor com um turno novo e casos difíceis e **conferir** o resultado;
- **explicar** o que faz um laço, uma decisão e um método do próprio programa;
- **entregar** a versão final no GitHub.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB03 | Criar estruturas de repetição para executar um conjunto de instruções várias vezes | PC p. 29 | Os laços que recusam e os que percorrem, testados e explicados na AT05 |
| LOG-CB09 | Utilizar lógica de programação para a resolução de problemas | PC p. 29 | O programa inteiro, com um turno que o aluno nunca viu; o achado para a manutenção |
| LOG-CB10 | Utilizar vetores e matrizes na elaboração do programa | PC p. 30 | A tabela do turno e o resumo das leituras, conferidos à mão |
| LOG-CB11 | Aplicar técnicas de código limpo (*clean code*) | PC p. 30 | A rubrica na AT01 e na AT02; a escolha explicada na AT05 |
| LOG-CB14 | Criar repositórios Git locais e remotos para controle de versionamento | PC p. 30 | O ajuste e a versão entregue: dois commits enviados |

São as capacidades da linha LOG-A016 do plano de ensino aprovado. São retomadas, sem conteúdo novo:

- LOG-CB06 e LOG-CB08 (PC p. 29): as contas da tabela e as decisões;
- LOG-CB12 (PC p. 30): o texto do arquivo que vira ou não vira número.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 3.5 | Laços de repetição | PC p. 29 | Avaliado |
| 3.6 | Vetores | PC p. 30 | Avaliado |
| 3.7 | Matrizes | PC p. 30 | Avaliado |
| 3.8 | Técnicas de código limpo (*clean code*) | PC p. 30 | Avaliado, com a rubrica |
| 5 | Manipulação de arquivos | PC p. 30 | Avaliado: leitura do CSV e gravação do relatório |

**Não há conhecimento novo de programação hoje.** O que a aula ensina de novo é ler uma rubrica, transformar uma tabela em uma frase útil e apresentar um produto.

### Capacidades socioemocionais

**LOG-CS04 — Demonstrar autonomia** (PC p. 30), capacidade socioemocional da SA3.

- Critério gradual LOG-SA3-CR06: "Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis)."
- **Hoje: oitava observação e registro do nível.** O nível é o que se repete nas oito aulas, e não o que aconteceu num dia.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Leitura e Comunicação | Apresentar um produto em 5 minutos; fazer uma pergunta que ajuda; escrever um ponto forte para um colega (AT03 e AT04; Material Teórico, seções 6 e 7) |
| Raciocínio Lógico e Análise de Dados | Da tabela ao achado: a máquina, a hora, o pico, a tendência e o dado que falta (AT03 e AT05; Material Teórico, seção 5) |

Cidadania e Ética foi tema das Aulas 13, 14 e 15 e volta na Aula 18.

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| Apresentar para colegas (AT04) | Ansiedade, gagueira, dificuldade de falar em grupo | Apresentar só para o docente, para um colega de confiança ou ler o roteiro. Combinar **antes** da aula. Não há critério de oratória |
| Ouvir quatro bancas ao mesmo tempo | Deficiência auditiva, sensibilidade a ruído, TEA | Uma banca numa sala ao lado ou no canto mais quieto; o roteiro escrito fica com quem ouve |
| AT01: ler quatro códigos em poucos minutos | Dislexia, ritmo de leitura | Cada pessoa lê só uma carta; ampliar a carta; um colega lê em voz alta |
| AT05: 80 minutos de prova individual | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo; fazer a Parte C falando, com o docente anotando; terminar em outro momento, combinado antes |
| Andar até o computador do colega | Mobilidade reduzida | A banca vai sempre ao computador dessa pessoa, e ela recebe as quatro telas no projetor ou no próprio lugar |
| Letra pequena na tela durante a apresentação | Baixa visão | Aumentar a letra do console e do editor (Ctrl + roda do mouse) antes de começar |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - O turno novo e os casos difíceis testam a **robustez** e a **integridade** dos números.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
- **Objetivo da UC** (PC p. 29): "desenvolver algoritmos, por meio de lógica de programação e versionamento, para resolução de problemas".
- **Na indústria:** demonstração ao cliente, teste de aceite, revisão de código e versão entregue (Material Teórico, seção 12).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 29-30 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Projeto: etapas, entregas e acompanhamento | MSEP p. 118 |
| Seminário: roteiro com pontos-chave e alunos como expositores, com preparação antes | MSEP p. 122-123 |
| Gameficação: o jogo da rubrica (AT01) | MSEP p. 123 |
| Funções da avaliação (somativa) | MSEP p. 125 |
| Instrumentos: ficha de observação, prova prática, portfólio, autoavaliação | MSEP p. 127, 128 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157-158 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E3 e E4.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+15 | 15 | Devolutiva da Etapa 4 e do semáforo (7); o Monitor em oito aulas (3); como a aula funciona e pasta de hoje (5) | Feedback coletivo; exposição dialogada |
| E2 | T+15 a T+45 | 30 | AT01, "Que nível é este código?": a rubrica (4), o jogo (8), a conferência (3); AT02, o meu código na rubrica e o último ajuste (15) | **Gameficação**; atividade prática individual |
| E3 | T+45 a T+100 | 55 | O docente apresenta em 5 minutos (7); AT03, o meu roteiro (13); AT04, as bancas (35) | **Seminário** (apresentações) |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E4 | T+100 a T+185 | 85 | Orientação (5); AT05, a prova prática da SA3 (80) | **Avaliação prática** individual |
| E5 | T+185 a T+225 | 40 | Recolher (3); correção com a bateria (10); autoavaliação (12); a SA3 em oito aulas e a recuperação (10); próxima aula (5) | Feedback coletivo; autoavaliação |

**Conferência do tempo:** 15 + 30 + 55 + 85 + 40 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- preparação, com a rubrica e o último ajuste (E1 e E2): 45 min;
- apresentação (E3): 55 min;
- prova prática (E4): 85 min;
- correção, autoavaliação e devolutiva (E5): 40 min.

### E1 — O dia da entrega (T+0 a T+15, 15 min)

- **Docente:**
    - devolve as folhas do portfólio com a devolutiva da Etapa 4, dá 2 min de leitura e retoma a frase do semáforo da Aula 15 com mais vermelhos (7 min);
    - mostra o que o Monitor ganhou em cada aula, da 9 à 15 (3 min);
    - explica o dia: jogo, apresentação, prova e correção; pede a pasta `LOG\Aula16`; confere quem ainda não enviou o projeto (5 min).
- **Alunos:** leem a devolutiva e marcam o ajuste que vão fazer; copiam os arquivos; quem não enviou na Aula 15 faz o `git push` agora.
- **Recursos:** slides 1 a 6; folhas do portfólio; `Codigo_Fonte` da Aula 16.
- **Resultado esperado:** cada um sabe qual é o seu último ajuste. Todos têm um Monitor que abre.

### E2 — Que nível é este código? (T+15 a T+45, 30 min)

- **Docente:**
    - lê a rubrica com a turma: três regras, quatro níveis (4 min);
    - conduz a **AT01** em equipes de quatro, com as cartas (8 min), e confere pedindo **a linha que prova** (3 min);
    - conduz a **AT02**: cada um se dá um nível, procura um número solto no próprio código e faz o último ajuste, com commit e push (15 min).
- **Alunos:** defendem cada um uma carta; decidem o nível em equipe; aplicam a rubrica no próprio programa; ajustam, testam, gravam e enviam.
- **Recursos:** slides 7 a 16; `Atividades/Cartas_da_Rubrica_AT01.pdf`; caderno (AT01 e AT02); Material Teórico, seções 2 a 4 e 10.
- **Resultado esperado:** a maioria das equipes acerta o maior e o menor nível. Cada aluno tem um commit de ajuste no GitHub, ou a justificativa de que não precisou.

### E3 — Cinco minutos para mostrar (T+45 a T+100, 55 min)

- **Docente:**
    - **apresenta** o relatório dos passos em 5 minutos, com o cronômetro na tela, e pergunta à turma o que foi dito em cada minuto (7 min);
    - conduz a **AT03**: distribui os turnos, cada pessoa da banca com um diferente, e acompanha os roteiros (13 min);
    - conduz a **AT04**: forma as bancas (3 min), marca quatro rodadas de 7 min (28 min) e fecha com os achados dos quatro turnos (4 min). Circula e ouve ao menos um bloco de cada aluno.
- **Alunos:** executam o Monitor com o turno recebido; escrevem o achado e o roteiro; apresentam em 5 min e respondem a uma pergunta; nas outras rodadas, marcam o tempo, perguntam ou anotam.
- **Recursos:** slides 17 a 28; `Codigo_Fonte/Exemplo_Apresentacao_Passos`; `Codigo_Fonte/Arquivos_CSV/banca_1` a `banca_4`; caderno (AT03, AT04 e ficha da banca); Material Teórico, seções 5 a 7.
- **Resultado esperado:** todos apresentam. Cada um sai com a ficha da banca: o achado que os colegas ouviram, uma pergunta e três pontos fortes.

**Turmas que não dividem por quatro** usam bancas de três, com o mesmo tempo (Guia do Docente, seção 3, E3).

### Intervalo (15 min, não letivo)

O slide 29 fica na tela. O docente copia o conferidor e separa os arquivos da prova.

### E4 — Prova prática da SA3 (T+100 a T+185, 85 min)

- **Docente:**
    - explica as quatro partes, o que pode consultar e o que vai ser avaliado; entrega o turno X ou o Y (5 min);
    - durante a **AT05** (80 min: Parte A 20, Parte B 20, Parte C 20, Parte D 20), passa em cada computador: executa a bateria, lê o código com a rubrica e conversa. São cerca de 3 min por aluno;
    - diz só **qual teste falhou**. O aluno pode corrigir até o fim do tempo;
    - indica a AT07 a quem travar e a AT06 a quem terminar.
- **Alunos:** fazem uma prensa à mão antes de executar; rodam o turno novo e os casos difíceis; explicam o próprio código; gravam e enviam a versão entregue.
- **Recursos:** slides 30 a 37; `Avaliacao/Arquivos_da_Prova` (só agora); caderno (AT05 a AT07); `Avaliacao/Conferir_SA3.ps1` (opcional); rubricas e registro (Critérios, seções 3 a 7).
- **Resultado esperado:** a maioria entrega a tabela certa e o commit `Versão entregue da SA3`. O docente tem o registro de todos ou sabe quem falta.

**Turmas com mais de 25 alunos:** 3 min por aluno não cabem em 80 min. O docente conversa 2 min com cada um e confere a bateria depois da aula, clonando os repositórios para os quais foi convidado (Guia do Docente, seção 5).

### E5 — Correção e fechamento da SA3 (T+185 a T+225, 40 min)

- **Docente:**
    - recolhe as folhas da prova e do portfólio (3 min);
    - corrige projetando o programa de referência com os dois turnos: "que erro deixaria este número diferente?" (10 min);
    - aplica a autoavaliação (10 min) e recolhe (2 min);
    - mostra o caminho das oito aulas, dá a devolutiva coletiva e explica a recuperação sem dizer quem vai fazer (10 min);
    - apresenta a Aula 17: uma situação nova e outros serviços além do GitHub (3 min); confere se todos saíram da conta (2 min).
- **Alunos:** acompanham a correção; preenchem a autoavaliação; saem da conta do GitHub no computador da escola.
- **Recursos:** slides 38 a 45; `Autoavaliacao_SA3`; `Gabaritos/Codigo/SA3_MonitorDeTurno_entrega`; Guia do Git, seção 27.
- **Resultado esperado:** cada um sabe quais testes passou. Ninguém recebe menção hoje: a devolutiva individual é na Aula 17.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 14 seções curtas:

1. o Monitor em oito aulas;
2. o que é entregar um programa;
3. a rubrica de código limpo;
4. ler o próprio código;
5. o achado: da tabela para uma frase;
6. cinco minutos para mostrar;
7. perguntar, responder e o que fazer se algo travar;
8. autonomia: a rubrica e o registro de decisões;
9. a prova prática por dentro;
10. o commit de entrega;
11. erros comuns no dia da entrega;
12. indústria;
13. resumo e palavras novas;
14. verificação.

**Guias das ferramentas:** só uma seção nova, a 23 do Guia do Visual Studio, "Localizar um valor no código". O Guia do Git não muda.

**Apresentação:** `Apresentacao.pptx`, 45 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem os níveis das cartas, os achados dos turnos nem as respostas da prova: isso fica nas anotações e no gabarito.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026; navegador ou o README aberto na versão prévia; um cronômetro na tela. |
| Como criar o projeto | Já está pronto: `Codigo_Fonte/Exemplo_Apresentacao_Passos`. É o relatório dos passos da Aula 14, com um README. |
| Passo a passo | Guia do Docente, seção 3, E3 ("O docente apresenta"), com a fala de cada minuto. |
| Código-fonte completo | `Codigo_Fonte/Exemplo_Apresentacao_Passos/Program.cs`. |
| Explicação do código | O trecho mostrado é o método `CalcularMedia`: recebe a tabela e a pessoa, soma só os dias com registro e devolve a média. |
| Resultado esperado | A tabela dos três, com a linha 10 ignorada. |
| Exemplos de entrada e saída | Abaixo. |
| Possíveis erros e correção | Arquivo que não veio junto, janela que fecha, letra pequena: Material Teórico, seção 7; Guia do Docente, seção 4. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

A tela da demonstração, de uma execução real:

```text
Linha 10 ignorada: Leo;3;sem bateria
      Dia 1  Dia 2  Dia 3  Dia 4   Média  Meta
Ana    6000   9500   8000   4500    7000     2
Bia   10200   7800  12000  10000   10000     3
Leo    3000   5000      0   3900    3967     0
Linhas ignoradas: 1. O 0 quer dizer sem registro.
Relatório gravado em relatorio_passos.txt.
```

**Validação técnica (24/12/2026):**

- 25 programas foram compilados com o .NET SDK 10.0.100, sem erros e sem avisos, e executados: o exemplo, os pontos de partida, as soluções, as quatro cartas e 12 versões do Monitor com um erro típico cada. Quatro dessas versões param no meio, de propósito.
- As quatro cartas da AT01 mostram **a mesma tela**.
- O programa de referência foi executado com os quatro turnos das bancas, os dois da prova e o da conferência.
- O conferidor deu 10 de 10 no programa certo e apontou o erro nas 12 versões erradas.
- O roteiro de Git do ajuste e da entrega foi executado com o Git 2.51.2, com uma pasta no papel da nuvem. O envio de verdade para o GitHub foi testado na Aula 15; os comandos são os mesmos.

**Não testado:**

- os tempos da apresentação e da prova com uma turma: são estimativas;
- o conferidor nos computadores do laboratório, que podem bloquear scripts;
- a lista de resultados de **Localizar nos Arquivos** do Visual Studio: foi usada, mas não fotografada. A foto da aula mostra o código com os números marcados;
- a edição Community do Visual Studio.

**Pendente (PEN-05):** conferir no laboratório o Visual Studio, o acesso a `github.com` e a execução do conferidor.

## F. Atividades

`Atividades/Atividades_Aula_016.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação com gameficação: que nível é este código? (equipes de quatro, com as cartas) | 15 min |
| AT02 | Prática individual: o meu código na rubrica e o último ajuste | 15 min |
| AT03 | Prática individual: o meu roteiro de 5 minutos | 13 min |
| AT04 | **Seminário:** a apresentação em bancas | 35 min |
| AT05 | **Prova prática da SA3** (avaliação somativa) | 80 min |
| AT06 | Complementar, para quem terminar a AT05 antes: quem é o cestinha? | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com as telas esperadas | 80 min, no lugar do enunciado da AT05 |

Anexos:

- a pasta `Codigo_Fonte/` (o exemplo da apresentação, os quatro turnos das bancas e a AT06);
- `Atividades/Cartas_da_Rubrica_AT01.pdf`, com as 4 cartas em 2 páginas, um jogo por equipe;
- a ficha da banca, no caderno;
- `Atividades/Autoavaliacao_SA3.md` (e PDF), uma folha por aluno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_016.md`. A avaliação é **somativa da SA3**, como está na linha LOG-A016 do plano de ensino: "Somativa da SA3 (portfólio e prova prática) e autoavaliação".

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Laços (LOG-CB03), **LOG-SA3-CR01** | Somativa, dicotômico | Prova prática (MSEP p. 128), casos B6 e B7 | O programa recusando; o laço explicado |
| Vetor, matriz e contas (LOG-CB10 e CB06), **LOG-SA3-CR02** | Somativa, dicotômico | Prova prática, casos B1, B2 e B8 a B10 | A tabela e o resumo certos |
| Arquivo e problema resolvido (LOG-CB12 e CB09), **LOG-SA3-CR03** | Somativa, dicotômico | Prova prática, casos B3 a B5 | `relatorio_turno.txt` |
| Código limpo (LOG-CB11), **LOG-SA3-CR04** | Somativa, gradual | Rubrica de 4 níveis (MSEP p. 129-133) | `Program.cs`; a escolha explicada |
| Repositório (LOG-CB14), **LOG-SA3-CR05** | Somativa, dicotômico | Portfólio (MSEP p. 128) | A página do repositório com as etapas |
| Autonomia (LOG-CS04), **LOG-SA3-CR06** | Somativa, gradual | Ficha de observação (MSEP p. 127) e rubrica de 4 níveis | Oito observações; registro de decisões |
| Apresentação do produto | Evidência da SA3, sem critério próprio | Ficha da banca | Roteiro e ficha |
| Percepção do aluno | Autoavaliação, sem nota | Folha da SA3 (MSEP p. 129) | Folha preenchida |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 24/12/2026)

1. **Bancas de quatro, ao mesmo tempo.** Com 7 min por pessoa, uma turma de 24 levaria 168 min apresentando para todos. Em bancas, são 28.
2. **Cada pessoa da banca apresenta com um turno diferente.** Ninguém ouve quatro vezes a mesma coisa, e cada turno tem um achado próprio.
3. **Oratória não é critério.** Ela não está nos critérios da SA3. Quem prefere, apresenta só para o docente.
4. **A opinião dos colegas não vira nota.**
5. **A prova não pede código novo.** Ela pede executar, conferir, explicar e entregar o que o aluno construiu em oito aulas.
6. **Dois turnos na prova, X e Y.** Vizinhos recebem arquivos diferentes, com a mesma dificuldade.
7. **Consulta liberada** ao próprio material e aos guias, sem colegas e sem código pronto de assistente de inteligência artificial.
8. **O docente diz qual teste falhou, e o aluno pode corrigir até o fim do tempo.** Foi assim na SA2.
9. **O nível do código limpo é lido na AT02 pelo aluno e registrado na AT05 pelo docente**, com a mesma rubrica. A opção 4 comprida não conta como deslize.
10. **O nível de autonomia junta oito observações.**
11. **Um só número errado na tabela é "não atende" no CR02**, porque o critério pede os totais certos nos dados de teste. O aluno pode corrigir durante a prova.
12. **Recuperação com um caso novo, a estufa de pintura, só nas partes que faltaram.** O alerta é ao contrário (abaixo do limite), para a cópia do Monitor não servir.
13. **Nenhuma menção é dita em sala hoje.** A devolutiva individual é na Aula 17.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a preparação, com a lista do que imprimir e copiar;
    - o passo a passo de cada atividade e a fala da apresentação de exemplo;
    - o roteiro de 3 minutos por aluno na prova;
    - o conferidor, os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_016.md` — respostas de todas as atividades, com as saídas reais e os erros típicos testados.
- `Gabaritos/Codigo/` — o Monitor de referência (`SA3_MonitorDeTurno_entrega`), as quatro cartas, a solução da AT06 e as três da recuperação.
- `../Avaliacao/` — critérios, rubricas e registro; `Conferir_SA3.ps1`; `Arquivos_da_Prova` (entregar só na E4); a recuperação (`Recuperacao_SA3_Estufa.md` e a pasta `Recuperacao_SA3`).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha LOG-A016 do plano de ensino aprovado: LOG-CB03 e CB09 (PC p. 29); LOG-CB10, CB11 e CB14 (PC p. 30); socioemocional LOG-CS04 (PC p. 30); 3.5 (PC p. 29); 3.6 a 3.8 e 5 (PC p. 30). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Projeto (p. 118), seminário (p. 122-123), gameficação (p. 123), avaliação (p. 125, 127-133), plano de aula (p. 143), mediação (p. 152), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 29-30). |
| O tempo das atividades é realista? | Em princípio sim, até 25 alunos. Riscos: bancas que passam dos 7 min e a conversa individual na prova. Há uma alternativa para turmas maiores (seção C). Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com a rubrica comentada, um exemplo de apresentação e o roteiro da entrega. |
| Existem exemplos práticos? | Sim: o relatório dos passos, apresentado pelo docente, e as quatro cartas do basquete. Todos os programas foram executados. |
| Existem atividades contextualizadas? | Sim: a banca, o turno novo e a entrega do Monitor de Turno da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 24/12/2026. Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: os seis critérios da LOG-SA3, com as duas rubricas de 4 níveis escritas. |
| Existem instrumentos de avaliação? | Sim: prova prática com bateria de casos, portfólio, rubricas, ficha de observação, ficha da banca, autoavaliação e registro. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 24/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: a rubrica aparece num jogo antes de valer; o docente apresenta antes; a prova usa o que o aluno já fez; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: é a entrega do que foi construído nas Aulas 9 a 15. |
| Está registrada no cronograma? | Sim, LOG-A016 no cronograma mestre (ENC-0077, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 24/12/2026 | Primeira versão completa, enviada para validação. Feita no formato da Aula 8, por orientação do docente. |
| v0.1 | 24/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
| v0.1 | 24/12/2026 | Correção de citação depois da aprovação: os conhecimentos 3.6, 3.7 e 3.8 estão na p. 30 do Plano de Curso, e não na p. 29. O conteúdo da aula não mudou. |
