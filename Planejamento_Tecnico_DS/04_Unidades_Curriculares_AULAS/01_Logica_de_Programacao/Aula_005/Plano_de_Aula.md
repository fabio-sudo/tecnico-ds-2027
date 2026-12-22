# LOG-A005 — Git local: versionando o trabalho; apresentação da SA2

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 22/12/2026 · **Validação:** aprovada pelo docente responsável em 22/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
>
> **Base:**
>
> - Plano de ensino de LOG v0.2, aprovado em 15/12/2026.
> - LOG-SA2, aprovada em 15/12/2026.
> - Aulas 1 a 4 aprovadas (17/12, 18/12, 18/12 e 22/12/2026).
>
> **Recorte definido pelo docente em 22/12/2026:**
>
> - **Terminal primeiro:** os alunos digitam os seis comandos da ementa (PC p. 30) no Terminal. A janela do Git do Visual Studio aparece só no fim, para conferir o histórico.
> - **Treino e depois a SA1:** primeiro um repositório de treino com um exemplo de videogame; depois o projeto `SA1_FechamentoTurno` da Aula 4 (etapa 1 da SA2).
> - **Apresentar a SA2 e montar a tabela:** a apresentação da SA2 e, em dupla, a classificação das leituras da prensa P-07 no papel, sem código. O `if/else` é da Aula 6.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A005 |
| Número da aula | 5 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 08/03/2027 (segunda-feira) no cronograma mestre (ENC-0024). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 18,75 h de 75 h (25 %) |
| Tema | Git local: versionando o trabalho; apresentação da SA2 |
| Situação de aprendizagem | LOG-SA2 — Alerta de condição da prensa P-07. Aula 1 de 4 da SA (Aulas 5 a 8): **apresentação da situação-problema e etapa 1** (pôr a SA1 sob controle de versão). |
| Pré-requisitos | Aula 3: criar, compilar e executar no Visual Studio. Para quem fez a AT06 da Aula 3, também o Terminal e o comando `dotnet`. Aula 4: o projeto `LOG\Aula04\SA1_FechamentoTurno` e a devolutiva da prova. |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | Git para Windows e Terminal do Windows (PowerShell); Bloco de Notas; Visual Studio 2026 Community com o .NET 10 (IDE principal no plano de ensino aprovado). A confirmação dos softwares do laboratório com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **criar um repositório Git local e registrar nele versões do seu trabalho**, usando os comandos `init`, `status`, `add`, `config`, `commit` e `log`, com mensagens que descrevem a mudança e sem as pastas geradas pela compilação;
- **aplicar uma regra de decisão** com duas condições ligadas por "ou" para classificar leituras de sensores nas faixas NORMAL, ATENÇÃO e CRÍTICO, justificando a ordem das perguntas.

Com isso, o aluno deixa o programa da SA1 versionado e entende o desafio da SA2.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB14 | Criar repositórios Git locais e remotos para controle de versionamento | PC p. 30 | Demonstração do placar; AT02 (treino); AT03 (a SA1 com 3 commits); AT04 (o repositório do colega). Hoje só o repositório **local**. O remoto (conhecimento 7, PC p. 30) é da Aula 15 (LOG-A015, plano de ensino). |
| LOG-CB02 | Utilizar tomada de decisão para elaboração do algoritmo | PC p. 29 | A barra de energia (perguntas de sim ou não em ordem); AT05, Partes A, C e D (as faixas da P-07) |
| LOG-CB12 | Manipular os diferentes tipos de dados na elaboração de programas | PC p. 30 | AT05, Parte B: `double` para temperatura e vibração, `string` para a faixa |

### Conhecimentos relacionados (ementa, PC p. 30)

| Item | Conhecimento | Profundidade nesta aula |
|---|---|---|
| 6 | Git - Sistema de controle de versões distribuído | Introduzido: o que é um repositório, um commit e o histórico; local e distribuído |
| 6.1 | Evolução | Introduzido: cópias manuais, sistemas locais, centralizados e distribuídos; a origem do Git em 2005 (Pro Git, cap. 1) |
| 6.2 | Comandos iniciais | Desenvolvido: o ciclo pasta de trabalho → área de preparação → repositório |
| 6.2.1 | Init | Desenvolvido: na pasta do projeto e na pasta da solução |
| 6.2.2 | Add | Desenvolvido: `git add .` e `git add <arquivo>` |
| 6.2.3 | Status | Desenvolvido: ler o vermelho e o verde; `modified`, `untracked`, `working tree clean` |
| 6.2.4 | Config | Desenvolvido: `user.name` e `user.email` **no repositório**, sem `--global`, no laboratório compartilhado |
| 6.2.5 | Commit | Desenvolvido: `git commit -m` com mensagem que descreve a mudança |
| 6.2.6 | Log | Desenvolvido: `git log` e `git log --oneline` |

Além da ementa, a aula usa três recursos de apoio: o `.gitignore` (`dotnet new gitignore`), para tirar `bin`, `obj` e `.vs` do repositório; o `git diff` e o `git log -p -1`, para ver o que mudou (AT04 e AT06).

A AT05 não traz conhecimento novo da ementa. Ela prepara a Aula 6, que trata os operadores relacionais e lógicos e o `if/else` (conhecimentos 1.2.2, 1.3, 3.3.3, 3.4, 3.4.1 e 3.4.2, linha LOG-A006 do plano de ensino).

### Capacidades socioemocionais

**LOG-CS02 — Demonstrar pensamento analítico** (PC p. 30), capacidade socioemocional da SA2.

- Critério gradual LOG-SA2-CR06: "Pensamento analítico: decompõe a regra em condições e justifica a ordem dos testes (rubrica de 4 níveis)."
- **Hoje: primeira observação, sem nível.** Decisão aprovada com a v0.1 em 22/12/2026: o docente anota o que observa nas Partes C e D da AT05. O nível é atribuído na Aula 8 (Critérios, seção 4).

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - Hoje entram o **versionamento**, o **repositório** e a **rastreabilidade**: cada versão tem autor, data e uma mensagem que diz o que mudou.
- **Objetivo da UC** (PC p. 29): "desenvolver algoritmos, por meio de lógica de programação e versionamento, para resolução de problemas".
- **Na indústria:** um programa que roda na linha de produção precisa ter versão conhecida. Quando um indicador sai errado, a equipe precisa saber qual versão estava rodando, o que mudou e quem mudou. Na SA2, o alerta da P-07 decide quando a manutenção é chamada: uma faixa errada pode parar a linha sem necessidade ou deixar passar um problema.

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 29-30 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Situação-problema da SA2 (apresentação) | MSEP p. 116 |
| Exposição dialogada, demonstração, atividade prática, trabalho em grupo | MSEP p. 121 |
| Funções da avaliação (diagnóstica e formativa) | MSEP p. 125 |
| Instrumentos: ficha de observação, lista de verificação, autoavaliação | MSEP p. 127 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação (devolutiva da SA1) | MSEP p. 157-158 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E3 e E4.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+20 | 20 | Devolutiva individual da SA1; recuperação; as atividades de hoje | Feedback individual e coletivo |
| E2 | T+20 a T+45 | 25 | Por que versionar: ponto de salvamento, evolução, origem do Git, palavras, o ciclo da mudança; AT01 | Exposição dialogada; atividade de fixação |
| E3 | T+45 a T+95 | 50 | Os seis comandos; abrir o Terminal; demonstração do placar do futsal; boas mensagens; AT02 | Exposição dialogada com demonstração; atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E4 | T+95 a T+145 | 50 | A pasta da solução; AT03 (a SA1 no Git) com a lista R1 a R6; o Git no Visual Studio; AT04 | Atividade prática individual com mediação; trabalho em grupo (duplas) |
| E5 | T+145 a T+195 | 50 | Apresentação da SA2; decisões como perguntas em ordem; AT05 (25 min de trabalho) | Situação-problema; exposição dialogada; trabalho em grupo (duplas) |
| E6 | T+195 a T+225 | 30 | Correção da AT05 (10); conferência do repositório e histórico no Visual Studio (10); semáforo (5); próxima aula (5) | Feedback coletivo; autoavaliação |

**Conferência do tempo:** 20 + 25 + 50 + 50 + 50 + 30 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- Git (E2 a E4): 125 min;
- SA2 (E5 e a correção da E6): 60 min;
- devolutiva, conferência e fechamento: 40 min.

### E1 — Devolutiva da SA1 (T+0 a T+20, 20 min)

- **Docente:**
    - apresenta os três momentos da aula e as cinco atividades (3 min);
    - entrega a cada aluno a lista de verificação da prova e a autoavaliação com um comentário (um ponto forte e uma coisa para rever) (4 min);
    - comenta os dois erros mais comuns da prova sem expor ninguém (5 min);
    - responde às dúvidas na leitura individual (6 min);
    - entrega a folha `Recuperacao_SA1_Embalagem` a quem tem algum "não atende" (2 min).
- **Alunos:** leem o comentário e comparam com a própria autoavaliação; criam a pasta `LOG\Aula05`; conferem se o projeto `LOG\Aula04\SA1_FechamentoTurno` está no computador.
- **Recursos:** slides 1 a 4; listas e autoavaliações comentadas; `../Aula_004/Avaliacao/Recuperacao_SA1_Embalagem.pdf`.
- **Resultado esperado:** cada aluno sabe o que acertou e o que rever na SA1; quem precisa de recuperação recebe a folha; a pasta está criada.

### E2 — Por que versionar (T+20 a T+45, 25 min)

- **Docente:**
    - parte da pergunta "e se você mudar o programa amanhã?", com os arquivos `final`, `final2`... (2 min);
    - compara o commit com o ponto de salvamento de um jogo (3 min);
    - mostra a evolução do controle de versão (3 min) e a origem do Git, só com os fatos do Pro Git, cap. 1 (3 min);
    - apresenta as palavras do Git (3 min) e o caminho de toda mudança: pasta de trabalho, área de preparação, repositório (3 min);
    - aplica e corrige a AT01 (8 min).
- **Alunos:** dão exemplos de jogos com salvamento; respondem à AT01 e explicam o porquê de cada item.
- **Recursos:** slides 5 a 11; Material Teórico, seções 2 a 5; caderno (AT01).
- **Resultado esperado:** a maioria acerta 8 dos 10 itens da AT01 e explica por que o Git é distribuído.

### E3 — Git no Terminal (T+45 a T+95, 50 min)

- **Docente:**
    - apresenta os seis comandos na ordem de uso (2 min);
    - mostra como abrir o Terminal na pasta do projeto (2 min);
    - **demonstra** no projetor, com o `Demonstracao_PlacarFutsal`, o `git init`, o `.gitignore`, o `git config` com "Docente", o `git status` (vermelho → verde), dois commits e o `git log --oneline`, lendo em voz alta cada resposta (9 min);
    - mostra mensagens ruins e boas (2 min);
    - conduz a AT02 fazendo cada passo junto com a turma (35 min). No passo 6, para a turma no erro proposital da identidade e explica por que, no laboratório, o `git config` é feito sem `--global`.
- **Alunos:** acompanham a demonstração; fazem a AT02 passo a passo, lendo cada resposta do Git; chegam a 3 commits com o próprio nome.
- **Recursos:** slides 12 a 22; `Material_do_Docente/Demonstracao_PlacarFutsal`; `Codigo_Fonte/TreinoGit_FichaJogador`; Guia do Git, seções 1 a 10; Material Teórico, seções 5 a 7.
- **Resultado esperado:** a maioria tem o repositório do treino com 3 commits ("Primeira versão da ficha do jogador", "Mostra a fase atual" e "Ignora as pastas bin e obj") e o próprio nome em `Author`.

### Intervalo (15 min, não letivo)

Sem slide próprio: o slide 22 fica na tela.

### E4 — A SA1 no Git (T+95 a T+145, 50 min)

- **Docente:**
    - mostra que uma solução do Visual Studio tem duas pastas e que o `git init` vai na de fora, a do `.slnx` (3 min);
    - acompanha a AT03, individual (30 min). Confere cada repositório que fica pronto com a lista R1 a R6, usando `git log`, `git status` e `git ls-files` (cerca de 2 min por aluno). Faz uma pergunta para cada item que falta. Indica a AT07 a quem travou e a AT06 a quem terminou antes;
    - mostra no Visual Studio a barra de status e a janela Alterações do Git na solução de um voluntário (2 min);
    - conduz a AT04 em dupla, com 5 min de correção dentro dos 15 (15 min).
- **Alunos:**
    - na AT03, criam o repositório da SA1 na pasta da solução, com o `.gitignore`, e gravam 3 commits: a versão entregue, o nome do autor e as horas efetivas na tela, com o caso 1 dando 7,25 h;
    - na AT04, em dupla, investigam o histórico e o estado do repositório do colega fictício, reescrevem no caderno as duas mensagens ruins e gravam só o `Program.cs`.
- **Recursos:** slides 23 a 30; projeto `LOG\Aula04\SA1_FechamentoTurno` de cada aluno; `Codigo_Fonte/AT04_RepositorioDoColega`; Visual Studio; Guia do Git, seções 11 a 13; lista de verificação do repositório.
- **Resultado esperado:** o repositório da SA1 com 3 commits do aluno, `working tree clean` e sem `bin`, `obj` ou `.vs` (R1 a R6). As duplas acham `asdf` e `mudanças` e deixam o `anotacoes.txt` fora do commit.

### E5 — A SA2 começa (T+145 a T+195, 50 min)

- **Docente:**
    - apresenta a SA2 (15 min): a situação da prensa P-07 e dos operadores que leram errado a tabela impressa; a regra das três faixas, destacando o "ou" e o "maior ou igual", e que os limites são didáticos, não norma técnica; o desafio e os resultados esperados; as quatro aulas da SA e o critério CR05 (pelo menos 4 commits);
    - faz com a turma a barra de energia de um jogo, com perguntas de sim ou não em ordem, e mostra por que a ordem importa (8 min);
    - lê a abertura da AT05 e forma as duplas (2 min);
    - circula durante a AT05 (25 min). Nas leituras-limite pergunta "por quê?" e anota as observações do pensamento analítico, sem nível.
- **Alunos:** discutem por que uma tabela impressa pode ser lida errado; resolvem a barra de energia; em dupla, classificam as 10 leituras, marcam as leituras-limite, escolhem os tipos e escrevem as perguntas em ordem (Partes A a D).
- **Recursos:** slides 31 a 39; caderno (AT05); Material Teórico, seções 10 a 12; LOG-SA2 (seções 9 a 14).
- **Resultado esperado:** as duplas acertam pelo menos 9 das 10 leituras, usam `double` e `string` e começam as perguntas pela faixa CRÍTICO.

### E6 — Fechamento (T+195 a T+225, 30 min)

- **Docente:**
    - corrige a AT05 preenchendo ao vivo a tabela vazia do slide com as respostas das duplas, começando pelas leituras-limite (10 min);
    - conduz a autoconferência do repositório com a lista R1 a R6 (7 min);
    - abre no Visual Studio a janela do histórico no repositório de um voluntário (3 min);
    - aplica o semáforo e recolhe as folhas (5 min);
    - apresenta a Aula 6 e lembra de manter a pasta `LOG\Aula04\SA1_FechamentoTurno` (5 min).
- **Alunos:** explicam as respostas da AT05 e corrigem a própria ficha; conferem o próprio repositório; marcam o semáforo.
- **Recursos:** slides 40 a 43; Terminal; Visual Studio; última página do caderno.
- **Resultado esperado:** fichas da AT05 corrigidas e recolhidas; cada aluno sabe se o repositório atende R1 a R6; semáforos recolhidos para abrir a Aula 6.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 16 seções curtas:

1. retomada;
2. o ponto de salvamento;
3. a evolução do controle de versão e a origem do Git;
4. as palavras do Git e o ciclo da mudança;
5. os seis comandos;
6. o `.gitignore`;
7. boas mensagens e o exemplo resolvido do placar do futsal, com o histórico real;
8. o Git no Visual Studio;
9. erros comuns;
10. a SA2;
11. decisões com a barra de energia;
12. os tipos da SA2;
13. indústria;
14. resumo;
15. palavras novas;
16. verificação.

As telas do Terminal são capturas reais.

**Guia da ferramenta (novo):** `../Ferramentas/Guia_Git.md`, com 16 seções e 12 telas reais do Terminal e 2 do Visual Studio. Seções usadas hoje: 1 a 15.

**Apresentação:** `Apresentacao.pptx`, 43 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides não trazem as respostas da AT05: a tabela de correção é preenchida ao vivo.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Git para Windows; Terminal do Windows (PowerShell); .NET SDK 10 (para o `dotnet new gitignore`); Bloco de Notas. |
| Como criar o projeto | O projeto da demonstração já vem pronto e **sem** repositório: `Material_do_Docente/Demonstracao_PlacarFutsal`. O docente copia a pasta e abre o Terminal nela (Guia do Git, seção 1). |
| Passo a passo | Tutorial do docente, seção 3, E3 ("Demonstração: o placar do futsal"), com as saídas reais de cada comando. |
| Código-fonte completo | `Demonstracao_PlacarFutsal/Program.cs` e a mudança feita no meio da demonstração, reproduzidos abaixo. O exemplo pronto, com 3 commits, está em `Codigo_Fonte/Exemplo_PlacarFutsal` (Material Teórico, seção 7). |
| Explicação do código | O programa guarda os nomes dos times (`string`) e os gols (`int`) e mostra o placar. A mudança soma os gols numa variável nova e mostra o total. O foco não é o código: é ver cada versão entrar no histórico. |
| Resultado esperado | `git log --oneline` com dois commits: "Mostra o total de gols da partida" em cima e "Primeira versão do placar" embaixo. Executado, o programa mostra `Azul 2 x 1 Verde` e `Total de gols: 3`. |
| Exemplos de entrada e saída | Abaixo: os comandos e as respostas reais do Git. |
| Possíveis erros e correção | Guia do Git, seção 15; Material Teórico, seção 9; tutorial do docente, seção 4. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade, com as telas reais do Terminal. |

Código da primeira versão (`Demonstracao_PlacarFutsal/Program.cs`):

```csharp
// Exemplo resolvido: o placar do futsal, versionado com Git
string timeA = "Azul";
string timeB = "Verde";
int golsA = 2;
int golsB = 1;

Console.WriteLine($"{timeA} {golsA} x {golsB} {timeB}");
```

Linhas acrescentadas no fim, antes do segundo commit:

```csharp

int totalGols = golsA + golsB;
Console.WriteLine($"Total de gols: {totalGols}");
```

Comandos e respostas reais (teste de 22/12/2026; o caminho foi encurtado):

```text
> git init
Initialized empty Git repository in .../Demonstracao_PlacarFutsal/.git/
> dotnet new gitignore
O modelo "arquivo de dotnet gitignore" foi criado com êxito.
> git config user.name "Docente"
> git config user.email "docente@example.com"
> git status
On branch master

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        .gitignore
        Demonstracao_PlacarFutsal.csproj
        Program.cs

nothing added to commit but untracked files present (use "git add" to track)
> git add .
> git commit -m "Primeira versão do placar"
[master (root-commit) 8432899] Primeira versão do placar
 3 files changed, 501 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 Demonstracao_PlacarFutsal.csproj
 create mode 100644 Program.cs
> git add .
> git commit -m "Mostra o total de gols da partida"
[master 7d4644d] Mostra o total de gols da partida
 1 file changed, 3 insertions(+)
> git log --oneline
7d4644d Mostra o total de gols da partida
8432899 Primeira versão do placar
```

**Validação técnica.**

- **Gerador e roteiros.** Os projetos e repositórios da aula são gerados por `_fontes/codigo_a005.py`. Eles são: o treino, o exemplo resolvido, o repositório do colega da AT04, a demonstração e a solução do treino no gabarito.
    - O comando `python codigo_a005.py testar` repetiu, em 22/12/2026, com o **Git 2.51.2.windows.1** e o **.NET SDK 10.0.100**, seis roteiros completos, comando por comando: AT02 com AT06, AT03 com a SA1, o problema sem `.gitignore`, AT04, o exemplo do placar e a demonstração.
    - Todos os comandos terminaram sem erro, exceto o único previsto: o commit sem identidade da AT02, que o Git recusa com código 128.
    - As saídas reais estão no Gabarito e neste plano.
    - Para não gravar a identidade do computador, todos os testes rodaram com uma configuração global vazia.
- **Execuções.** O `dotnet run` de cada roteiro mostrou as saídas do material:
    - a ficha do jogador;
    - o fechamento do turno com `Horas efetivas: 7,25 h` no caso 1;
    - a campanha com `Aproveitamento: 60,6 %`;
    - o placar com o total de gols e o tempo de jogo.
- **Correções testadas.** `git rm -r --cached .` para tirar `bin`, `obj` e `.vs` do repositório (26 arquivos), `git log -p -1`, `git diff` e `git ls-files`.
- **Telas.**
    - As 13 telas do Terminal foram capturadas em 22/12/2026 numa execução real, com a aluna fictícia.
    - As 2 do Visual Studio são do Visual Studio 2026 Enterprise, com a solução da SA1 depois dos 3 commits.
    - A janela do histórico do Visual Studio (**Exibir todas as confirmações**) **não** foi capturada: só o menu que a abre.

**Pendente (PEN-05):** conferir no laboratório:

- a edição Community do Visual Studio;
- o nome do ramo (`master` ou `main`);
- o idioma das mensagens do Git;
- o editor padrão do commit sem `-m`;
- o item **Abrir no Terminal** do Explorador;
- se há identidade global do Git nos computadores.

## F. Atividades

`Atividades/Atividades_Aula_005.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação: cópias, servidor ou Git? (papel) | 8 min |
| AT02 | Prática guiada: o treino de Git com a ficha do jogador (Terminal, junto com o docente) | 35 min |
| AT03 | Individual: a SA1 sob controle de versão (Terminal e Visual Studio); etapa 1 da SA2 | 30 min |
| AT04 | Dupla: o repositório do colega (Terminal) | 15 min, com 5 de correção |
| AT05 | **Desafio profissional da SA2:** a tabela das faixas da P-07 (dupla, papel) | 35 min (25 na E5 e 10 de correção na E6) |
| AT06 | Complementar, para quem terminar a AT03 antes: o que mudou? (`git diff`) | 10 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT03 com as telas esperadas | 30 min, no lugar do enunciado da AT03 |

Anexos:

- a pasta `Codigo_Fonte/` (`TreinoGit_FichaJogador` sem repositório, `Exemplo_PlacarFutsal` com 3 commits, `AT04_RepositorioDoColega` com 4 commits e trabalho pendente);
- a página do semáforo no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_005.md`. Toda a avaliação de hoje é **formativa**: o resultado da SA2 é registrado na Aula 8.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Repositório da SA1 (LOG-CB14), preparação do LOG-SA2-CR05 | Formativa | Lista de verificação R1 a R6 (MSEP p. 129-133), conferida no Terminal do aluno | `git log`, `git status` e `git ls-files` do repositório `LOG\Aula04\SA1_FechamentoTurno` |
| Tabela das faixas (LOG-CB02, CB12) | Formativa | Conferência da AT05 com o gabarito; correção coletiva | Ficha da AT05 da dupla |
| Pensamento analítico (LOG-CS02), LOG-SA2-CR06 | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127), anotações por dupla | Partes C e D da AT05 |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Última página do caderno |
| AT01, AT02, AT04 e AT06 | Formativa por observação | Contagem no roteiro do docente | Respostas e repositórios |
| Devolutiva da SA1 | Feedback e recuperação (MSEP p. 157-158) | Lista da prova e autoavaliação comentadas; `Recuperacao_SA1_Embalagem` | Folhas entregues |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 e aprovadas com ela em 22/12/2026

1. **`git config` sem `--global`**, em cada repositório, porque o computador do laboratório é compartilhado. O `--global` aparece só como opção para o computador de casa.
2. **LOG-CS02 sem nível na Aula 5:** só anotações das Partes C e D da AT05. O nível é atribuído na Aula 8.
3. **Casos de dúvida da lista R1 a R6** (Critérios, seção 2):
    - mensagens diferentes das sugeridas atendem se descrevem a mudança;
    - mais de 3 commits atendem;
    - uso de `--global` atende R2, mas é desfeito no fim da aula;
    - repositório na pasta do projeto, e não na da solução, não atende R1.
4. **Os commits são feitos no Terminal.** O Visual Studio só confere o histórico, nesta UC.
5. **A AT05 é no papel, sem código.** As faixas viram `if/else` na Aula 6.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**. Traz a sequência didática, a preparação (inclusive a conferência do laboratório), o passo a passo de cada atividade com as telas reais e a demonstração com as saídas do Git. Também traz a conferência R1 a R6, os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_005.md` — respostas de todas as atividades, com as saídas reais do Git, as correções testadas (`bin`/`obj` no commit, `git init` na pasta errada) e a variante sem o projeto da SA1.
- `Gabaritos/Codigo/TreinoGit_FichaJogador_concluido` — o repositório do treino como deve ficar no fim da AT02.
- `Demonstracao_PlacarFutsal` — o projeto da demonstração da E3, sem repositório.
- `img/tutorial_at04_repositorio_colega.png` — a tela esperada da AT04, usada só no tutorial.
- `../Avaliacao/` — critérios e instrumentos da aula (lista R1 a R6, observação do pensamento analítico, registro).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. Capacidades LOG-CB14 e LOG-CB12 (PC p. 30) e LOG-CB02 (PC p. 29); socioemocional LOG-CS02 (PC p. 30); conhecimentos 6, 6.1, 6.2 e 6.2.1 a 6.2.6 (PC p. 30), os da linha LOG-A005 do plano de ensino aprovado. |
| Está fundamentada na MSEP? | Sim. Plano de aula (p. 143), situação-problema (p. 116), estratégias (p. 121), avaliação (p. 125, 127, 129-133), mediação (p. 152), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 30). O `.gitignore`, o `git diff` e o `git log -p` estão marcados como recursos de apoio, fora da ementa. |
| O tempo das atividades é realista? | Em princípio sim: a AT02 é feita junto com o docente, e cada aluno é conferido em cerca de 2 min na AT03. Risco: se a turma travar na AT02, a AT03 avança menos. A AT07 e a conferência no início da Aula 6 cobrem isso. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com o exemplo resolvido e as telas reais, e o novo `Guia_Git.md`. |
| Existem exemplos práticos? | Sim: o placar do futsal (esporte), na demonstração e no exemplo pronto; a ficha do jogador e a barra de energia (videogame). Todos executados, com as saídas reais. |
| Existem atividades contextualizadas? | Sim: a ficha do jogador e a campanha do time (videogame e esporte); a SA1 e a prensa P-07 da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: comandos e programas executados com o Git 2.51.2 e o .NET SDK 10.0.100 em 22/12/2026 (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a lista R1 a R6, ligada ao LOG-SA2-CR05, e a observação do LOG-SA2-CR06 (seção G). |
| Existem instrumentos de avaliação? | Sim: lista de verificação do repositório, conferência da AT05, ficha de observação, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas do Pro Git, da documentação do Git e do Microsoft Learn conferidas em 22/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: seis comandos e um arquivo de configuração; cada passo feito junto na primeira vez; exemplos de jogo e esporte; apoio com roteiro (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: o repositório é o do programa da SA1 da Aula 4; a melhoria das horas efetivas usa a regra 3 da SA1; a devolutiva fecha a avaliação da Aula 4. O Terminal foi visto na AT06 da Aula 3. |
| Está registrada no cronograma? | Sim, LOG-A005 no cronograma mestre (ENC-0024, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| — | 22/12/2026 | Recorte definido pelo docente: Terminal primeiro; treino e depois a SA1; apresentação da SA2 com a tabela das faixas no papel. |
| v0.1 | 22/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 22/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
