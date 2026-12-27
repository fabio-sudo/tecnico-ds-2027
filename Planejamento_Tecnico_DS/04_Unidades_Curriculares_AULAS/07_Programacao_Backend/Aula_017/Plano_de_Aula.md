# BE-A017 — Framework na prática: o primeiro projeto ASP.NET Core

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 27/12/2026 · **Validação:** aprovada pelo docente responsável em 27/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA3, aprovada em 24/12/2026.
> - BE-A001 a BE-A016 v0.1, aprovadas entre 25 e 27/12/2026.
> - Uma autorização do docente em 27/12/2026: baixar o pacote **Humanizer** em português, para testar a instalação de verdade.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula tem **duas frases**, uma para cada metade: "o framework cuida do pedido; você cuida da resposta" e "cria, roda, instala";
> - a turma descobre com **cartões** o que o *framework* já faz, antes do computador;
> - depois cria o servidor **junto** com o docente, com o site de um time de futsal;
> - termina com cada pessoa fazendo um projeto **sozinha**, com tema livre.
>
> Empresa, pessoas, times e placares das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A017 |
| Número da aula | 17 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 2º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 16/08/2027 (segunda-feira) no cronograma mestre (ENC-0111). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). No mesmo cronograma, a Aula 18 é em 18/08/2027. |
| Modalidade | Presencial. A devolutiva da atividade não presencial BE-NP2a é feita no começo da aula. |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 63,75 h das 195 h presenciais da UC |
| Tema | O primeiro projeto ASP.NET Core: criar, rodar e instalar um pacote |
| Situação de aprendizagem | BE-SA3 — Qual framework a Horizonte deve adotar? **Aula 5 de 6 da SA** (Aula 17 da UC). |
| Pré-requisitos | Pedido, resposta e códigos HTTP (Aulas 13 a 16); classe, `List` e expressão lambda (Aulas 2 a 10); JSON (Aula 11); Git (Aula 1); um pacote do NuGet (Aula 13 de Lógica). |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10 e a parte de web; Terminal; navegador; Insomnia, sem conta; Git; kit de cartões e caderno impressos. **Precisa de internet** para as fontes da AT01 e para o pacote da AT05. Há um plano B sem internet. A confirmação dos softwares com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **explicar** o que é um *framework* e separar o que ele faz do que é trabalho de quem programa;
- **conferir** o ambiente antes de começar;
- **criar** e **ligar** um projeto ASP.NET Core e dizer o que faz cada uma das quatro linhas;
- **escrever** endereços que devolvem um texto e uma lista em JSON;
- **escolher**, **instalar** e **usar** um pacote, e achar onde o projeto anota isso;
- **dizer** a diferença entre biblioteca e *framework* com o próprio código;
- **fazer** tudo isso num projeto novo, sem ajuda;
- **comparar** três *frameworks* com os mesmos critérios e dar um voto provisório.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT05 | Preparar o ambiente necessário ao desenvolvimento back-end para a plataforma web | PC p. 48 | Conferir, criar e ligar (AT03), instalar o pacote (AT05) e fazer sozinho (AT06) |
| BE-CT08 | Definir os *frameworks* a serem utilizados no desenvolvimento da aplicação web | PC p. 48 | Comparar três *frameworks* (AT01) e reconhecer o que um deles entrega pronto (AT02 e AT04) |

São as capacidades da linha BE-A017 do plano de ensino aprovado.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 7 e 7.1 | *Frameworks*: definição | PC p. 50 | Desenvolvidos: base pronta; quem chama quem |
| 7.3 | Instalação e configuração | PC p. 50 | Desenvolvido: o ASP.NET Core vem com o .NET SDK; a configuração fica no mínimo |
| 7.4 | Criação de projetos utilizando *framework* | PC p. 50 | Desenvolvido: é o centro da aula |
| 1.4 e 1.4.1 | Ambiente de desenvolvimento: instalação e configuração | PC p. 48 | Desenvolvidos como **conferência**: os programas já estão no laboratório |
| 1.4.2 | Recursos e interfaces | PC p. 48 | Desenvolvido: modelo de projeto, janela do servidor, `.csproj`, Terminal |
| 1.4.3 | Gerenciamento de dependências | PC p. 48 | Desenvolvido: NuGet, versão, licença, dependência |

**Fora do recorte de hoje:** receber dados (`MapPost`, Aula 21); separar o código em partes (Aula 23); banco de dados (Aula 24 em diante); HTTPS e publicação (SA6). A classificação dos *frameworks* (7.2) foi vista na Aula 14 e volta na Aula 18.

### Capacidade socioemocional

**BE-CS04 — Demonstrar autonomia** (PC p. 49) é a capacidade da SA3. A AT06 é feita sem ajuda, com consulta ao próprio material. Hoje é a **última observação** antes do nível do BE-SA3-CR05, na Aula 18: o docente começa por quem ainda não tem nenhum fato anotado.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Planejamento e Organização do Trabalho | Conferir o ambiente antes de começar (AT03 e E7) |
| Raciocínio Lógico e Análise de Dados | Comparar com os mesmos critérios; separar fato de opinião (AT01) |
| Leitura e Comunicação | Ler uma mensagem de erro inteira (AT05 e AT06); dizer o porquê de um cartão (AT02) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT01: não trouxe a pesquisa | Sem computador ou internet em casa | Trabalhar com a ficha do colega; horário no laboratório, combinado em particular |
| AT02: recortar e mover cartões | Dificuldade motora | Kit já recortado; a pessoa dita, e outra monta |
| Visual Studio: letra pequena | Baixa visão | **Ctrl** e roda do mouse no editor; Lupa do Windows; telas impressas, ampliadas |
| Terminal: digitar um comando longo | Dislexia ou dificuldade motora | Copiar o comando do PDF do caderno |
| Página do NuGet e mensagens em inglês | Quem não lê inglês | Tradutor do navegador; o caderno diz o que procurar |
| AT04: muitas partes | Atenção ou organização | A AT08, com as linhas para escolher |
| AT06: trabalho individual com tempo | Ansiedade, ou precisa de mais tempo | Avisar no começo da aula; dar mais tempo; fazer só os itens V2, V3, V5 e V6 |
| AT06: digitar | Dificuldade motora | A pessoa dita, e alguém digita. Quem decide é ela, e o V6 atende |
| E6: mostrar o projeto ao colega | Timidez | Mostrar só ao docente |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico; o recorte do kit usa tesoura.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Usar um *framework* testado por muita gente é **robustez** e **qualidade**.
    - Conferir autor, versão e licença de um pacote é **segurança**.
- **Na indústria:** quase nenhum sistema novo começa do zero. A equipe escolhe a base, anota as versões e só então programa.
- **Na oficina da Horizonte:** a API de ordens, na SA4, começa por um projeto vazio como o de hoje.

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 48 a 51 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Função F1 | PC p. 13 |
| Elementos do plano de aula | MSEP p. 143 |
| Pesquisa aplicada e estratégia desafiadora | MSEP p. 114-115 e 137 |
| Exposição dialogada, atividade prática e trabalho em grupo | MSEP p. 121 |
| Função formativa da avaliação | MSEP p. 125 |
| Instrumentos: ficha de observação e autoavaliação | MSEP p. 127 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Diagnóstico e mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E3 e E4.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+35 | 35 | O caminho de hoje e a dúvida da Aula 16 (5); AT01: conferir (12), comparar (12), conferência (6) | Exposição dialogada; atividade em dupla |
| E2 | T+35 a T+55 | 20 | O ginásio (4); AT02: montar (11), conferir (5) | Exposição dialogada; **trabalho em grupo** |
| E3 | T+55 a T+100 | 45 | AT03: o docente mostra (5), criar e ligar (15), as quatro linhas (10), o meu endereço (10), conferência (5) | Demonstração; **atividade prática guiada** |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E4 | T+100 a T+135 | 35 | AT04: abertura (5), a lista (10), o endereço (8), quem fez isso? (9), conferência (3) | **Atividade prática guiada** |
| E5 | T+135 a T+165 | 30 | O antes (1); AT05: quatro perguntas (5), data (3), instalar (8), usar (7), conferência e demonstração (6) | Atividade prática guiada; demonstração |
| E6 | T+165 a T+210 | 45 | AT06: enunciado (3), sozinho (32), Git (5), conferência (5) | **Atividade prática individual** |
| E7 | T+210 a T+225 | 15 | O palpite (2); preparar antes (3); onde estamos (2); a próxima aula (3); antes de sair (5) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 35 + 20 + 45 + 35 + 30 + 45 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- retomada e pesquisa (E1): 35 min;
- grupo, com o kit (E2): 20 min;
- prática guiada no computador (E3, E4 e E5): 110 min;
- prática individual avaliada (E6): 45 min;
- fechamento (E7): 15 min.

### E1 — As três fichas na mesa (T+0 a T+35, 35 min)

- **Docente:** retoma a frase do semáforo que teve mais vermelhos na Aula 16 (5 min); aplica a **AT01**; confere as fichas com a lista N1 a N6; não diz qual *framework* prefere.
- **Alunos:** conferem a ficha do colega na fonte; montam o "lado a lado"; escrevem um voto provisório com motivo.
- **Recursos:** slides 1 a 7; fichas da BE-NP2a; navegador; caderno (AT01).
- **Resultado esperado:** cada dupla tem os três *frameworks* comparados pelos mesmos critérios.

### E2 — Quem cuida disso? (T+35 a T+55, 20 min)

- **Docente:** apresenta o *framework* como o ginásio que já existe (4 min); acompanha a **AT02** com perguntas, sem dizer quantos cartões vão de cada lado.
- **Alunos:** separam doze trabalhos de um servidor: "já vem pronto" ou "é com você"; dizem o porquê.
- **Recursos:** slides 8 a 11; `Atividades/Kit_Quem_Cuida_Disso_AT02.pdf`; caderno (AT02).
- **Resultado esperado:** a turma completa a frase: o *framework* cuida do pedido, você cuida da resposta.

### E3 — O primeiro servidor (T+55 a T+100, 45 min)

- **Docente:** cria um projeto no projetor (5 min) e só depois conduz a turma na **AT03**; explica as quatro linhas depois dos palpites.
- **Alunos:** conferem a versão do .NET; criam `MeuPrimeiroServidor`; ligam; anotam a própria porta; trocam a frase; criam `/placar` e um endereço seu.
- **Recursos:** slides 12 a 23; Visual Studio; Terminal; navegador; caderno (AT03).
- **Resultado esperado:** o navegador mostra a frase que a pessoa escreveu.

### Intervalo (15 min, não letivo)

O slide 24 fica na tela. O Visual Studio pode ficar aberto. É a hora de entregar o Material Teórico e a AT08 a quem precisar.

### E4 — Os endereços do time (T+100 a T+135, 35 min)

- **Docente:** mostra a pasta do projeto (5 min); acompanha a **AT04**; pede a previsão antes do teste; indica a AT07 a quem terminar.
- **Alunos:** levam a classe `Jogador` e a lista para o projeto; criam `/jogadores` e `/artilheiro`; testam no Insomnia o que não escreveram.
- **Recursos:** slides 25 a 30; pasta `AT04_ParaCopiar`; Insomnia; caderno (AT04).
- **Resultado esperado:** a lista em JSON e a tabela "eu ou o *framework*?" completa.

### E5 — A peça de fora (T+135 a T+165, 30 min)

- **Docente:** conduz a **AT05**; não deixa instalar antes das quatro perguntas; faz a demonstração "Quem chama quem?" (2 min).
- **Alunos:** respondem às quatro perguntas na página do pacote; instalam pelo Terminal; acham a linha no `.csproj`; trocam a data por "3 dias atrás".
- **Recursos:** slides 31 a 40; página do NuGet; Terminal; `Material_do_Docente/Demonstracao_QuemChama`; caderno (AT05).
- **Resultado esperado:** o pacote anotado no projeto e em uso; a diferença entre biblioteca e *framework*, dita com o próprio código.

### E6 — Do zero, sem ajuda (T+165 a T+210, 45 min)

- **Docente:** aplica a **AT06**; observa os primeiros minutos; confere cada projeto na tela, com a lista V1 a V6; anota a ajuda que deu.
- **Alunos:** criam, sozinhos, o site de um jogo ou esporte de que gostam, com dois endereços e um pacote; marcam a própria lista; guardam no Git, se houver tempo.
- **Recursos:** slides 41 a 47; caderno (AT06, frente e verso); consulta livre ao próprio material.
- **Resultado esperado:** o primeiro projeto web de cada pessoa, executando.

### E7 — Fechamento (T+210 a T+225, 15 min)

- **Docente:** confere o palpite das linhas; fala da preparação no trabalho; anuncia o parecer e a prova prática da Aula 18; recolhe as folhas.
- **Alunos:** dizem o que vão conferir antes do próximo projeto; marcam o semáforo e como resolveram quando travaram; desligam os servidores.
- **Recursos:** slides 48 a 53; caderno (fechamento).
- **Resultado esperado:** o docente sabe quem precisa de recuperação e por onde começar a Aula 18.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 14 seções curtas:

1. o ginásio já existe;
2. o que você precisa ter no computador;
3. criar o projeto;
4. o que nasceu na pasta;
5. as quatro linhas;
6. ligar, ver e desligar;
7. do pedido à resposta;
8. um exemplo inteiro;
9. um pacote: a peça de fora;
10. biblioteca ou *framework*?;
11. quando aparece um erro;
12. para ir além: páginas e imagens;
13. palavras novas;
14. confira o que você aprendeu.

O exemplo inteiro é de um jogo de corrida. As atividades são de um time de futsal. Assim, o material ajuda sem dar a resposta. **Entregue no intervalo**, depois da AT03.

**Apresentação:** `Apresentacao.pptx`, 53 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Os slides 11, 19, 28, 30 e 38 mostram respostas: só projete na conferência.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides, **depois da aula**.
- As demais respostas ficam nas anotações e no gabarito.

**Guia da ferramenta:** o do Visual Studio é o mesmo de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança. As telas do projeto web estão no Guia do Docente, seção 4.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10 e a parte de web, Terminal e navegador. |
| Como criar o projeto | Modelo **ASP.NET Core Vazio**, "mesmo diretório" marcada, HTTPS desmarcado. Guia do Docente, seção 4, passos 1 a 5. |
| Passo a passo | Guia do Docente, seção 4 (as ferramentas) e seção 5, E3, E4 e E5. |
| Código-fonte completo | `Material_do_Docente/Gabaritos/Codigo/`: um projeto para cada momento (AT03, AT04, AT05, AT06 de exemplo, AT07 e AT08). A demonstração: `Material_do_Docente/Demonstracao_QuemChama/`. |
| Explicação do código | Material Teórico, seções 5, 7 e 8. |
| Resultado esperado | Um servidor feito pela pessoa responde a frase, a lista e a data em português de gente. |
| Exemplos de entrada e saída | A entrada é o pedido. As saídas estão abaixo. |
| Possíveis erros e correção | Gabarito, seções 3 a 6; Material Teórico, seção 11; Guia do Docente, seção 7. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

O programa no fim da AT05 (projeto `AT05_MeuPrimeiroServidor`):

```csharp
using Humanizer;

var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

List<Jogador> elenco = new List<Jogador>
{
    new Jogador("Lia", "Gol", 0),
    new Jogador("Bia", "Pivô", 5),
    new Jogador("Caio", "Ala", 3)
};

DateTime ultimoJogo = DateTime.Today.AddDays(-3);

app.MapGet("/", () => "Este é o site do Time Azul.");
app.MapGet("/placar", () => "Azul 3 x 1 Verde");
app.MapGet("/jogadores", () => elenco);
app.MapGet("/artilheiro", () => elenco.OrderByDescending(jogador => jogador.Gols).First());
app.MapGet("/ultimo-jogo", () => $"Último jogo: {ultimoJogo.Humanize()}");
app.MapGet("/narrador", () => $"Azul {3.ToWords()}, Verde {1.ToWords()}!");

app.Run();
```

O que ele respondeu, na execução real de 27/12/2026:

| O pedido | A resposta |
|---|---|
| `GET /placar` | `Azul 3 x 1 Verde` |
| `GET /jogadores` | A lista em JSON, com os três jogadores |
| `GET /ultimo-jogo` | `Último jogo: 3 dias atrás` |
| `GET /narrador` | `Azul três, Verde um!` |
| `GET /xyz` | 404, sem corpo |
| `POST /placar` | 405, sem corpo |

**Validação técnica (27/12/2026):**

- Todos os projetos do gabarito, o da AT08, a demonstração e o plano B foram compilados e executados com o .NET SDK 10.0.100. Os pedidos das atividades foram enviados e as respostas, conferidas (`_fontes/codigo_be_a017.py`). O exemplo da recuperação foi testado à parte, do mesmo jeito.
- O projeto foi aberto e ligado no **Visual Studio 2026 de verdade**, pelo botão *Iniciar Sem Depurar*. As telas do Visual Studio, do Terminal, do Edge e do Insomnia (sem conta) saíram dali (`_fontes/capturas_be_a017.py`).
- Os erros mais comuns foram provocados de propósito, e as mensagens do gabarito foram copiadas da tela.
- O pacote Humanizer 3.0.10, em português, foi instalado pela internet e também pela pasta `Pacotes`, sem internet.
- O roteiro do Git foi executado: `bin` e `obj` ficaram fora do commit.
- As telas em texto foram comparadas, linha por linha, com as execuções (`_fontes/confere_textos_be.py`).

**Não testado:**

- instalar o pacote pela **janela** do Visual Studio: o caminho da aula é o Terminal;
- a edição Community do Visual Studio;
- o projeto criado **com** HTTPS;
- a rede da escola, que pode bloquear o NuGet: há um plano B;
- os tempos com uma turma real.

**Pendente (PEN-05):** conferir no laboratório o modelo web, o NuGet e o idioma do Windows, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_017.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Em dupla: as três fichas na mesa (papel e navegador) | 24 min + 6 de conferência |
| AT02 | Em equipe: quem cuida disso? (kit de cartões) | 16 min, depois de 4 de abertura |
| AT03 | Prática guiada: o primeiro servidor (Visual Studio) | 45 min |
| AT04 | Prática guiada: os endereços do time (Visual Studio e Insomnia) | 35 min |
| AT05 | Prática guiada: a peça de fora (Terminal e NuGet) | 30 min |
| AT06 | Desafio profissional, individual: do zero, sem ajuda | 45 min |
| AT07 | Complementar, para quem terminar antes: uma linha, e ele entrega arquivos | 20 min |
| AT08 | Apoio, para alunos com dificuldade: complete o servidor | 35 min, no lugar da AT04 |

**Atividade não presencial:** a BE-NP2a, entregue na Aula 14, é conferida na AT01 e usada no parecer da Aula 18.

Anexos:

- `Atividades/Kit_Quem_Cuida_Disso_AT02.pdf` (2 folhas por grupo);
- a pasta `Codigo_Fonte/`, com o que não vale a pena digitar;
- as tabelas, a lista de verificação e a página de fechamento, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_017.md`. A avaliação é **formativa, com a lista de verificação do ambiente**, como está na linha BE-A017 do plano de ensino.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| **BE-SA3-CR02**: o ambiente está pronto (BE-CT05) | Dicotômico, individual, **registrado hoje** | Lista de verificação V1 a V6 (MSEP p. 129-133) | O primeiro projeto web executando e a folha da AT06 |
| Comparação de três *frameworks* (BE-CT08) | Formativa, em dupla | Lista N1 a N6 | As fichas da BE-NP2a e o "lado a lado" |
| Autonomia, última observação do BE-SA3-CR05 (BE-CS04) | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127) | Fatos anotados |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página de fechamento do caderno |

**Recuperação:** a pessoa refaz só o verbo que faltou, com outro tema, antes da Aula 19 (Critérios, seção 5; MSEP p. 157).

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 27/12/2026)

1. **O modelo é o ASP.NET Core Vazio.** São quatro linhas de código, e a turma entende todas. Os outros modelos trazem muitos arquivos de uma vez.
2. **HTTPS desmarcado, só no laboratório.** Cliente e servidor estão no mesmo computador. O certificado atrapalharia a primeira aula. O material diz que, num site publicado, ele é indispensável.
3. **Solução e projeto na mesma pasta.** Evita duas pastas com o mesmo nome e o erro mais comum do Terminal.
4. **O pacote é o Humanizer em português**, com a versão escrita no comando. O resultado se vê na hora, e ele traz uma dependência para conversar.
5. **O pacote é instalado pelo Terminal.** É o caminho testado, e é igual em qualquer computador.
6. **O BE-SA3-CR02 é "sim" com V2, V3, V5 e V6**, que repetem as palavras do critério: criado, roda, recebe um pacote, sem ajuda. V1 e V4 ajudam na conversa.
7. **Na AT06 pode consultar tudo o que é da pessoa.** Não vale colega nem assistente de IA. Consultar é parte da autonomia.
8. **O voto da AT01 é provisório.** A recomendação é escrita e defendida na Aula 18.
9. **O tema da AT06 é livre**, de jogo ou esporte. Dois projetos iguais ficam fáceis de notar.
10. **O projeto fica no Git do próprio computador.** O GitHub entra na Aula 19, com o projeto da oficina.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática, o assunto em uma página e a preparação;
    - o Visual Studio e o Terminal, passo a passo, com telas reais;
    - o passo a passo de cada atividade, o registro e os problemas de laboratório.
- `Gabaritos/Gabarito_Aula_017.md` — respostas de todas as atividades e do Material Teórico.
- `Gabaritos/Codigo/` — os projetos prontos.
- `Demonstracao_QuemChama/` — a demonstração da E5.
- `Plano_B/` — o projeto pronto, para quem não conseguiu criar, e as instruções para trabalhar sem internet.
- `../Avaliacao/` — critérios e instrumentos da aula, com a recuperação.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A017 do plano de ensino aprovado: BE-CT05 e BE-CT08 (PC p. 48); 1.4 e 1.4.1 a 1.4.3 (PC p. 48); 7, 7.1, 7.3 e 7.4 (PC p. 50). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Pesquisa aplicada (p. 114-115), estratégias (p. 121), avaliação (p. 125, 127, 129 e 129-133), estratégia desafiadora (p. 137), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 48 e 50). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: criar o primeiro projeto com todos ao mesmo tempo (AT03), a rede na hora de instalar o pacote (AT05) e conferir todos na AT06. Se faltar tempo, a demonstração da E5 pode ser só o slide 40, e o Git da AT06 pode ficar para a Aula 19. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 14 seções e figuras. |
| Existem exemplos práticos? | Sim: seis projetos no gabarito, a demonstração e o plano B, todos funcionando. |
| Existem atividades contextualizadas? | Sim: o site do time, o placar, o último jogo e o jogo ou esporte de cada pessoa. |
| Os exemplos de código estão corretos? | Sim: compilados e executados em 27/12/2026 (seção E). A conferência no laboratório está pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: o BE-SA3-CR02, com a lista V1 a V6. |
| Existem instrumentos de avaliação? | Sim: lista de verificação, ficha de observação, semáforo, registro e recuperação. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 27/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: quatro linhas, um passo por vez, o papel antes da tela; apoio (AT08) e extra (AT07). |
| Possui conexão com as aulas anteriores? | Sim: a lambda da Aula 10, o JSON da Aula 11, os códigos das Aulas 13 a 16, o pacote da Aula 13 de Lógica e o palpite da Aula 16. |
| Está registrada no cronograma? | Sim, BE-A017 no cronograma mestre (ENC-0111, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 8 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 27/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 27/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
