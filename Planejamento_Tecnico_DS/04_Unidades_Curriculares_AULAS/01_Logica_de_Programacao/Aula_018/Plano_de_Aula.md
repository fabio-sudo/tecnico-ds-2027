# LOG-A018 — Branches e pull requests com revisão de código

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 24/12/2026 · **Validação:** aprovada pelo docente responsável em 24/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
>
> **Base:**
>
> - Plano de ensino de LOG v0.2, aprovado em 15/12/2026.
> - LOG-SA4, aprovada em 15/12/2026.
> - Aulas 1 a 17 aprovadas (de 17/12 a 24/12/2026).
>
> **Formato:** o mesmo molde das aulas anteriores, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a turma entende a *branch* com um **plano de jogo**, num arquivo de texto, antes de usar no programa;
> - o programa, as três melhorias e o texto dos pedidos vêm **prontos**: a aula é sobre o caminho, e não sobre inventar código;
> - os rascunhos funcionam e têm problemas de propósito, para quem revisa ter o que achar;
> - as telas do guia são **reais**, de um repositório privado de teste.
>
> Empresa, pessoas, times e dados são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro;
- **PR** = *pull request*.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A018 |
| Número da aula | 18 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 07/06/2027 (segunda-feira) no cronograma mestre (ENC-0086). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 67,50 h de 75 h (90 %) |
| Tema | *Branches* e *pull requests* com revisão de código |
| Situação de aprendizagem | LOG-SA4 — A semana perdida da equipe de manutenção. **Aula 2 de 4 da SA** (Aulas 17 a 20): a equipe usa a solução que a empresa do caso adotou. |
| Pré-requisitos | Aula 5: `git add`, `git commit` e `git log`. Aula 14: métodos e as três regras de código limpo. Aula 15: repositório no GitHub, `git push` e `git clone`. Aula 17: por que o segundo envio foi recusado; os trios. |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | Terminal do Windows, com o Git para Windows; Visual Studio 2026 Community com o .NET 10; Bloco de Notas; GitHub, no navegador, com a conta da Aula 15; as cartas e a Lista do Revisor, um jogo por trio; caderno impresso. **Precisa de internet** da E3 à E7, com acesso a `github.com` (confirmar com a TI, PEN-05). O uso das contas pessoais depende da coordenação (PEN-10). Há um plano para a aula sem internet. |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **criar** uma *branch*, trocar entre *branches* e explicar por que o arquivo muda;
- **trabalhar** num repositório privado com outras duas pessoas;
- **abrir** um *pull request* com um título que diz o que mudou e uma descrição com o que mudou, por que e como foi testado;
- **revisar** o código de um colega, com sugestões concretas de código limpo;
- **responder** à revisão, corrigir na mesma *branch* e juntar;
- **trazer** para o seu computador o que a equipe juntou.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB14 | Criar repositórios Git locais e remotos para controle de versionamento | PC p. 30 | O repositório local do plano de jogo (AT01); o repositório remoto do trio, com *branches* e *pull requests* (AT02, AT03 e AT05) |
| LOG-CB11 | Aplicar técnicas de código limpo (clean code) | PC p. 30 | Achar nomes vagos, números soltos e métodos com duas tarefas no código do colega, e corrigir os seus (AT04 e AT05) |

São as duas capacidades básicas da linha LOG-A018 do plano de ensino aprovado. É retomada, sem conteúdo novo: LOG-CB13 (PC p. 30), executar e conferir no Visual Studio.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 7.2 | Pull Requests | PC p. 30 | **Desenvolvido:** abrir, revisar, responder, juntar e trazer |
| 3.8 | Técnicas de código limpo (clean code) | PC p. 30 | Retomado das Aulas 14 e 16 e aplicado à **revisão** do código de outra pessoa |

*Branch*, `git push`, `git pull` e `git clone` não aparecem com esses nomes na ementa. São conhecimentos instrumentais para o item 7.2 (LOG-SA4, seção 17).

**Fora do recorte de hoje:** conflito de mesclagem (7.3, Aula 19). As três melhorias mexem em métodos diferentes, para não haver conflito. Também ficam fora: `git rebase`, `git stash`, *issues*, *fork* e regras de proteção da *branch*.

### Capacidades socioemocionais

**LOG-CS03 — Demonstrar inteligência emocional** (PC p. 30), capacidade socioemocional da SA4.

- Critério gradual LOG-SA4-CR05: "Inteligência emocional: dá e recebe feedback de revisão com respeito e trata o conflito sem atribuir culpa (rubrica de 4 níveis)."
- **Hoje: segunda observação, sem nível.** O aluno escreve e recebe comentários sobre o código. A frase do dia: "o VAR revisa o lance, e não o jogador". O nível é registrado no fim da SA4.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Relações Socioprofissionais | Dar e receber revisão; combinar quem faz o quê antes de começar; ninguém junta sozinho |
| Leitura e Comunicação | Título e descrição que outra pessoa entende sem abrir o código; comentário com o que vi, por quê e sugestão |
| Cidadania e Ética | Criticar o código sem criticar a pessoa; repositório privado; ninguém aprova sem ler |
| Raciocínio Lógico e Análise de Dados | Prever o que o arquivo vai mostrar em cada *branch*; prever o que o programa vai mostrar antes e depois do `git pull` |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| Muitos comandos no Terminal | Memória de trabalho, atenção | AT07, com um comando por vez e a resposta esperada ao lado; copiar e colar os comandos do PDF |
| O site em inglês | Quem não lê inglês | O Guia do Git mostra cada botão numerado; **Traduzir para português** no navegador |
| Verde e vermelho em **Files changed** | Daltonismo | Olhar os sinais `+` e `-` no começo da linha. O GitHub tem temas para daltonismo, em **Settings**, **Appearance** |
| AT05: escrever comentários | Dificuldade com a escrita | O colega digita o que o aluno dita; a Lista do Revisor na mesa, com os modelos |
| Receber crítica por escrito | Ansiedade | Combinar antes quem revisa; ler os comentários junto com o docente, primeiro |
| Letras pequenas no site | Baixa visão | Ctrl + sinal de mais no navegador; letra maior no Terminal |
| AT04: cartas na mesa | Mobilidade reduzida | As cartas vão até a mesa do aluno, e ninguém se desloca |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Nenhuma mudança chega ao programa oficial sem que outra pessoa leia.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - O *pull request* guarda quem mudou, o que mudou, por que e quem conferiu: é a **rastreabilidade**.
- **Objetivo da UC** (PC p. 29): "desenvolver algoritmos, por meio de lógica de programação e versionamento, para resolução de problemas".
- **Na indústria:** a mudança de um programa de máquina também passa por outra pessoa antes de entrar (Material Teórico, seção 14).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 30 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Estudo de caso: a turma põe em prática a solução discutida na Aula 17 | MSEP p. 116-117 |
| Exposição dialogada com demonstração, atividade prática, trabalho em grupo | MSEP p. 121 |
| Funções da avaliação (formativa) | MSEP p. 125 |
| Instrumentos: ficha de observação e autoavaliação | MSEP p. 127 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157-158 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E4 e E5.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+15 | 15 | A frase com mais vermelhos (4); a pergunta que ficou (4); os Quadros de volta (4); os números do trio e a pasta (3) | Exposição dialogada; feedback |
| E2 | T+15 a T+50 | 35 | A *branch* é a jogada de treino (6); AT01 (26); conversa (3) | Demonstração; atividade prática |
| E3 | T+50 a T+80 | 30 | Quem faz o quê (3); AT02, o repositório do trio (25); conferência (2) | Trabalho em grupo |
| E4 | T+80 a T+120 | 40 | Demonstração da cantina: do Terminal ao *pull request* (8); AT03 (30); fechamento (2) | Demonstração; atividade prática |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+120 a T+145 | 25 | O VAR revisa o lance (3); AT04 (19); conversa (3) | Trabalho em grupo |
| E6 | T+145 a T+195 | 50 | Demonstração da revisão (8); AT05, partes A a C: revisar (15), responder (15), juntar (10); conversa (2) | Demonstração; **revisão em pares** |
| E7 | T+195 a T+210 | 15 | AT05, Parte D: trazer para os três computadores (10); comparar com a semana perdida (5) | Atividade prática; discussão |
| E8 | T+210 a T+225 | 15 | Três ideias (4); confira o seu *pull request* (4); semáforo (4); próxima aula (3) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 15 + 35 + 30 + 40 + 25 + 50 + 15 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- *branch* e repositório do trio (E2 e E3): 65 min;
- *pull request*, revisão e junção (E4 a E7): 130 min;
- abertura e fechamento (E1 e E8): 30 min.

### E1 — A pergunta que ficou (T+0 a T+15, 15 min)

- **Docente:**
    - retoma a frase com mais vermelhos no semáforo da Aula 17 (4 min);
    - volta à demonstração: "o computador 2 foi recusado. Como ele consegue enviar?" (4 min);
    - devolve os Quadros de análise, com o ponto forte e o item para completar (4 min);
    - pede que o trio escolha os números 1, 2 e 3 e crie a pasta `LOG\Aula18` (3 min).
- **Alunos:** respondem; leem a devolutiva do Quadro; anotam os números e os usuários do GitHub na capa do caderno.
- **Recursos:** slides 1 a 5; Quadros da Aula 17; `Codigo_Fonte` compactado.
- **Resultado esperado:** a turma lembra que o envio foi recusado porque os dois enviavam para a mesma linha.

### E2 — A jogada de treino (T+15 a T+50, 35 min)

- **Docente:** apresenta a *branch* com o plano de jogo (3 min) e abre a atividade (3 min); acompanha a **AT01**: Parte A (12 min), Parte B (8 min) e Parte C (6 min); mostra o desenho da pasta **depois** do palpite; fecha com a pergunta sobre a semana perdida (3 min).
- **Alunos:** criam uma *branch*, mudam o plano, voltam para a `main` e veem o arquivo mudar; juntam uma jogada e jogam outra fora.
- **Recursos:** slides 6 a 13; `Codigo_Fonte/AT01_JogadaDeTreino`; caderno (AT01); Material Teórico, seções 2 a 4; Guia do Git, seções 30 e 31.
- **Resultado esperado:** a maioria explica que a mudança não sumiu: ela está na outra *branch*.

### E3 — Um repositório para o trio (T+50 a T+80, 30 min)

- **Docente:** divide as tarefas entre as pessoas 1, 2 e 3 (3 min); acompanha a **AT02** (25 min), com atenção ao repositório **privado** e ao convite; confere os três computadores (2 min).
- **Alunos:** a pessoa 1 cria, envia e convida; as pessoas 2 e 3 leem o programa, aceitam o convite e clonam; os três executam.
- **Recursos:** slides 14 a 17; `Codigo_Fonte/Monitor_do_Trio`; caderno (AT02); Guia do Git, seções 21, 22, 25 e 26.
- **Resultado esperado:** o mesmo programa nos três computadores, ligado ao mesmo repositório privado.

### E4 — Peça para juntar (T+80 a T+120, 40 min)

- **Docente:** **demonstra** com a cantina do time, da *branch* ao *pull request* aberto (8 min); conduz a **AT03** (30 min); fecha com "a `main` já mudou?" (2 min).
- **Alunos:** colam a melhoria na sua *branch*, executam, enviam e abrem o *pull request*, com título e descrição.
- **Recursos:** slides 18 a 26; `Material_do_Docente/Demonstracao_Cantina_do_Time`; `Codigo_Fonte/Melhorias`; `modelo_pull_request.txt`; caderno (AT03 e AT07); Material Teórico, seções 5 a 7; Guia do Git, seções 32 e 33.
- **Resultado esperado:** três *pull requests* abertos por trio, e a `main` igual ao ponto de partida.

### Intervalo (15 min, não letivo)

O slide 27 fica na tela.

### E5 — O VAR do código (T+120 a T+145, 25 min)

- **Docente:** compara a revisão com o VAR (3 min); conduz a **AT04** (19 min); fecha com "qual comentário vocês gostariam de receber?" (3 min).
- **Alunos:** separam oito comentários em três montes; escrevem um comentário cada um, com o que viram, por quê e uma sugestão.
- **Recursos:** slides 28 a 32; `Atividades/Cartas_O_VAR_do_Codigo.pdf`; `Atividades/Lista_do_Revisor.pdf`; caderno (AT04); Material Teórico, seções 8 a 12.
- **Resultado esperado:** cada pessoa escreveu um comentário que o trio saberia atender.

### E6 — Revisar, responder e juntar (T+145 a T+195, 50 min)

- **Docente:** **demonstra** a revisão do *pull request* da cantina (8 min); acompanha a **AT05**: Parte A (15 min), Parte B (15 min) e Parte C (10 min); observa como os comentários são escritos e recebidos; conversa rápida (2 min). Quem termina antes faz a AT06.
- **Alunos:** revisam o *pull request* de um colega; respondem à revisão do seu; corrigem na mesma *branch*; juntam um de cada vez.
- **Recursos:** slides 33 a 41; caderno (AT05 e AT06); Lista do Revisor; Guia do Git, seções 34 a 37 e 39.
- **Resultado esperado:** os três *pull requests* juntados, todos com comentário e resposta.

### E7 — De volta para os três computadores (T+195 a T+210, 15 min)

- **Docente:** conduz a **AT05, Parte D** (10 min), com o palpite antes do `git pull`; compara com a semana perdida (5 min).
- **Alunos:** trazem a `main`, executam e veem as três melhorias; apagam a *branch*.
- **Recursos:** slides 42 a 44; caderno (AT05, Parte D); Guia do Git, seção 38.
- **Resultado esperado:** o mesmo programa nos três computadores, com três melhorias, das quais cada pessoa escreveu uma.

### E8 — Fechamento (T+210 a T+225, 15 min)

- **Docente:** retoma as três ideias (4 min); conduz a conferência do *pull request* (4 min) e o semáforo (4 min); apresenta a Aula 19 (3 min). Recolhe a última folha do caderno.
- **Alunos:** conferem os cinco itens do seu *pull request*, marcam o semáforo e escrevem um comentário que os ajudou.
- **Recursos:** slides 45 a 48; caderno (última folha).
- **Resultado esperado:** o docente tem as folhas e o endereço dos repositórios para registrar o LOG-SA4-CR01.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 16 seções curtas:

1. a pergunta que ficou;
2. *branch*: a jogada de treino;
3. a pasta muda com você;
4. criar, mudar, voltar;
5. enviar a *branch*;
6. o que é um *pull request*;
7. um bom pedido;
8. ler o verde e o vermelho;
9. o que olhar numa revisão;
10. Vi, Por quê, Sugestão;
11. revisa-se o código, e não a pessoa;
12. receber uma revisão;
13. juntar e trazer;
14. indústria;
15. resumo e palavras novas;
16. verificação.

**Guia da ferramenta (seções novas, acrescentadas sem mudar as anteriores):** `../Ferramentas/Guia_Git.md`, seções 30 a 40, com telas reais: da *branch* ao `git pull`, a sugestão pronta, a *branch* do colega e a tradução das mensagens.

**Apresentação:** `Apresentacao.pptx`, 48 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- As telas da revisão usam a cantina do time, e não o Monitor do Trio: os slides **não** mostram os problemas dos três rascunhos nem os montes da AT04.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Terminal, Visual Studio e navegador, no computador do projetor, com a conta do GitHub do docente. Precisa de internet. |
| Como criar o projeto | O docente cria **antes** o repositório privado `cantina-do-time`, com a pasta `Material_do_Docente/Demonstracao_Cantina_do_Time/Cantina` (Guia do Docente, seção 2). |
| Passo a passo | Guia do Docente, seção 3, E4 e E6. Os textos para colar estão em `Roteiro_da_Demonstracao.txt`. |
| Código-fonte completo | Abaixo: o programa, a mudança e a versão revisada (`Gabaritos/Codigo/Cantina_revisada`). |
| Explicação do código | O programa diz quantos copos foram pedidos. A mudança mostra o total. O rascunho tem o preço solto e uma variável de uma letra. |
| Resultado esperado | O *pull request* aberto na E4, revisado e juntado na E6. |
| Exemplos de entrada e saída | Abaixo. |
| Possíveis erros e correção | O aviso amarelo não aparece: **Pull requests**, **New pull request**. Mais casos no Guia do Docente, seção 4. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

O programa, antes:

```csharp
// Cantina do time: o pedido de açaí depois do treino.

int copos = 3;

Console.WriteLine("CANTINA DO TIME");
Console.WriteLine($"Copos de açaí: {copos}");
```

A mudança do *pull request* e a versão depois da revisão:

```csharp
double t = 8.40 * copos;
Console.WriteLine($"Total: {t:F2}");
```

```csharp
// Cantina do time: o pedido de açaí depois do treino.

const double PrecoDoAcai = 8.40;

int copos = 3;

Console.WriteLine("CANTINA DO TIME");
Console.WriteLine($"Copos de açaí: {copos}");
double total = PrecoDoAcai * copos;
Console.WriteLine($"Total: R$ {total:F2}");
```

As telas: antes, `CANTINA DO TIME`, `Copos de açaí: 3`. Com a mudança: `CANTINA DO TIME`, `Copos de açaí: 3`, `Total: 25,20`. Depois da revisão: `CANTINA DO TIME`, `Copos de açaí: 3`, `Total: R$ 25,20`.

O caminho no Terminal, com as respostas reais:

```text
> git switch -c melhoria-total
Switched to a new branch 'melhoria-total'
> git add .
> git commit -m "Mostra o total do pedido"
[melhoria-total cd79dfb] Mostra o total do pedido
 1 file changed, 2 insertions(+)
> git push -u origin melhoria-total
remote: Create a pull request for 'melhoria-total' on GitHub by visiting:
remote:      https://github.com/SEU-USUARIO/cantina-do-time/pull/new/melhoria-total
 * [new branch]      melhoria-total -> melhoria-total
```

Depois de juntar no site:

```text
> git switch main
> git pull
Updating d7e3c09..90db341
Fast-forward
 Cantina/Program.cs | 4 ++++
 1 file changed, 4 insertions(+)
```

**Validação técnica (24/12/2026):**

- 26 programas foram compilados e executados com o .NET SDK 10.0.100, sem avisos: o Monitor do Trio, cada rascunho, cada versão revisada, os códigos da AT04 e as variações com o limite em 65 °C e com uma leitura a menos.
- As três melhorias foram juntadas nas **6 ordens possíveis**, com os rascunhos e com as versões revisadas, **sem conflito**. Com a quarta melhoria, do grupo de quatro pessoas, foram as 24 ordens.
- O caminho inteiro foi feito num repositório **privado** de teste no GitHub, com seis *pull requests*: abrir, comentar na linha, aceitar uma sugestão, corrigir, responder, resolver, juntar, apagar a *branch* e trazer.
- O plano sem internet foi executado do começo ao fim: três *branches* num computador só, com a revisão no `git diff` e no papel.
- As mensagens de erro do Guia do Git, seção 40, foram provocadas uma a uma.

**Não testado:**

- **Approve** com uma segunda conta. O GitHub não deixa aprovar o próprio pedido, e o teste foi feito com uma conta só. O passo segue a documentação do GitHub;
- aceitar o convite para o repositório com outra conta;
- o GitHub na rede da escola.

**Pendente (PEN-05):** conferir no laboratório, **antes da aula**, o acesso a `github.com`, a janela do login e a saída da conta. **Na véspera**, abrir um *pull request* de teste: as telas do site mudam.

## F. Atividades

`Atividades/Atividades_Aula_018.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação: a jogada de treino (individual, Terminal e Bloco de Notas) | 26 min |
| AT02 | Em equipe: o repositório do trio (cada um no seu computador) | 25 min |
| AT03 | Prática guiada: a minha melhoria e o meu *pull request* (individual, no repositório do trio) | 30 min |
| AT04 | Em equipe: o VAR do código (trio, com as cartas) | 19 min |
| AT05 | **Desafio profissional da SA4:** revisar o colega, responder e juntar (trio) | 40 + 10 min |
| AT06 | Complementar, para quem terminar a AT05 antes: a quarta melhoria | 20 min |
| AT07 | Apoio, para alunos com dificuldade: o caminho em passos menores | O mesmo da AT03 e da Parte D da AT05 |

Anexos:

- a pasta `Codigo_Fonte/` (o plano de jogo, o Monitor do Trio, as três melhorias e o modelo do *pull request*);
- `Atividades/Cartas_O_VAR_do_Codigo.pdf`, com 8 comentários e 2 códigos (2 páginas);
- `Atividades/Lista_do_Revisor.pdf`, 1 página, fica na mesa;
- `Atividades/Folha_do_Pull_Request.pdf`, 1 página, só para a aula sem internet;
- a última folha do caderno: "Confira o seu *pull request*" e o semáforo.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_018.md`. A avaliação é **formativa**, como está na linha LOG-A018 do plano de ensino. A evidência são os **pull requests revisados**.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| *Pull request* e resposta à revisão (LOG-CB14), **LOG-SA4-CR01** | Dicotômico, **registrado hoje** | Lista P1 a P5 (MSEP p. 129-133) | O *pull request*, com a conversa |
| Revisão de código (LOG-CB11), **LOG-SA4-CR04** | Gradual, **primeira amostra**, com nível provisório | Rubrica de 4 níveis | Os comentários no *pull request* do colega |
| Inteligência emocional (LOG-CS03), **LOG-SA4-CR05** | Gradual, **segunda observação, sem nível** | Ficha de observação (MSEP p. 127) | Os comentários e as respostas |
| *Branch* e repositório do trio | Formativa | Observação da turma | AT01 e a tabela da AT02 |
| Percepção do aluno | Autoavaliação, sem nota | "Confira o seu *pull request*" e semáforo (MSEP p. 129) | Última folha do caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 24/12/2026)

1. **A *branch* entra com um arquivo de texto.** O aluno vê a linha mudar no Bloco de Notas antes de lidar com código, Visual Studio e site ao mesmo tempo.
2. **Um programa novo e curto para o trio**, e não o Monitor de Turno de cada um. Os três começam do mesmo ponto, e ninguém mexe no portfólio da SA3.
3. **As melhorias vêm prontas.** O tempo vai para o caminho do *pull request* e para a revisão.
4. **Os rascunhos têm problemas de propósito, e a turma sabe disso.** Quem revisa acha alguma coisa de verdade; quem recebe o comentário não se sente culpado, porque o texto não é dele.
5. **Cada melhoria num método diferente.** Hoje não há conflito. O método `Classificar` fica guardado para a Aula 19.
6. **Revisão em anel:** 1 revisa 2, 2 revisa 3, 3 revisa 1. Todos dão e todos recebem.
7. **Treino antes da revisão de verdade.** Na AT04 o código é de mentira, e ninguém fica chateado.
8. **Junta um de cada vez, com os três olhando.** É mais lento e evita que o trio se perca.
9. **Um repositório privado por trio, criado pela pessoa 1**, com o docente convidado.
10. **O LOG-SA4-CR01 é registrado hoje.** Quem não atingir completa no mesmo *pull request* ou refaz na Aula 19 ou na 20.
11. **A rubrica do LOG-SA4-CR04 vale para as Aulas 18 a 20**, com o registro da melhor revisão.
12. **Grupo de quatro:** há uma quarta melhoria pronta em `Material_do_Docente/Grupo_de_Quatro`.
13. **O Guia do Git ganhou as seções 30 a 40.** As seções das aulas já aprovadas não mudaram.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a preparação, com o repositório da demonstração;
    - o passo a passo de cada atividade, com as perguntas para fazer à turma;
    - os erros que vão aparecer e como ajudar sem dar a resposta;
    - o plano para a aula sem internet, os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_018.md` — respostas de todas as atividades, com as saídas reais, os problemas de cada rascunho e uma revisão completa.
- `Gabaritos/Codigo/` — o Monitor do Trio revisado, a quarta melhoria, os dois códigos da AT04 e a cantina revisados.
- `Demonstracao_Cantina_do_Time/` — o programa e os textos da demonstração.
- `Grupo_de_Quatro/` — a melhoria 4, só para grupo de quatro pessoas.
- `../Avaliacao/` — critérios e instrumentos da aula (lista P1 a P5, rubrica, observação, registro).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha LOG-A018 do plano de ensino aprovado: LOG-CB14 e CB11; socioemocional LOG-CS03; 7.2 e 3.8 (PC p. 30). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Estratégias (p. 121), estudo de caso (p. 116-117), avaliação (p. 125, 127, 129-133), plano de aula (p. 143), mediação (p. 152), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 30). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: o convite e o login na E3, e a revisão da E6. O Guia do Docente diz o que encurtar em cada caso. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com dois exemplos resolvidos (o plano de jogo e a cantina) e onze seções novas no Guia do Git. |
| Existem exemplos práticos? | Sim: o plano de jogo, a cantina do time, o placar do vôlei e a barra de vida. |
| Existem atividades contextualizadas? | Sim: a final de domingo e as melhorias pedidas pela Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 24/12/2026. Os rascunhos têm problemas de código limpo de propósito. Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: LOG-SA4-CR01, com a lista P1 a P5; primeira amostra do CR04, com rubrica; segunda observação do CR05. |
| Existem instrumentos de avaliação? | Sim: lista de verificação, rubrica, ficha de observação, autoavaliação e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 24/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: a *branch* vem com um arquivo de texto antes do código; a revisão é treinada com cartas; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: o commit da Aula 5; as três regras da Aula 14; o GitHub da Aula 15; a rubrica da Aula 16; o envio recusado da Aula 17. |
| Está registrada no cronograma? | Sim, LOG-A018 no cronograma mestre (ENC-0086, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 24/12/2026 | Primeira versão completa, enviada para validação. Feita no molde das aulas anteriores, por orientação do docente. |
| v0.1 | 24/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
