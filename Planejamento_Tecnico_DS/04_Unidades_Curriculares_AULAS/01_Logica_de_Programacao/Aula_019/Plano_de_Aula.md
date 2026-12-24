# LOG-A019 — Conflitos: provocar, entender e resolver

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 24/12/2026 · **Validação:** aprovada pelo docente responsável em 24/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
>
> **Base:**
>
> - Plano de ensino de LOG v0.2, aprovado em 15/12/2026.
> - LOG-SA4, aprovada em 15/12/2026.
> - Aulas 1 a 18 aprovadas (de 17/12 a 24/12/2026).
>
> **Formato:** o mesmo molde das aulas anteriores, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a turma provoca o primeiro conflito num **plano de jogo**, num arquivo de texto, antes de ver um no programa;
> - os três pedidos da empresa vêm **prontos**: a aula é sobre juntar, e não sobre inventar código;
> - cada pessoa resolve o conflito do trio na sua *branch*, para todos praticarem e todos terem evidência;
> - as telas do guia são **reais**, de um repositório privado de teste e do Visual Studio 2026.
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
| Código da aula | LOG-A019 |
| Número da aula | 19 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 14/06/2027 (segunda-feira) no cronograma mestre (ENC-0091). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 71,25 h de 75 h (95 %) |
| Tema | Conflitos: provocar, entender e resolver |
| Situação de aprendizagem | LOG-SA4 — A semana perdida da equipe de manutenção. **Aula 3 de 4 da SA** (Aulas 17 a 20): a equipe enfrenta o caso que a solução da empresa ainda deixa em aberto. |
| Pré-requisitos | Aula 7: decisão encadeada. Aula 14: métodos. Aula 17: o caso e o Quadro de análise. Aula 18: *branch*, *pull request* e o repositório do trio, com as três melhorias na `main`. |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | Terminal do Windows, com o Git para Windows; Visual Studio 2026 Community com o .NET 10; Bloco de Notas; GitHub, no navegador, com a conta da Aula 15; as cartas, um jogo por trio; a Lista da Mesclagem e o caderno, impressos. **Precisa de internet** na E1, da E4 à E5 e no fim da E7, com acesso a `github.com` (confirmar com a TI, PEN-05). O uso das contas pessoais depende da coordenação (PEN-10). Há um plano para a aula sem internet. |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **explicar** por que um conflito acontece e por que o Git não decide sozinho;
- **ler** as três marcas e dizer de quem é cada lado;
- **resolver** um conflito sem perder nenhuma das duas mudanças certas;
- **conferir** a resolução no Visual Studio: compilar, ler os avisos e executar os casos de teste;
- **reconhecer** quando a decisão é de outra pessoa, e desistir da junção sem perder nada;
- **começar** o parecer técnico do trio, com fatos.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB14 | Criar repositórios Git locais e remotos para controle de versionamento | PC p. 30 | O conflito no repositório local (AT01) e no repositório remoto do trio (AT03 e AT04); o commit de mesclagem |
| LOG-CB13 | Utilizar o ambiente integrado de desenvolvimento (IDE) | PC p. 30 | Achar as marcas, compilar, ler erros e avisos e executar os casos de teste no Visual Studio (AT04 e AT06) |

São as duas capacidades básicas da linha LOG-A019 do plano de ensino aprovado. São retomadas, sem conteúdo novo: LOG-CB11 (PC p. 30), na revisão curta da AT03, e LOG-CB09 (PC p. 29), no rascunho do parecer.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 7.3 | Resolução de conflitos | PC p. 30 | **Desenvolvido:** provocar, ler, decidir, resolver, testar, gravar e desistir |

São retomados: 7.2 Pull Requests (PC p. 30) e 3.4 Condicionais (PC p. 29), no método `Classificar`.

**Fora do recorte de hoje:** `git rebase`, `git stash`, `git cherry-pick`, regras de proteção da *branch* e o Editor de Mesclagem do Visual Studio, que o Guia do Git mostra só para conhecer (seção 43).

### Capacidades socioemocionais

**LOG-CS03 — Demonstrar inteligência emocional** (PC p. 30), capacidade socioemocional da SA4.

- Critério gradual LOG-SA4-CR05: "Inteligência emocional: dá e recebe feedback de revisão com respeito e trata o conflito sem atribuir culpa (rubrica de 4 níveis)."
- **Hoje: terceira observação, sem nível.** A pergunta "quem errou?" tem resposta: ninguém. A frase do dia: "conflito não é erro: é uma pergunta do Git". O nível é registrado no fim da SA4.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Relações Socioprofissionais | Conversar sobre um conflito sem procurar culpado; aceitar que entre a solução de outra pessoa |
| Leitura e Comunicação | Ler o que cada lado queria antes de mudar; escrever um parecer com fatos |
| Cidadania e Ética | Não apagar o trabalho do colega sem avisar; não afirmar o que não dá para provar |
| Raciocínio Lógico e Análise de Dados | Prever quais pedidos se encontram; prever a palavra de cada temperatura antes de executar |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| A palavra `CONFLICT` na tela | Ansiedade | Avisar antes que o conflito é o objetivo; `git merge --abort` como saída segura |
| Muitos passos entre três programas | Memória de trabalho, atenção | AT07, com um passo por vez e a resposta esperada ao lado; a Lista da Mesclagem na mesa |
| Marcas parecidas: `<<<<<<<` e `>>>>>>>` | Dislexia, baixa visão | Marcar as três com caneta colorida, no papel; Ctrl + F para achar; letra maior no Visual Studio |
| Avisos sublinhados em verde e vermelho | Daltonismo | Ler a **Lista de Erros**, em texto, e não só as cores |
| AT05: escrever o rascunho | Dificuldade com a escrita | O aluno dita e um colega digita; começo de frase pronto no arquivo; entrega de 4 linhas, com os mesmos fatos |
| AT02: cartas na mesa | Mobilidade reduzida | As cartas vão até a mesa do aluno, e ninguém se desloca |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Duas mudanças certas entram no programa sem que uma apague a outra: é a **integridade** do código.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - O commit de mesclagem guarda quem decidiu, quando e o que ficou.
- **Objetivo da UC** (PC p. 29): "desenvolver algoritmos, por meio de lógica de programação e versionamento, para resolução de problemas".
- **Na indústria:** duas áreas pedem mudanças na mesma máquina, e alguém precisa ler as duas juntas (Material Teórico, seção 14).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimento e ambiente | PC p. 30 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Estudo de caso: a turma testa o limite da solução discutida na Aula 17 | MSEP p. 116-117 |
| Demonstração, atividade prática, trabalho em grupo | MSEP p. 121 |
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
| E1 | T+0 a T+15 | 15 | A frase com mais vermelhos (4); a pergunta que ficou (4); os três computadores iguais (7) | Exposição dialogada; feedback |
| E2 | T+15 a T+60 | 45 | O que é um conflito (6); como fazer (3); AT01 (32); conversa (4) | Demonstração; atividade prática |
| E3 | T+60 a T+80 | 20 | Os três montes (2); AT02 (16); conversa (2) | Trabalho em grupo |
| E4 | T+80 a T+115 | 35 | Os três pedidos (4); AT03 (29); quem errou? (2) | Atividade prática; trabalho em grupo |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+115 a T+165 | 50 | Demonstração da cantina (9); AT04 (38); conversa (3) | Demonstração; **atividade prática** |
| E6 | T+165 a T+175 | 10 | O que dizer (3); como ter menos conflitos (4); a semana perdida (3) | Discussão |
| E7 | T+175 a T+210 | 35 | O combinado (2); AT05 (32); conferência no site (1) | Atividade prática |
| E8 | T+210 a T+225 | 15 | Três ideias (4); confira a sua resolução (4); semáforo (4); próxima aula (3) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 15 + 45 + 20 + 35 + 50 + 10 + 35 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- entender o conflito (E2 e E3): 65 min;
- o conflito do trio (E4 a E6): 95 min;
- o rascunho do parecer (E7): 35 min;
- abertura e fechamento (E1 e E8): 30 min.

### E1 — A pergunta que ficou (T+0 a T+15, 15 min)

- **Docente:**
    - retoma a frase com mais vermelhos no semáforo da Aula 18 (4 min);
    - volta à pergunta: "e se duas pessoas mudarem a mesma linha?", e colhe palpites (4 min);
    - conduz a conferência dos três computadores (7 min).
- **Alunos:** respondem; fazem `git switch main` e `git pull`; executam o Monitor do Trio; copiam os arquivos de hoje.
- **Recursos:** slides 1 a 5; o repositório do trio; `Codigo_Fonte` compactado.
- **Resultado esperado:** a mesma `main`, com as três melhorias, nos três computadores de cada trio.

### E2 — Duas ideias para a mesma falta (T+15 a T+60, 45 min)

- **Docente:** apresenta o conflito com o plano de jogo (6 min) e abre a atividade (3 min); acompanha a **AT01**: Parte A (12 min), Parte B (12 min) e Parte C (8 min); lê as três marcas com a turma no meio da Parte A; fecha com "e se o Git escolhesse sozinho?" (4 min).
- **Alunos:** fazem o papel de duas pessoas, provocam o conflito, resolvem e gravam; depois, desistem de outro.
- **Recursos:** slides 6 a 14; `Codigo_Fonte/AT01_DuasIdeias`; `Atividades/Lista_da_Mesclagem.pdf`; caderno (AT01); Material Teórico, seções 2 a 5 e 10; Guia do Git, seções 41, 42 e 45.
- **Resultado esperado:** a maioria diz de quem é cada lado e grava o arquivo com as duas ideias, sem marcas.

### E3 — Quem fica? (T+60 a T+80, 20 min)

- **Docente:** apresenta os três montes (2 min); acompanha a **AT02** (16 min); fecha com "qual carta vocês não puderam resolver?" (2 min).
- **Alunos:** leem seis conflitos, separam em montes e escrevem como fica cada linha.
- **Recursos:** slides 15 a 18; `Atividades/Cartas_Quem_Fica.pdf`; caderno (AT02); Material Teórico, seção 8.
- **Resultado esperado:** o trio dá um motivo para cada decisão e reconhece que a carta 2 não é decisão dele.

### E4 — Três pedidos, e um conflito marcado (T+80 a T+115, 35 min)

- **Docente:** apresenta os três pedidos (4 min); acompanha a **AT03** (29 min): ler e prever, atender, revisar, juntar o 1 e o 3; fecha com "quem errou?" (2 min).
- **Alunos:** preveem o encontro; cada um atende a um pedido na sua *branch* e abre o *pull request*; juntam dois e veem o terceiro em conflito.
- **Recursos:** slides 19 a 25; `Codigo_Fonte/Pedidos`; caderno (AT03); Guia do Git, seções 30, 32 a 34, 37 e 44.
- **Resultado esperado:** um *pull request* em conflito por trio, e a turma sabendo que os dois pedidos estavam certos.

### Intervalo (15 min, não letivo)

O slide 26 fica na tela.

### E5 — Resolver o conflito do trio (T+115 a T+165, 50 min)

- **Docente:** **demonstra** a resolução com a cantina do time, no Visual Studio (9 min); acompanha a **AT04**: Parte A (8 min), Parte B (14 min), Parte C (6 min) e Parte D (10 min); conversa rápida (3 min). Quem termina antes faz a AT06.
- **Alunos:** abrem o conflito nos três computadores; preveem os cinco casos com a tabela do README; resolvem, compilam, testam e gravam; comparam as três soluções e juntam uma.
- **Recursos:** slides 27 a 39; `Material_do_Docente/Demonstracao_Cantina_do_Time`; caderno (AT04, AT06 e AT07); Lista da Mesclagem; Material Teórico, seções 6 a 9; Guia do Git, seções 41 a 44.
- **Resultado esperado:** `OK`, `OBSERVAR` e `ALERTA` nos três computadores, e um commit de mesclagem de cada pessoa na nuvem.

### E6 — A conversa e a prevenção (T+165 a T+175, 10 min)

- **Docente:** troca, com a turma, três frases que acusam por três que perguntam (3 min); colhe ideias para ter menos conflitos (4 min); compara com a semana perdida (3 min).
- **Alunos:** reescrevem as frases; dão ideias.
- **Recursos:** slides 40 a 42; Material Teórico, seções 12 e 13.
- **Resultado esperado:** a turma diz pelo menos duas maneiras de ter menos conflitos.

### E7 — O rascunho do parecer (T+175 a T+210, 35 min)

- **Docente:** explica o que fica pronto hoje e o que é da Aula 20 (2 min); acompanha a **AT05** (32 min), com atenção às frases sem fato; confere as *branches* no site (1 min).
- **Alunos:** dividem as três partes; cada um escreve de 6 a 10 linhas no seu arquivo e envia numa *branch*.
- **Recursos:** slides 43 a 46; `Codigo_Fonte/parecer`; Quadro de análise e texto do caso, da Aula 17; caderno (AT05).
- **Resultado esperado:** três *branches* `parecer-1`, `parecer-2` e `parecer-3` por trio, cada uma com uma parte do texto.

### E8 — Fechamento (T+210 a T+225, 15 min)

- **Docente:** retoma as três ideias (4 min); conduz a conferência da resolução (4 min) e o semáforo (4 min); apresenta a Aula 20 (3 min). Recolhe a última folha do caderno.
- **Alunos:** conferem os cinco itens da sua resolução, marcam o semáforo e escrevem o que ajudou a decidir.
- **Recursos:** slides 47 a 50; caderno (última folha).
- **Resultado esperado:** o docente tem as folhas e os commits para registrar o LOG-SA4-CR02.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 16 seções curtas:

1. a pergunta que ficou;
2. duas ideias para a mesma falta;
3. quando acontece;
4. as três marcas;
5. os quatro passos;
6. um conflito do começo ao fim;
7. o commit que tem dois pais;
8. como decidir;
9. três armadilhas;
10. quero desistir;
11. no computador ou no site;
12. a conversa;
13. como ter menos conflitos;
14. indústria;
15. resumo e palavras novas;
16. verificação.

**Guia da ferramenta (seções novas, acrescentadas sem mudar as anteriores):** `../Ferramentas/Guia_Git.md`, seções 41 a 46, com telas reais: as marcas, os quatro passos, o conflito no Visual Studio e no site, como desistir e a tradução das mensagens.

**Apresentação:** `Apresentacao.pptx`, 50 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- As telas de resolução usam a cantina do time: os slides **não** mostram a solução do Monitor do Trio nem os montes da AT02.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Terminal, Visual Studio e navegador, no computador do projetor, com a conta do GitHub do docente. Precisa de internet. |
| Como criar o projeto | O docente prepara **antes** o conflito no repositório privado `cantina-do-time`, da Aula 18: duas *branches* e dois *pull requests*, com só o primeiro juntado (Guia do Docente, seção 2). |
| Passo a passo | Guia do Docente, seção 3, E5. Os textos para colar estão em `Roteiro_da_Demonstracao.txt`. |
| Código-fonte completo | Abaixo: o programa em conflito e a versão resolvida (`Gabaritos/Codigo/Cantina_resolvida`). |
| Explicação do código | O programa mostra o pedido de açaí. Um pedido quer mostrar o tamanho do copo, e o outro, a granola. As duas informações cabem na mesma linha. |
| Resultado esperado | O *pull request* sai de `This branch has conflicts` para `No conflicts with base branch`. |
| Exemplos de entrada e saída | Abaixo. |
| Possíveis erros e correção | `Already up to date` no `git merge main`: faltou o `git pull` na `main`. Mais casos no Guia do Docente, seção 4. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

O programa em conflito:

```text
// Cantina do time: o pedido de açaí depois do treino.

const double PrecoDoAcai = 8.40;

int copos = 3;

Console.WriteLine("CANTINA DO TIME");
<<<<<<< HEAD
Console.WriteLine($"Copos de açaí com granola: {copos}");
=======
Console.WriteLine($"Copos de açaí de 300 ml: {copos}");
>>>>>>> main
double total = PrecoDoAcai * copos;
Console.WriteLine($"Total: R$ {total:F2}");
```

A versão resolvida:

```csharp
// Cantina do time: o pedido de açaí depois do treino.

const double PrecoDoAcai = 8.40;

int copos = 3;

Console.WriteLine("CANTINA DO TIME");
Console.WriteLine($"Copos de açaí de 300 ml com granola: {copos}");
double total = PrecoDoAcai * copos;
Console.WriteLine($"Total: R$ {total:F2}");
```

A tela: `CANTINA DO TIME`, `Copos de açaí de 300 ml com granola: 3`, `Total: R$ 25,20`.

O caminho no Terminal, com as respostas reais:

```text
> git merge main
Auto-merging Cantina/Program.cs
CONFLICT (content): Merge conflict in Cantina/Program.cs
Automatic merge failed; fix conflicts and then commit the result.
> git add .
> git commit -m "Junta a main: tamanho e granola"
[copo-com-granola 1317485] Junta a main: tamanho e granola
> git push
   dc29644..1317485  copo-com-granola -> copo-com-granola
```

**Validação técnica (24/12/2026):**

- 19 programas foram compilados e executados com o .NET SDK 10.0.100: o ponto de partida, cada pedido, a solução, a cantina, a AT06 e **quatro resoluções erradas**, para saber o que cada uma mostra na tela. Um programa não compila de propósito (AT06).
- Os pedidos foram juntados em **42 ordens**, a partir de três pontos de partida e também com o quarto pedido. O conflito aparece só quando os pedidos 1 e 2 se encontram, sempre no mesmo lugar, e a solução é sempre a mesma.
- A AT03 e a AT04 foram executadas com três cópias do repositório, uma por pessoa, com as três resoluções e a junção.
- O caminho no site foi feito num repositório **privado** de teste no GitHub, com cinco *pull requests* e dois conflitos resolvidos.
- Os seis conflitos das cartas foram gerados pelo Git, e não digitados.
- O plano sem internet foi executado do começo ao fim.
- As mensagens do Guia do Git, seção 46, foram provocadas uma a uma.

**Não testado:**

- **Approve** com uma segunda conta (o mesmo limite da Aula 18);
- resolver um conflito só pelo Editor de Mesclagem do Visual Studio. A tela foi aberta e fotografada, e nenhuma atividade depende dela;
- o GitHub na rede da escola.

**Pendente (PEN-05):** conferir no laboratório, **antes da aula**, o acesso a `github.com` e o editor que o Git abre quando falta o `-m`. **Na véspera**, preparar o conflito da cantina: as telas do site mudam.

## F. Atividades

`Atividades/Atividades_Aula_019.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação: duas ideias para a mesma falta (individual, Terminal e Bloco de Notas) | 32 min |
| AT02 | Em equipe: quem fica? (trio, com as cartas) | 16 min |
| AT03 | Prática guiada: três pedidos, e um conflito marcado (trio, cada um no seu computador) | 29 min |
| AT04 | **Desafio profissional da SA4:** resolver o conflito do trio (individual e, depois, em trio) | 38 min |
| AT05 | Produção escrita: o rascunho do parecer técnico (individual, no repositório do trio) | 32 min |
| AT06 | Complementar, para quem terminar a AT04 antes: o conflito que o Git não vê | 20 min |
| AT07 | Apoio, para alunos com dificuldade: a AT04 em passos menores | O mesmo da AT04 |

Anexos:

- a pasta `Codigo_Fonte/` (o plano de jogo, os três pedidos, o começo do parecer e o texto da AT06);
- `Atividades/Cartas_Quem_Fica.pdf`, com 6 conflitos (2 páginas);
- `Atividades/Lista_da_Mesclagem.pdf`, 1 página, fica na mesa;
- a última folha do caderno: "Confira a sua resolução" e o semáforo.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_019.md`. A avaliação é **formativa**, como está na linha LOG-A019 do plano de ensino. As evidências são o **commit de mesclagem** e o **rascunho do parecer**.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Resolução do conflito (LOG-CB14 e CB13), **LOG-SA4-CR02** | Dicotômico, **registrado hoje** | Lista M1 a M5 (MSEP p. 129-133) | O commit de mesclagem de cada pessoa e os cinco casos de teste |
| *Pull request* (LOG-CB14), **LOG-SA4-CR01** | Dicotômico, nova oportunidade | Lista P1 a P5, da Aula 18 | O *pull request* da AT03 |
| Inteligência emocional (LOG-CS03), **LOG-SA4-CR05** | Gradual, **terceira observação, sem nível** | Ficha de observação (MSEP p. 127) | A conversa das AT03 e AT04 |
| Rascunho do parecer | Formativa. O LOG-SA4-CR03 só é registrado na Aula 20 | Pergunta do docente em cada parte | As três *branches* do parecer |
| Percepção do aluno | Autoavaliação, sem nota | "Confira a sua resolução" e semáforo (MSEP p. 129) | Última folha do caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 24/12/2026)

1. **O primeiro conflito é num arquivo de texto.** Uma linha, duas ideias do time, nenhuma chave nem ponto e vírgula para distrair.
2. **O conflito é preparado, e não sorteado.** Os pedidos 1 e 2 mexem no mesmo lugar do método `Classificar`, como pede a LOG-SA4, seção 17.
3. **Os dois lados estão certos.** Ninguém resolve apagando um deles, e a pergunta "quem errou?" tem resposta.
4. **O README do pedido 3 é a especificação.** A turma sabe o que a fábrica espera antes de resolver, e os casos de teste saem dali.
5. **Os três resolvem o mesmo conflito**, cada um na sua *branch*. Assim o LOG-SA4-CR02 tem evidência individual. Só a resolução da pessoa 2 entra na `main`.
6. **Ninguém envia antes de os três verem o conflito.** Nos testes, quem chegou depois recebeu tudo já resolvido.
7. **A palavra nova é `OBSERVAR`**, e não `ATENÇÃO`, porque `ATENÇÃO` já tem outro limite na SA2.
8. **Resolver no computador, e não no site**, porque o site não executa o programa.
9. **O Editor de Mesclagem fica só no guia.** Editar o texto ensina o que as marcas são e funciona em qualquer ferramenta.
10. **O parecer começa hoje, sem *pull request*.** Três partes, três arquivos, três *branches*. A comparação dos serviços, a recomendação, a revisão e o acordo ficam para a Aula 20.
11. **O LOG-SA4-CR02 é registrado hoje.** Quem não atingir refaz na Aula 20, com o conflito da cantina.
12. **Grupo de quatro:** há um quarto pedido pronto em `Material_do_Docente/Grupo_de_Quatro`.
13. **O Guia do Git ganhou as seções 41 a 46.** As seções das aulas já aprovadas não mudaram.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a preparação, com o conflito da demonstração;
    - o passo a passo de cada atividade, com as perguntas para fazer à turma;
    - os erros que vão aparecer e como ajudar sem dar a resposta;
    - o que fazer se o conflito não aparecer, a aula sem internet e o registro.
- `Gabaritos/Gabarito_Aula_019.md` — respostas de todas as atividades, com as saídas reais, as resoluções erradas e um exemplo de cada parte do parecer.
- `Gabaritos/Codigo/` — o Monitor do Trio e a cantina resolvidos, e a AT06.
- `Demonstracao_Cantina_do_Time/` — o programa e os textos da demonstração.
- `Ponto_de_Partida/` — o Monitor do Trio com as três melhorias da Aula 18, para o trio que precisar.
- `Grupo_de_Quatro/` — o pedido 4, só para grupo de quatro pessoas.
- `../Avaliacao/` — critérios e instrumentos da aula (lista M1 a M5, observação, registro).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e o conhecimento da linha LOG-A019 do plano de ensino aprovado: LOG-CB14 e CB13; socioemocional LOG-CS03; 7.3 (PC p. 30). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Estratégias (p. 121), estudo de caso (p. 116-117), avaliação (p. 125, 127, 129-133), plano de aula (p. 143), mediação (p. 152), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 30). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: a Parte B da AT04 e o texto da AT05. O Guia do Docente diz o que encurtar em cada caso. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com um conflito resolvido do começo ao fim (a cantina) e seis seções novas no Guia do Git. |
| Existem exemplos práticos? | Sim: o plano de jogo, a cantina do time e os seis conflitos das cartas. |
| Existem atividades contextualizadas? | Sim: a final de domingo e os três pedidos da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 24/12/2026. Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: LOG-SA4-CR02, com a lista M1 a M5; nova oportunidade do CR01; terceira observação do CR05. |
| Existem instrumentos de avaliação? | Sim: lista de verificação, ficha de observação, autoavaliação e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 24/12/2026. Livro do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: o conflito vem num arquivo de texto antes do código; a decisão é treinada com cartas; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: a decisão encadeada da Aula 7; o Quadro da Aula 17; o repositório e os *pull requests* da Aula 18. |
| Está registrada no cronograma? | Sim, LOG-A019 no cronograma mestre (ENC-0091, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 24/12/2026 | Primeira versão completa, enviada para validação. Feita no molde das aulas anteriores, por orientação do docente. |
| v0.1 | 24/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
