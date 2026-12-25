# BE-A006 — Entrega da SA1: cadastro da oficina

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 25/12/2026 · **Validação:** aprovada pelo docente responsável em 25/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA1, aprovada em 24/12/2026.
> - BE-A001 a BE-A005 v0.1, aprovadas em 25/12/2026.
> - LOG-A016, aprovada em 24/12/2026: o molde de aula de entrega.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - **nenhum conteúdo novo de programação**: o dia é de conferir, explicar e entregar;
> - primeiro um **jogo** com a rubrica, depois a conferência do próprio programa, depois um colega no papel do **VAR**, e só então a prova;
> - o que cai na prova é treinado antes, no mesmo dia, com um exemplo de **videogame** (a bateria do controle sem fio);
> - a prova usa o programa do próprio aluno: chegam uma máquina e uma ordem novas.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A006 |
| Número da aula | 6 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 04/06/2027 (sexta-feira) no cronograma mestre (ENC-0085). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). No mesmo cronograma, é o **dia seguinte** ao da Aula 5. |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 22,5 h das 195 h presenciais da UC |
| Tema | Entrega da SA1: cadastro da oficina |
| Situação de aprendizagem | BE-SA1 — Da planilha ao objeto: o cadastro da oficina. **Aula 6 de 6 da SA**: Etapa 5, "Testar e entregar" (BE-SA1, seção 13). |
| Pré-requisitos | O projeto `SA1_CadastroDaOficina` das Aulas 1 a 4; o diagrama da Aula 5; as duas tabelas de testes (casos 1 a 9, da Aula 3, e 10 a 14, da Aula 4). |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; draw.io; Git para Windows e Terminal do Windows (PowerShell); GitHub; as cartas da AT01, um jogo para cada quatro alunos; os cartões da prova; caderno e autoavaliação impressos. A confirmação dos softwares e do acesso com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **reconhecer** o nível de um código na rubrica de código limpo e mostrar a linha que prova;
- **testar** o próprio programa com a tabela de casos, escrevendo antes o que espera;
- **conferir** o programa e o diagrama de um colega e descrever o que viu, sem corrigir por ele;
- **acrescentar** uma máquina e uma ordem como objetos, sem mudar as classes nem os laços;
- **explicar** por que cada dado está na classe em que está;
- **entregar** o programa e o diagrama, iguais um ao outro, num commit.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | PC p. 48 | A máquina e a ordem novas como objetos; os casos que as classes recusam (AT03 e AT05) |
| BE-CT02 | Elaborar diagramas de classe | PC p. 48 | O diagrama entregue, conferido com o código pelo aluno, por um colega e pelo docente (AT03 a AT05) |
| BE-CT03 | Aplicar técnicas de código limpo (*clean code*) | PC p. 48 | A rubrica nas cartas (AT01) e no próprio código (AT02); a conversa da AT05 |

São as capacidades técnicas da linha BE-A006 do plano de ensino aprovado.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 4.1 | Classe | PC p. 49 | Avaliado |
| 4.3 | Objetos | PC p. 49 | Avaliado |
| 4.3.6 | Encapsulamento | PC p. 50 | Avaliado, com os casos de teste |
| 5.1 | Diagrama de classes | PC p. 50 | Avaliado, com a lista D1 a D6 |

**Não há conhecimento novo de programação hoje.** O que a aula ensina de novo é ler uma rubrica de classes, testar com método e explicar uma decisão.

**Fora do recorte de hoje:** a composição e a agregação (Aula 7); `List<T>` (Aula 7); teste automático de unidade.

### Capacidades socioemocionais

**BE-CS02 — Demonstrar pensamento analítico** (PC p. 49), capacidade socioemocional da SA1.

- Critério gradual BE-SA1-CR05: "Pensamento analítico: separa o problema em partes e explica por que cada dado ficou em cada classe (rubrica de 4 níveis)."
- A primeira observação foi na Aula 1, na tabela "De quem é este dado?". **Hoje o nível é registrado.** Ele junta o que o docente viu na SA1, e não só a resposta de hoje.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Leitura e Comunicação | Dizer o que viu, sem julgar e sem corrigir pelo outro (AT04); explicar uma decisão em uma frase (AT05, Parte C) |
| Raciocínio Lógico e Análise de Dados | Prever o resultado antes de executar; escolher um teste que mostre a falha (AT03 e AT05) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT01: ler quatro códigos em poucos minutos | Dislexia, ritmo de leitura | Cada pessoa lê só uma carta; ampliar a carta; um colega lê em voz alta |
| AT04: um colega aponta o que falhou | Ansiedade, dificuldade de receber crítica | Combinar a dupla antes; o docente faz o papel do VAR |
| AT04: trocar de lugar | Mobilidade reduzida | Só o colega anda |
| AT05: 80 minutos de prova individual | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo; terminar em outro momento, combinado antes |
| AT05, Parte C: escrever explicações | Escrita, dislexia, Libras | Fazer falando, ou com intérprete, com o docente anotando. Vale do mesmo jeito |
| Letra pequena no cartão da prova | Baixa visão | Imprimir o cartão em A4 inteira |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - A tabela de casos testa a **robustez** do programa e a **integridade** dos dados da oficina.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - **Documentação de sistemas:** o diagrama igual ao código. **Versionamento:** a versão entregue é um commit.
- **Na indústria:** teste de aceite, revisão de código por outra pessoa e versão entregue (Material Teórico, seção 11).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 48-51 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Situação-problema | MSEP p. 116 |
| Demonstração, atividade prática, exposição dialogada | MSEP p. 121 |
| Gameficação: o jogo da rubrica (AT01) | MSEP p. 123 |
| Funções da avaliação (somativa) | MSEP p. 125 |
| Instrumentos: ficha de observação, prova prática, autoavaliação | MSEP p. 127, 128 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Diagnóstico e mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E3 e E4.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+15 | 15 | O semáforo da Aula 5 (5); a oficina em seis aulas (3); o dia, a pasta `BE\Aula06` e quem ainda não enviou (7) | Exposição dialogada; feedback |
| E2 | T+15 a T+45 | 30 | AT01, "Que nível é este código?": a rubrica (4), o jogo (8), a conferência (3); AT02, o meu código na rubrica e o último ajuste (15) | **Gameficação**; atividade prática individual |
| E3 | T+45 a T+100 | 55 | O docente mostra: um objeto novo, um teste que falha, um diagrama atrasado (10); AT03, a minha conferência (25); AT04, o VAR (20) | **Demonstração**; atividade prática; **revisão em pares** |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E4 | T+100 a T+185 | 85 | Orientação (5); AT05, a prova prática da SA1 (80) | **Avaliação prática** individual |
| E5 | T+185 a T+225 | 40 | Recolher (3); correção (10); autoavaliação (12); a SA1 e a recuperação (10); próxima aula e saída da conta (5) | Feedback coletivo; autoavaliação |

**Conferência do tempo:** 15 + 30 + 55 + 85 + 40 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- preparação, com a rubrica e o último ajuste (E1 e E2): 45 min;
- ensaio da entrega (E3): 55 min;
- prova prática (E4): 85 min;
- correção, autoavaliação e devolutiva (E5): 40 min.

### E1 — O dia da entrega (T+0 a T+15, 15 min)

- **Docente:**
    - retoma a frase do semáforo da Aula 5 com mais vermelhos e responde com uma linha do código no projetor (5 min);
    - mostra o que a oficina ganhou em cada aula, da 1 à 5 (3 min);
    - explica o dia: jogo, ensaio, prova e correção; pede a pasta `BE\Aula06`; confere quem ainda não enviou o projeto (7 min).
- **Alunos:** localizam as duas tabelas de testes e o ajuste escrito pelo docente na Aula 5; copiam os arquivos; quem não enviou faz o `git push` agora.
- **Recursos:** slides 1 a 5; as folhas do semáforo; `Codigo_Fonte` da Aula 6.
- **Resultado esperado:** todos têm um projeto que abre, as duas tabelas e o diagrama.

### E2 — Que nível é este código? (T+15 a T+45, 30 min)

- **Docente:**
    - lê a rubrica com a turma: três regras, quatro níveis (4 min);
    - conduz a **AT01** em equipes de quatro, com as cartas (8 min), e confere pedindo **a linha que prova** (3 min);
    - conduz a **AT02**: cada um se dá um nível, faz um ajuste, com commit e push (15 min).
- **Alunos:** defendem cada um uma carta; decidem o nível em equipe; aplicam a rubrica no próprio programa; ajustam, executam, gravam e enviam.
- **Recursos:** slides 6 a 15; `Atividades/Cartas_da_Rubrica_AT01.pdf`; caderno (AT01 e AT02). **O Material Teórico é entregue depois da conferência da AT01**: a seção 3 explica o caso das cartas.
- **Resultado esperado:** a maioria das equipes acerta o maior e o menor nível. Cada aluno tem um commit de ajuste ou a justificativa de que não precisou.

### E3 — O ensaio da entrega (T+45 a T+100, 55 min)

- **Docente:**
    - **demonstra** com o controle sem fio (10 min): o objeto novo em três lugares; o teste que falha e a correção; o diagrama que ficou para trás;
    - conduz a **AT03** (25 min): a lista do que falta, a tabela de testes de novo, o diagrama ao lado do código. Fica com quem não terminou a `OrdemDeServico` ou o diagrama;
    - conduz a **AT04** (20 min): regras (2), o colega no VAR (10), a correção e o commit (8).
- **Alunos:** completam o que falta; repetem os casos no programa de hoje; trocam de cadeira, testam o programa do colega e escrevem o que viram; voltam e corrigem o próprio.
- **Recursos:** slides 16 a 27; `Material_do_Docente/Demonstracao/Demonstracao_Controle`; `Codigo_Fonte/Exemplo_ControleSemFio`; caderno (AT03 e AT04); Material Teórico, seções 5 a 8.
- **Resultado esperado:** cada aluno sabe quais casos passam e tem o diagrama igual ao código, ou sabe o que falta.

### Intervalo (15 min, não letivo)

O slide 28 fica na tela. O docente separa os cartões X e Y e abre o registro.

### E4 — Prova prática da SA1 (T+100 a T+185, 85 min)

- **Docente:**
    - explica as quatro partes, o que pode consultar e o que vai ser avaliado; entrega o cartão X ou o Y (5 min);
    - durante a **AT05** (80 min: Parte A 25, Parte B 20, Parte C 15, Parte D 20), passa em cada computador: olha os testes, lê o código com a rubrica e conversa. São cerca de 3 min por aluno;
    - diz só **qual teste falhou**. O aluno pode corrigir até o fim do tempo;
    - indica a AT07 a quem travar e a AT06 a quem terminar.
- **Alunos:** criam a máquina e a ordem do cartão; testam os seis casos; explicam onde fica cada dado; conferem o diagrama, gravam e enviam a versão entregue.
- **Recursos:** slides 29 a 36; `Avaliacao/Cartoes_da_Prova_AT05.pdf` (só agora); caderno (AT05 a AT07); `Avaliacao/Conferir_SA1.ps1` (opcional); rubricas e registro (Critérios, seções 3 a 7).
- **Resultado esperado:** a maioria entrega a tela certa e o commit `Versão entregue da SA1`. O docente tem o registro de todos ou sabe quem falta.

**Turmas com mais de 25 alunos:** 3 min por aluno não cabem em 80 min. O docente conversa 2 min com cada um e confere os casos depois da aula, com uma cópia do repositório e o conferidor (Guia do Docente, seção 5).

### E5 — Correção e fechamento da SA1 (T+185 a T+225, 40 min)

- **Docente:**
    - recolhe as folhas da prova, as duas tabelas de testes e os cartões (3 min);
    - corrige projetando os dois turnos: "que erro deixaria esta linha diferente?" (10 min);
    - aplica a autoavaliação (10 min) e recolhe (2 min);
    - mostra o caminho das seis aulas, dá a devolutiva coletiva e explica a recuperação sem dizer quem vai fazer (10 min);
    - apresenta a Aula 7: um objeto feito de outros objetos (3 min); confere se todos saíram da conta (2 min).
- **Alunos:** acompanham a correção; preenchem a autoavaliação; saem da conta do GitHub no computador da escola.
- **Recursos:** slides 37 a 44; `Autoavaliacao_SA1`; `Gabaritos/Codigo/Turno_X` e `Turno_Y`.
- **Resultado esperado:** cada um sabe quais testes passou. Ninguém recebe menção hoje: a devolutiva individual é na Aula 7.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 13 seções curtas:

1. o que é entregar;
2. a oficina em seis aulas;
3. código limpo, agora com classes;
4. três perguntas para ler o próprio código;
5. um objeto novo entra em três lugares;
6. testar com a tabela;
7. o diagrama e o código, linha por linha;
8. o VAR: conferir o trabalho de um colega;
9. de quem é este dado?;
10. quando um teste falha;
11. indústria;
12. resumo e o roteiro da entrega;
13. verificação.

**Apresentação:** `Apresentacao.pptx`, 44 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem as respostas das atividades nem as telas da prova: isso fica nas anotações e no gabarito.

**Guias das ferramentas:** os mesmos de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10; draw.io. |
| Como criar o projeto | Já vem pronto: `Material_do_Docente/Demonstracao/Demonstracao_Controle`, com um teste que falha e o diagrama atrasado, de propósito. |
| Passo a passo | Tutorial do docente, seção 3, E3. São três cenas: o objeto novo, o teste que falha, o diagrama atrasado. |
| Código-fonte completo | `Codigo_Fonte/Exemplo_ControleSemFio`: as classes `Controle` e `Jogador`, já corrigidas, com o diagrama certo. |
| Explicação do código | Cada jogador guarda a ficha do controle que usa. O controle cuida da própria bateria: uma partida gasta 15%, e sem bateria ele recusa. |
| Resultado esperado | A tela abaixo. Depois da Nina, uma linha a mais: `Nina: controle com 45% de bateria`. |
| Exemplos de entrada e saída | Entrada: uma linha de teste. Saída: a mensagem de recusa, como na tabela abaixo. |
| Possíveis erros e correção | Material Teórico, seção 10, e Gabarito, seção 8. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

```text
Lia: controle com 70% de bateria
Caio: controle com 5% de bateria
```

| Entrada: a linha de teste | Saída, no exemplo corrigido |
|---|---|
| `azul.Bateria = 100;` | Não compila: CS0272 |
| `Controle teste = new Controle(120);` | `Bateria inválida: 120%. Use de 0 a 100.` Na demonstração, **antes da correção, passa sem aviso** |
| `caio.Controle.Jogar();` | `Só 5% de bateria. Uma partida gasta 15%.` |

**Validação técnica:**

- 82 programas da aula foram testados com o .NET SDK 10.0.100 em 25/12/2026: as quatro cartas, o exemplo, a demonstração, os 14 casos da SA1, os dois turnos da prova com os seis testes de cada um, as versões com erro, a AT06 e a recuperação. 71 compilaram e se comportaram como previsto. Os outros 11 não compilam, de propósito.
- O conferidor (`Avaliacao/Conferir_SA1.ps1`) foi testado no projeto certo, nos dois turnos, e em 13 versões com problema: nove com erro numa regra, uma só com a `Maquina`, uma ainda em vetores, uma com o diagrama atrasado e uma que não compila. Apontou cada uma e não mudou o repositório de teste.
- O roteiro do Git, do ajuste à versão entregue, foi executado com o Git 2.51.2 (`_fontes/codigo_be_a006.py testar`). O envio foi feito para um repositório **no próprio computador**.
- Os diagramas nascem do código (`_fontes/drawio_be_a006.py`). A linha nova do diagrama da demonstração foi escrita na tela real do draw.io.

**Não testado:**

- os tempos da AT04 e da prova com uma turma: são estimativas;
- a edição Community do Visual Studio;
- o conferidor num computador do laboratório: a escola pode bloquear scripts (PEN-05);
- o envio **deste** projeto ao GitHub, com a conta de um aluno (o mesmo procedimento foi testado no GitHub na Aula 15 de Lógica);
- a impressão e o recorte das cartas e dos cartões.

## F. Atividades

`Atividades/Atividades_Aula_006.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação com gameficação: que nível é este código? (equipes de quatro, com as cartas) | 15 min |
| AT02 | Prática individual: o meu código na rubrica e o último ajuste | 15 min |
| AT03 | Prática individual: a minha conferência, com a tabela de testes e o diagrama | 25 min |
| AT04 | Revisão em pares: o VAR do cadastro | 20 min |
| AT05 | **Prova prática da SA1** (avaliação somativa) | 80 min |
| AT06 | Complementar, para quem terminar a AT05 antes: a música pulada | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 em passos menores | 80 min, no lugar do enunciado da AT05 |

Anexos:

- a pasta `Codigo_Fonte/` (o exemplo do controle e a AT06, cada um com o diagrama);
- `Atividades/Cartas_da_Rubrica_AT01.pdf`, com as 4 cartas em 2 páginas, um jogo por equipe;
- `Atividades/Autoavaliacao_SA1.md` (e PDF), uma folha por aluno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_006.md`. A avaliação é **somativa da SA1**, como está na linha BE-A006 do plano de ensino: "somativa da SA1 (prova prática) e autoavaliação".

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Classes e objetos (BE-CT01), **BE-SA1-CR01** | Somativa, dicotômico | Prova prática (MSEP p. 128), Parte A | A tela com a máquina e a ordem novas; o `Program.cs` |
| Dados protegidos (BE-CT01), **BE-SA1-CR02** | Somativa, dicotômico | Prova prática, casos 1 a 14 e P1 a P6 | As duas tabelas de testes e a Parte B |
| Diagrama (BE-CT02), **BE-SA1-CR03** | Somativa, dicotômico | Lista de verificação D1 a D6 (MSEP p. 129-133) | `Diagrama_de_Classes.drawio` e `.png` |
| Código limpo (BE-CT03), **BE-SA1-CR04** | Somativa, gradual | Rubrica de 4 níveis (MSEP p. 129-133) | O projeto; a escolha explicada |
| Pensamento analítico (BE-CS02), **BE-SA1-CR05** | Somativa, gradual | Ficha de observação (MSEP p. 127) e rubrica de 4 níveis | A Parte C e a conversa; as observações da SA1 |
| Percepção do aluno | Autoavaliação, sem nota | Folha da SA1 (MSEP p. 129) | Folha preenchida |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 25/12/2026)

1. **A prova não pede classe nem método novo.** Chegam uma máquina e uma ordem: quem fez os objetos nas Aulas 1 a 4 acrescenta cada um em três lugares, sem mexer nas classes.
2. **O ensaio (E3) vem antes da prova.** O docente mostra as três situações com o controle sem fio, o aluno confere o próprio programa e um colega confere de novo.
3. **O papel do colega é o do VAR:** diz o que viu e não corrige. O que ele escreve não entra no registro.
4. **Dois cartões na prova, X e Y,** com a mesma dificuldade. Vizinhos recebem cartões diferentes.
5. **Consulta liberada** ao próprio material e aos guias, sem colegas e sem código pronto de assistente de inteligência artificial.
6. **O docente diz qual teste falhou, e o aluno pode corrigir até o fim do tempo.** Foi assim nas entregas de Lógica.
7. **O CR02 usa a tabela inteira:** os casos 1 a 14 e os seis da prova. O texto do critério diz "em todos os casos".
8. **O CR03 é decidido por D1 a D5.** A seta (D6) é ensinada e corrigida, mas não está no texto do critério.
9. **O telefone do técnico, na Parte C, não cabe em nenhuma das duas classes.** Perceber isso sozinho é sinal do nível 4 no CR05. Quem precisa de uma pergunta pode chegar ao nível 3.
10. **O nível do CR05 junta a SA1 inteira,** com a ficha da Aula 1 e as anotações das Aulas 4 e 5.
11. **O envio ao GitHub é pedido, mas não decide critério.** Nenhum critério da SA1 fala dele.
12. **Recuperação com a loja de jogos, só nas partes que faltaram.**
13. **Nenhuma menção é dita em sala hoje.** A devolutiva individual, por critério, é na Aula 7.
14. **Depois da prova, os cadastros ficam diferentes** (PRENSA-11 ou PRENSA-12). A Aula 7 começa com isso: cada um recebe também a máquina do outro cartão.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a preparação, com a lista do que imprimir e copiar;
    - o passo a passo de cada atividade e as três cenas da demonstração;
    - o roteiro de 3 minutos por aluno na prova;
    - o conferidor, os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_006.md` — respostas de todas as atividades, com as saídas reais e os erros típicos testados.
- `Gabaritos/Codigo/` — o cadastro nos turnos X e Y, a solução da AT06 e as da recuperação.
- `Demonstracao/Demonstracao_Controle` — o projeto da E3, com as falhas de propósito.
- `PontoDePartida_Aula5/SA1_CadastroDaOficina` — o projeto como deve estar no começo da aula, com o diagrama, para quem faltou ou perdeu a pasta.
- `../Avaliacao/` — critérios, rubricas e registro; os cartões da prova (entregar só na E4); `Conferir_SA1.ps1`; a recuperação (`Recuperacao_SA1_Loja_de_Jogos.md` e a pasta `Recuperacao_SA1`).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A006 do plano de ensino aprovado: BE-CT01, CT02 e CT03 (PC p. 48); socioemocional BE-CS02 (PC p. 49); 4.1 e 4.3 (PC p. 49); 4.3.6 e 5.1 (PC p. 50). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Situação-problema (p. 116), estratégias (p. 121), gameficação (p. 123), avaliação (p. 125, 127-133), plano de aula (p. 143), mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 49-50). |
| O tempo das atividades é realista? | Em princípio sim, até 25 alunos. Riscos: quem chega sem a `OrdemDeServico` pronta e a conversa individual na prova. Há uma alternativa para turmas maiores (seção C). Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com a rubrica comentada, o teste com tabela, a pergunta "de quem é este dado?" e o roteiro da entrega. |
| Existem exemplos práticos? | Sim: o controle sem fio, em quatro cartas e num projeto organizado. Todos os programas foram executados. |
| Existem atividades contextualizadas? | Sim: a máquina e a ordem que chegam à oficina da Metalúrgica Horizonte (fictícia), o VAR e a playlist do treino. |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: os cinco critérios da BE-SA1, com as duas rubricas de 4 níveis escritas. |
| Existem instrumentos de avaliação? | Sim: prova prática com casos de teste, lista de verificação do diagrama, rubricas, ficha de observação, autoavaliação e registro. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 25/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: a rubrica aparece num jogo antes de valer; há ensaio e ajuda de um colega antes da prova; a prova usa o que o aluno já fez; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: é a entrega do que foi construído nas Aulas 1 a 5. |
| Está registrada no cronograma? | Sim, BE-A006 no cronograma mestre (ENC-0085, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 25/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 25/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
