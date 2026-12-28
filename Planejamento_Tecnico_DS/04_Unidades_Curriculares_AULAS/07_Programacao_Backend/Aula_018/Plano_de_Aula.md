# BE-A018 — Entrega da SA3: parecer sobre o framework

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 27/12/2026 · **Validação:** aprovada pelo docente responsável em 28/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA3, aprovada em 24/12/2026.
> - BE-A001 a BE-A017 v0.1, aprovadas entre 25 e 27/12/2026.
> - A decisão do docente em 27/12/2026: seguir no Back-End, na ordem do plano de ensino.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula tem **duas frases**, uma para cada metade: "fato, fonte, por isso" e "entra, faz, sai";
> - a turma aprende a escrever um parecer com uma **chuteira**, antes do *framework*;
> - a dupla defende a escolha num **painel** de um minuto;
> - a prova é numa **sala de esportes**, com ferramenta à escolha de cada pessoa.
>
> Empresa, pessoas, lojas, chuteiras e materiais são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A018 |
| Número da aula | 18 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 2º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 18/08/2027 (quarta-feira) no cronograma mestre (ENC-0113). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). No mesmo cronograma, a Aula 19 é em 23/08/2027. |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 67,5 h das 195 h presenciais da UC |
| Tema | O parecer técnico e a prova prática de HTTP |
| Situação de aprendizagem | BE-SA3 — Qual framework a Horizonte deve adotar? **Aula 6 de 6 da SA** (Aula 18 da UC). Fecha a SA3. |
| Pré-requisitos | Fichas da pesquisa BE-NP2a (Aulas 14 e 17); métodos, códigos e corpo em JSON (Aulas 14 a 16); projeto ASP.NET Core (Aula 17). |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51) |
| Ferramentas | Word (ou a folha em papel); Visual Studio 2026 Community com o .NET 10; Postman ou Insomnia, sem conta, ou o arquivo `Pedidos.http`; navegador; cartões e caderno impressos. A internet só é usada para conferir fontes. A confirmação dos softwares com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **separar** fato, opinião e fonte numa recomendação;
- **comparar** três *frameworks* com os mesmos critérios;
- **recomendar** um deles, com razões ligadas ao caso, e dizer quando recomendaria outro;
- **defender** a escolha em um minuto e **ouvir** a dos colegas;
- **enviar** cinco pedidos a uma API que não conhecia;
- **explicar** o que entra, o que a API faz, o que sai e o código de cada pedido;
- **avaliar** o próprio jeito de aprender na SA3.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT04 | Identificar as características de programação back-end em ambiente web | PC p. 48 | Dizer o que aconteceu dentro da API (AT04); ler um servidor (AT06) |
| BE-CT05 | Preparar o ambiente necessário ao desenvolvimento back-end para a plataforma web | PC p. 48 | Avaliada na Aula 17. Hoje: recuperação (AT05) e novo endereço no servidor (AT06) |
| BE-CT06 | Definir os elementos de entrada, processamento e saída para a programação da aplicação web | PC p. 48 | As três colunas da prova (AT04) |
| BE-CT08 | Definir os *frameworks* a serem utilizados no desenvolvimento da aplicação web | PC p. 48 | O parecer (AT02) e o painel (AT03) |

São as capacidades da linha BE-A018 do plano de ensino aprovado.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 7 e 7.1 | *Frameworks*: definição | PC p. 50 | Retomados: a base pronta que a empresa vai adotar |
| 7.2 | Modelos e tipos | PC p. 50 | Desenvolvido: completo ou enxuto, como critério de comparação |
| 7.3 | Instalação e configuração | PC p. 50 | Aplicado como critério (Windows) e na recuperação do BE-SA3-CR02 |
| 7.4 | Criação de projetos utilizando *framework* | PC p. 50 | Aplicado: ler e completar um projeto pronto (AT06) |
| 2.1 | *Web services*: definição | PC p. 48 | Avaliado: qual endereço é o *web service*, e por quê |
| 3.1 | Protocolo HTTP: definição | PC p. 48 | Avaliado: pedido e resposta |

A prova usa também os métodos, os parâmetros e os códigos das Aulas 14 a 16.

**Fora do recorte de hoje:** escrever uma API do começo (SA4, a partir da Aula 19); banco de dados (Aula 24 em diante).

### Capacidade socioemocional

**BE-CS04 — Demonstrar autonomia** (PC p. 49). O BE-SA3-CR05 é **fechado hoje**: o nível vem dos fatos anotados nas Aulas 13 a 18, e não de uma atividade só. A autoavaliação ajuda na conversa e não decide.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Leitura e Comunicação | Escrever uma recomendação que outra pessoa consegue conferir (AT02); falar em um minuto (AT03) |
| Raciocínio Lógico e Análise de Dados | Comparar com os mesmos critérios; ligar o dado à conclusão (AT01 e AT02) |
| Relações Socioprofissionais | Discordar com um fato, e não com a pessoa (AT03) |
| Planejamento e Organização do Trabalho | Dividir 40 minutos entre as partes do parecer (AT02) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: escrever uma ou duas páginas | Dislexia ou dificuldade de escrita | A AT07, com começos de frase; ditar para o colega; o corretor do Word |
| AT02: páginas em inglês | Quem não lê inglês | Tradutor do navegador; as fichas já feitas |
| AT03: falar para a turma | Ansiedade ou dificuldade de fala | Defender só para o docente; mostrar a tabela enquanto o colega fala |
| AT03: ouvir o painel | Deficiência auditiva | Intérprete, quando houver; o mural escrito na lousa, a cada fala |
| AT04: prova com tempo | Quem precisa de mais tempo | Continuar na E6; a folha aceita resposta falada |
| AT04: digitar o corpo em JSON | Dificuldade motora | A pessoa dita, e alguém digita. Quem decide é ela |
| Cartões, folha e telas | Baixa visão | Imprimir ampliado (A3); **Ctrl** e **+** na página da sala |
| E6: grupos diferentes | Exposição de quem vai recuperar | Chamar em particular; todos têm uma folha na mesa |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico; o recorte dos cartões é feito antes, pelo docente.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Escolher uma base com suporte por vários anos é **robustez** e **segurança**.
    - Conferir se o pedido fez o que devia, e não só o código, é **qualidade**.
- **Na indústria:** antes de comprar uma máquina ou adotar um programa, alguém escreve um parecer. Quem decide precisa conseguir conferir.
- **Na oficina da Horizonte:** a pergunta da Aula 13 tem resposta. Na Aula 19, a turma começa a API.

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 48 a 51 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Função F1 | PC p. 13 |
| Elementos do plano de aula | MSEP p. 143 |
| Pesquisa aplicada e estratégia desafiadora | MSEP p. 114-115 e 137 |
| Parecer como resultado esperado | MSEP p. 138 |
| Exposição dialogada e atividade prática | MSEP p. 121 |
| Painel temático | MSEP p. 123 |
| Função somativa da avaliação | MSEP p. 125 |
| Instrumentos: ficha de observação, relatório, prova prática e autoavaliação | MSEP p. 127 a 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E4 e E5.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+10 | 10 | O caminho de hoje (1); a dúvida da Aula 17 (4); o que vai ser olhado (3); duplas (2) | Exposição dialogada |
| E2 | T+10 a T+30 | 20 | Três jeitos de recomendar (5); AT01: conferir (6), consertar (5), correção (4) | Exposição dialogada; atividade em dupla |
| E3 | T+30 a T+85 | 55 | AT02: orientação (5), escrever (40), a parte de cada pessoa (5), trocar e conferir (5) | **Pesquisa aplicada**: análise e escrita |
| E4 | T+85 a T+115 | 30 | AT03: regras e preparo (4), um minuto por dupla (16), perguntas e "e se..." (7), resumo (3) | **Painel temático** |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+115 a T+165 | 50 | AT04: preparar (5), prova (40), entregar (5) | **Avaliação prática** individual |
| E6 | T+165 a T+205 | 40 | Correção (10); AT05 ou AT06 (30) | Feedback coletivo; recuperação ou desafio |
| E7 | T+205 a T+225 | 20 | Autoavaliação (8); devolutiva da turma (5); as seis aulas (2); a SA4 (2); antes de sair (3) | Autoavaliação; exposição dialogada |

**Conferência do tempo:** 10 + 20 + 55 + 30 + 50 + 40 + 20 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- abertura e treino do parecer (E1 e E2): 30 min;
- parecer e painel (E3 e E4): 85 min;
- prova individual (E5): 50 min;
- correção, recuperação e desafio (E6): 40 min;
- fechamento (E7): 20 min.

### E1 — A entrega da SA3 (T+0 a T+10, 10 min)

- **Docente:** retoma a frase do semáforo com mais vermelhos na Aula 17; diz, com palavras simples, o que vai olhar; vê o projeto de quem ficou com o V3 pendente.
- **Alunos:** respondem à pergunta de retomada; sentam com a dupla.
- **Recursos:** slides 1 a 4; registro da Aula 17.
- **Resultado esperado:** todos sabem o que vale hoje e que errar no meio não tira nada.

### E2 — O parecer da chuteira (T+10 a T+30, 20 min)

- **Docente:** compara três jeitos de recomendar (5 min); aplica a **AT01**; pergunta por que consertar, se a escolha não muda.
- **Alunos:** conferem o parecer com o catálogo; acham três defeitos; reescrevem duas razões.
- **Recursos:** slides 5 a 10; `Atividades/Kit_do_Parecer_da_Chuteira_AT01.pdf`; caderno (AT01).
- **Resultado esperado:** a turma usa "fato, fonte, por isso" sem olhar.

### E3 — O parecer da Horizonte (T+30 a T+85, 55 min)

- **Docente:** mostra as seis partes; entrega o Material Teórico; acompanha a **AT02** pela ordem tabela, razões, fontes; não diz qual *framework* prefere.
- **Alunos:** comparam três *frameworks* em pelo menos quatro critérios; recomendam um; cada pessoa escreve quando recomendaria outro; trocam o parecer com outra dupla e conferem de P1 a P8.
- **Recursos:** slides 11 a 17; Word com o modelo, ou a folha; fichas da BE-NP2a; caderno (AT02 e AT07).
- **Resultado esperado:** um parecer de uma a duas páginas, com fontes que outra pessoa consegue abrir.

### E4 — O painel (T+85 a T+115, 30 min)

- **Docente:** modera a **AT03**: dá a palavra, marca o tempo e escreve no mural; sorteia três cartões "E se..."; recolhe os pareceres no fim.
- **Alunos:** defendem uma razão em um minuto, as duas pessoas falando; anotam uma razão de cada tema; respondem ao "E se...".
- **Recursos:** slides 18 a 23; `Material_do_Docente/Cartoes_do_Painel_AT03.pdf`; lousa; caderno (AT03).
- **Resultado esperado:** a turma percebe que o caso decide, e que outra escolha também pode ter boa razão.

### Intervalo (15 min, não letivo)

O slide 24 fica na tela. É a hora de separar os cartões da prova.

### E5 — A sala de esportes (T+115 a T+165, 50 min)

- **Docente:** liga o servidor junto com a turma (5 min); aplica a **AT04**; lê as folhas de quem termina; anota quando precisou dar a resposta.
- **Alunos:** cada um recebe um cartão com cinco missões; envia os pedidos com a ferramenta que preferir; escreve o que entra, o que a API faz e o que sai.
- **Recursos:** slides 25 a 30; `Codigo_Fonte/AT04_SalaDeEsportes`; cartões A a D; `Avaliacao/Folha_da_Prova_AT04.pdf`.
- **Resultado esperado:** o comprovante com os cinco pedidos e a folha preenchida.

### E6 — Correção e dois caminhos (T+165 a T+205, 40 min)

- **Docente:** corrige com a turma (10 min); passa os comprovantes no conferidor; chama em particular quem tem algo a refazer.
- **Alunos:** comparam a própria folha com a correção; fazem a **AT05** (recuperação do critério aberto) ou a **AT06** (por dentro do servidor).
- **Recursos:** slides 31 a 38; `Avaliacao/Recuperacao_SA3.pdf`; cartões E e F; Visual Studio.
- **Resultado esperado:** quem tinha um critério aberto refez a parte dele, ou sabe o que ficou combinado.

### E7 — Fechamento da SA3 (T+205 a T+225, 20 min)

- **Docente:** aplica a autoavaliação; dá a devolutiva **da turma**, um ponto forte e um a treinar; apresenta a SA4.
- **Alunos:** preenchem a autoavaliação e o semáforo; anotam o que trazer; desligam os servidores.
- **Recursos:** slides 39 a 44; `Atividades/Autoavaliacao_SA3.pdf`; caderno (fechamento).
- **Resultado esperado:** o docente tem o que precisa para fechar a SA3 e abrir a Aula 19.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição, 8 páginas), 13 seções curtas:

1. o que é um parecer;
2. as seis partes;
3. fato, fonte, por isso;
4. um parecer inteiro;
5. comparar do jeito justo;
6. mudou o caso, muda a escolha;
7. completo ou enxuto;
8. como anotar uma página da internet;
9. o painel: falar em um minuto;
10. revisão para a prova: entra, faz, sai;
11. palavras novas;
12. confira o que você aprendeu;
13. o que vem na SA4.

O parecer inteiro da seção 4 é sobre jogos, e a revisão da seção 10 usa outra API. Assim, o material ajuda sem dar a resposta. **Entregue no começo da E3.** Na prova, a consulta a ele é livre.

**Apresentação:** `Apresentacao.pptx`, 44 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Os slides 9, 10, 31, 32, 33 e 38 mostram respostas: só projete na conferência.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides, **depois da aula**.
- As demais respostas ficam nas anotações e no gabarito.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10, navegador e Postman ou Insomnia. |
| Como abrir o projeto | Copiar a pasta `AT04_SalaDeEsportes`, abrir o `.csproj`, **Ctrl + F5**. Guia do Docente, seção 4. |
| Passo a passo | Guia do Docente, seção 4 (as ferramentas) e seção 5 (a aula). |
| Código-fonte completo | `Codigo_Fonte/AT04_SalaDeEsportes/`: a API pronta da prova. `Material_do_Docente/Gabaritos/Codigo/`: os pedidos dos seis cartões e o projeto da AT06. |
| Explicação do código | Gabarito, seção 7. O código da API é lido na AT06. |
| Resultado esperado | Cinco pedidos: 200, 201, 200, 204 e 404. |
| Exemplos de entrada e saída | Abaixo, o cartão A. |
| Possíveis erros e correção | Gabarito, seção 5; Guia do Docente, seção 7. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

O que a API respondeu ao cartão A, na execução real de 27/12/2026:

| O pedido | A resposta |
|---|---|
| `GET /api/materiais?esporte=Futsal` | 200 e uma lista com 3 fichas |
| `POST /api/materiais`, com a ficha do colete verde | 201 e a ficha nova, com o `id` 10 |
| `PATCH /api/materiais/3`, com `{ "quantidade": 4 }` | 200 e a ficha 3 inteira |
| `DELETE /api/materiais/7` | 204, sem corpo |
| `GET /api/materiais/40` | 404 e o aviso "Não temos a ficha 40." |

**Validação técnica (27/12/2026):**

- A API da prova e o projeto da AT06 foram compilados, sem avisos, e executados com o .NET SDK 10.0.100. Os **seis cartões** foram feitos do começo ao fim (`_fontes/codigo_be_a018.py`).
- Onze erros comuns foram provocados de propósito. As mensagens do gabarito são as que o servidor devolveu.
- O exemplo da recuperação (a loja de jogos) foi executado à parte.
- O comprovante continuou no mesmo arquivo depois de desligar e ligar o servidor. Os pedidos feitos antes de escrever o nome também entraram. Ele foi conferido pelo `Conferir_Comprovantes.ps1` com nove arquivos de nomes fictícios.
- As telas são do Microsoft Edge e do Insomnia, sem conta (`_fontes/capturas_be_a018.py`).
- O modelo e o parecer de exemplo, em Word, foram gerados e exportados para PDF pelo próprio Word (`_fontes/parecer_be_a018.py`).
- As telas em texto foram comparadas, linha por linha, com as execuções (`_fontes/confere_textos_be.py`).

**Não testado:**

- os pedidos da prova pela janela do **Postman**: as telas são do Insomnia, e o pedido é o mesmo;
- o **clique** em "Enviar solicitação" do arquivo `.http`, dentro do Visual Studio;
- a política da escola para programas do PowerShell: o conferidor é opcional;
- os tempos com uma turma real.

**Pendente (PEN-05):** conferir no laboratório o Word, o Postman ou o Insomnia sem conta e a API da prova, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_018.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Em dupla: o parecer da chuteira (papel) | 20 min |
| AT02 | Desafio profissional, em dupla: o parecer da Horizonte (Word ou papel) | 55 min |
| AT03 | Em equipe: o painel | 30 min |
| AT04 | Individual: a sala de esportes, prova prática | 50 min |
| AT05 | Apoio: recuperação do critério aberto | 30 min |
| AT06 | Complementar, para quem não tem nada aberto: por dentro do servidor | 30 min |
| AT07 | Apoio: o parecer com começos de frase | Dentro da AT02 |

Anexos:

- `Atividades/Kit_do_Parecer_da_Chuteira_AT01.pdf` (2 folhas por dupla);
- `Atividades/Modelo_de_Parecer_AT02.docx` e `Atividades/Folha_do_Parecer_AT02.pdf`;
- `Atividades/Autoavaliacao_SA3.pdf`;
- a pasta `Codigo_Fonte/`, com a API da prova;
- a página de fechamento, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_018.md`. A avaliação é **somativa da SA3, com o parecer e a prova prática, e tem autoavaliação**, como está na linha BE-A018 do plano de ensino.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| **BE-SA3-CR01**: envia e explica os pedidos (BE-CT04, BE-CT06) | Dicotômico, individual | Prova prática (MSEP p. 128) | Comprovante e folha da AT04 |
| **BE-SA3-CR02**: o ambiente está pronto (BE-CT05) | Dicotômico, individual | Lista V1 a V6 | **Registrado na Aula 17**; hoje, só recuperação |
| **BE-SA3-CR03**: compara e recomenda (BE-CT08) | Dicotômico: parecer da dupla e explicação de cada pessoa | Relatório, com a lista P1 a P4 (MSEP p. 127-133) | Parecer, parte 5 e painel |
| **BE-SA3-CR04**: toda afirmação tem fonte (BE-CT08, BE-CS04) | Dicotômico, da dupla | Relatório, com a lista P6 a P8 | Parecer |
| **BE-SA3-CR05**: autonomia (BE-CS04) | Gradual, 4 níveis, individual | Ficha de observação (MSEP p. 127) | Fatos das Aulas 13 a 18 |
| Percepção do aluno | Autoavaliação, sem nota | `Autoavaliacao_SA3` (MSEP p. 129) | Folha individual |

**Recuperação:** a pessoa refaz só o critério que ficou aberto, com outro cartão ou outro caso (Critérios, seção 7; MSEP p. 157).

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 28/12/2026)

1. **O treino é um parecer sobre chuteira.** A turma aprende a forma num assunto que já conhece. Só depois escreve sobre *frameworks*.
2. **Word ou papel, à escolha.** O modelo tem as mesmas seis partes da folha. O critério é o mesmo.
3. **A parte 5 é de cada pessoa.** Assim, o parecer em dupla também mostra o que cada um entendeu.
4. **O parecer pode ser corrigido até o fim do painel.** Ouvir uma fonte melhor e consertar é o que se espera na indústria.
5. **No painel, a fala não é avaliada.** Vale a explicação da escolha, que também pode ser dada em particular.
6. **A prova aceita qualquer das três ferramentas.** O que se avalia é o pedido, e não o programa.
7. **São quatro cartões na prova e dois na recuperação**, com a mesma dificuldade. Vizinhos recebem letras diferentes.
8. **Errar e corrigir durante a prova não tira o critério.** Vale o que fica no fim.
9. **O BE-SA3-CR01 é "sim" com os cinco pedidos certos e explicados.** A explicação pode ser escrita ou falada.
10. **O curso segue com ASP.NET Core**, qualquer que seja o parecer da dupla, como a BE-SA3 aprovada prevê.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática, o assunto em uma página e a preparação;
    - o modelo do Word, o servidor da prova e o conferidor, passo a passo, com telas reais;
    - o passo a passo de cada atividade, o registro e os problemas de laboratório.
- `Gabaritos/Gabarito_Aula_018.md` — respostas de todas as atividades e do Material Teórico.
- `Gabaritos/Parecer_de_Exemplo.docx` (e PDF) e `Gabaritos/Codigo/`.
- `Cartoes_do_Painel_AT03.pdf` — os temas e os "E se...".
- `Plano_B/` — sem Word, sem fichas, sem Postman ou com poucos computadores.
- `../Avaliacao/` — critérios, cartões e folha da prova, conferidor, recuperação e devolutiva individual.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A018 do plano de ensino aprovado: BE-CT04, BE-CT05, BE-CT06 e BE-CT08 (PC p. 48); BE-CS04 (PC p. 49); 2.1 e 3.1 (PC p. 48); 7 e 7.1 a 7.4 (PC p. 50). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Pesquisa aplicada (p. 114-115), estratégias (p. 121), painel temático (p. 123), avaliação (p. 125 e 127 a 133), estratégia desafiadora e resultados (p. 137-138), plano de aula (p. 143), mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 48 e 50). |
| O tempo das atividades é realista? | Em princípio sim, mas é uma aula cheia. Riscos: escrever o parecer em 40 min, o painel com muitas duplas e a prova com poucos computadores. O Guia do Docente diz o que cortar em cada caso. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 13 seções e figuras. |
| Existem exemplos práticos? | Sim: um parecer inteiro sobre jogos, um parecer de exemplo da Horizonte e a API da prova. |
| Existem atividades contextualizadas? | Sim: a chuteira do time, o *framework* da Horizonte e a sala de esportes. |
| Os exemplos de código estão corretos? | Sim: compilados e executados em 27/12/2026 (seção E). A conferência no laboratório está pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: BE-SA3-CR01 a CR05, com casos de dúvida. |
| Existem instrumentos de avaliação? | Sim: prova prática, lista P1 a P8, rubrica de autonomia, autoavaliação, registro, recuperação e devolutiva individual. |
| As referências são verificáveis? | Sim. Páginas da internet lidas em 27/12/2026, para conferir de novo antes da aula. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: a forma do parecer primeiro num assunto conhecido; nenhum comando novo na prova; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: a pergunta da Aula 13, os pedidos das Aulas 14 a 16, a pesquisa BE-NP2a e o voto provisório da Aula 17. |
| Está registrada no cronograma? | Sim, BE-A018 no cronograma mestre (ENC-0113, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 27/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 28/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
