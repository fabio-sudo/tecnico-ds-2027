# LOG-A020 — Parecer técnico, recuperação e fechamento da UC

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 24/12/2026 · **Validação:** aprovada pelo docente responsável em 24/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
>
> **Base:**
>
> - Plano de ensino de LOG v0.2, aprovado em 15/12/2026.
> - LOG-SA4, aprovada em 15/12/2026.
> - Aulas 1 a 19 aprovadas (de 17/12 a 24/12/2026).
>
> **Formato:** o mesmo molde das aulas anteriores, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a turma lê primeiro um **parecer sobre onde o time treina**, de uma página, antes de escrever o da empresa;
> - o parecer, o acordo e o desafio vêm **começados**: a aula é sobre comparar, justificar e fechar, e não sobre a página em branco;
> - o plantão de recuperação tem material pronto para as quatro situações de aprendizagem;
> - o desafio complementar é um campeonato, com uma fase para cada situação de aprendizagem.
>
> Empresa, pessoas, times, preços e dados são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro;
- **PR** = *pull request*.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A020 |
| Número da aula | 20 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 21/06/2027 (segunda-feira) no cronograma mestre (ENC-0096). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 75 h de 75 h (100 %) |
| Tema | Parecer técnico, recuperação e fechamento da UC |
| Situação de aprendizagem | LOG-SA4 — A semana perdida da equipe de manutenção. **Aula 4 de 4 da SA** (Aulas 17 a 20): a equipe entrega o parecer e o acordo de trabalho. |
| Pré-requisitos | Aula 17: o caso, a pesquisa dos três serviços e o Quadro de análise. Aula 18: o repositório do trio e o *pull request*. Aula 19: as três primeiras partes do parecer, nas *branches* `parecer-1`, `-2` e `-3`. |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | Bloco de Notas; Terminal do Windows, com o Git para Windows; GitHub, no navegador, com a conta da Aula 15; Visual Studio 2026 Community com o .NET 10 (desafio e recuperação); folhas impressas. **Precisa de internet** da E3 à E6, com acesso a `github.com`, `atlassian.com` e `learn.microsoft.com` (confirmar com a TI, PEN-05). O uso das contas pessoais depende da coordenação (PEN-10). Há um plano para a aula sem internet. |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **comparar** os três serviços com as mesmas perguntas, e citar a fonte de cada dado;
- **recomendar** um serviço para o cenário do trio, com um porquê, e dizer o que se perde;
- **revisar** o texto de um colega e melhorar o seu, num *pull request*;
- **defender** a recomendação num painel e perguntar a partir do que ouviu;
- **combinar** por escrito como a equipe trabalha, inclusive diante de um conflito;
- **reconhecer** o que aprendeu na unidade e o que ainda precisa estudar.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB09 | Utilizar lógica de programação para a resolução de problemas | PC p. 29 | Comparar com critérios iguais e chegar a uma recomendação (AT01, AT02 e AT04); as quatro fases do desafio (AT06) |
| LOG-CB14 | Criar repositórios Git locais e remotos para controle de versionamento | PC p. 30 | O parecer e o acordo entram na `main` por *pull request* (AT02, AT03 e AT05); um repositório novo no desafio (AT06) |

São as duas capacidades básicas da linha LOG-A020 do plano de ensino aprovado. O plantão de recuperação pode retomar **qualquer** capacidade da UC, conforme o aluno.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 7.2 | Pull Requests | PC p. 30 | **Aplicado:** revisar um texto, responder, juntar e assinar o acordo |
| 7.3 | Resolução de conflitos | PC p. 30 | **Aplicado:** o combinado da equipe para o conflito (AT05) e o conflito do estoque, na recuperação |

São retomados: 7.1.1 Github, 7.1.2 BitBucket e 7.1.3 Azure Repository (PC p. 30), no parecer; 3.3 a 3.6 e 6.2 (PC p. 29-30), no desafio.

**Fora do recorte de hoje:** normas de formatação de trabalhos acadêmicos. O parecer usa uma lista de fontes simples, com título, endereço e data de acesso.

### Capacidades socioemocionais

**LOG-CS03 — Demonstrar inteligência emocional** (PC p. 30), capacidade socioemocional da SA4.

- Critério gradual LOG-SA4-CR05: "Inteligência emocional: dá e recebe feedback de revisão com respeito e trata o conflito sem atribuir culpa (rubrica de 4 níveis)."
- **Hoje: quarta observação e nível final**, com a rubrica dos Critérios, seção 5.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Leitura e Comunicação | Ler e escrever um parecer; expor em quatro frases; perguntar a partir do que ouviu |
| Raciocínio Lógico e Análise de Dados | Comparar com as mesmas perguntas; ligar o dado à recomendação |
| Relações Socioprofissionais | Revisar o texto do colega; escrever o acordo de trabalho |
| Cidadania e Ética | Citar a fonte; dizer o que se perde; não inventar o dado que falta |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| Escrever a parte do parecer | Dificuldade com a escrita, dislexia | AT07, com as frases começadas; o aluno dita e um colega digita; menos linhas, com os mesmos itens D1 a D5 |
| Falar no painel | Ansiedade, dificuldade de fala | Ler o roteiro; falar sentado; gravar antes; entregar o cartão no lugar da fala. Não há critério de oratória |
| Ler as páginas dos três serviços | Baixa visão, leitura lenta | Ampliar a página; o docente indica o trecho; a página impressa |
| Perguntar em voz alta | Timidez | O cartão: o docente lê, sem dizer de quem é |
| Folha do Aluno e plantão | Vergonha diante da turma | Entregar virada, em mão; conversar em particular |
| Mudar de mesa no plantão | Mobilidade reduzida | O docente vai até o aluno |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Escolher a ferramenta com critério, e deixar escrito por quê, faz parte da **qualidade**.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - O parecer e o acordo são **documentação** e têm histórico: quem escreveu, quem revisou e quando.
- **Objetivo da UC** (PC p. 29): "desenvolver algoritmos, por meio de lógica de programação e versionamento, para resolução de problemas".
- **Na indústria:** compra de máquina, troca de turno e decisão que alguém precisa entender dois anos depois (Material Teórico, seção 15).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades e conhecimentos | PC p. 29-30 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Avaliação, promoção e recuperação definidas pelo Regimento | PC p. 69 |
| Ponte: Programação Back-End e Projetos de Software | PC p. 48-51 e 63-64 |
| Elementos do plano de aula | MSEP p. 143 |
| Estudo de caso: a turma propõe a própria solução | MSEP p. 116-117 |
| Painel temático: regras, tempo de cada exposição, perguntas no fim e resumo da mediação | MSEP p. 123 |
| Funções da avaliação (somativa e formativa) | MSEP p. 125 |
| Instrumentos: relatório, ficha de observação e autoavaliação | MSEP p. 127-129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157-158 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E4 e E5.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+15 | 15 | A frase com mais vermelhos (3); o dia (4); a Folha do Aluno (3); os três computadores (5) | Exposição dialogada; feedback |
| E2 | T+15 a T+35 | 20 | Opinião ou parecer (3); AT01 (14); conversa (3) | Trabalho em grupo |
| E3 | T+35 a T+75 | 40 | Como fazer (3); AT02 (34); conferência no site (3) | Atividade prática |
| E4 | T+75 a T+110 | 35 | A Lista do Parecer (2); AT03 (30); conversa (3) | Atividade prática; trabalho em grupo |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+110 a T+140 | 30 | AT04: regras (2), preparo (5), exposições (12), debate (8), resumo (3) | **Painel temático** |
| E6 | T+140 a T+160 | 20 | Vago ou dá para conferir (2); AT05 (16); conversa (2) | Trabalho em grupo |
| E7 | T+160 a T+205 | 45 | Abertura (3); **plantão de recuperação** e AT06 em paralelo (40); parada (2) | Recuperação; atividade prática |
| E8 | T+205 a T+225 | 20 | Autoavaliação da UC (10); a unidade em uma página (5); o que vem depois (5) | Autoavaliação; exposição dialogada |

**Conferência do tempo:** 15 + 20 + 40 + 35 + 30 + 20 + 45 + 20 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- o parecer (E2 a E5): 125 min;
- o acordo de trabalho (E6): 20 min;
- a recuperação e o desafio (E7): 45 min;
- abertura e fechamento da UC (E1 e E8): 35 min.

### E1 — O último dia (T+0 a T+15, 15 min)

- **Docente:**
    - retoma a frase com mais vermelhos no semáforo da Aula 19 (3 min);
    - apresenta o dia: o parecer, o painel, o acordo, o plantão e a despedida (4 min);
    - entrega a **Folha do Aluno** virada, em mão, e explica para que serve (3 min);
    - conduz a conferência dos três computadores (5 min).
- **Alunos:** leem a própria folha; fazem `git switch main` e `git pull`; copiam os arquivos de hoje.
- **Recursos:** slides 1 a 5; `Avaliacao/Folha_do_Aluno.pdf`, já preenchida; `Codigo_Fonte` compactado.
- **Resultado esperado:** cada aluno sabe se vai ao plantão, sem que a turma precise saber.

### E2 — Onde o time treina? (T+15 a T+35, 20 min)

- **Docente:** compara opinião e parecer (3 min); acompanha a **AT01** (14 min); fecha com "por que corrigir, se a recomendação não muda?" (3 min).
- **Alunos:** acham o que falta num texto apressado; marcam as cinco peças num parecer de uma página; acham os dois problemas.
- **Recursos:** slides 6 a 11; `Atividades/Exemplo_de_Parecer.pdf`; `Atividades/Lista_do_Parecer.pdf`; caderno (AT01); Material Teórico, seções 2 a 6.
- **Resultado esperado:** a turma nomeia as cinco peças e liga o dado à recomendação.

### E3 — A minha segunda parte do parecer (T+35 a T+75, 40 min)

- **Docente:** mostra a pasta e a divisão das partes (3 min); acompanha a **AT02** (34 min), com atenção às casas vazias e aos dados sem fonte; confere as *branches* no site (3 min).
- **Alunos:** combinam o serviço e os números das fontes; cada um escreve a sua parte, responde à pergunta do docente e envia.
- **Recursos:** slides 12 a 17; `Codigo_Fonte/parecer`; Quadro de análise e `Links_da_Pesquisa.md`, da Aula 17; caderno (AT02 e AT07); Material Teórico, seções 4 a 7.
- **Resultado esperado:** as seis partes e a capa na nuvem, em três *branches*.

### E4 — Revisar e juntar o parecer (T+75 a T+110, 35 min)

- **Docente:** apresenta a Lista do Parecer (2 min); acompanha a **AT03** (30 min) e faz a pergunta individual do item D5; fecha com a pasta de um trio no projetor (3 min).
- **Alunos:** abrem o *pull request*, revisam em roda, respondem, corrigem e juntam os três.
- **Recursos:** slides 18 a 24; Lista do Parecer; caderno (AT03); Guia do Git, seções 33 a 38.
- **Resultado esperado:** a pasta `parecer` completa na `main`, com a capa na página.

### Intervalo (15 min, não letivo)

O slide 25 fica na tela.

### E5 — O painel (T+110 a T+140, 30 min)

- **Docente:** faz a **mediação**: apresenta as regras (2 min), controla o tempo das exposições, conduz o debate com os cartões (8 min) e resume as conclusões (3 min).
- **Alunos:** preparam quatro frases (5 min); uma pessoa de cada trio expõe em até 1 min 30 (12 min, até 8 trios); os outros escrevem uma pergunta.
- **Recursos:** slides 26 a 29; `Atividades/Cartoes_do_Painel.pdf`; caderno (AT04); Material Teórico, seção 9.
- **Resultado esperado:** a turma percebe que cenários diferentes levam a recomendações diferentes, e que as duas podem estar certas.

### E6 — O acordo de trabalho (T+140 a T+160, 20 min)

- **Docente:** compara um combinado vago e um que dá para conferir (2 min); acompanha a **AT05** (16 min); fecha com "qual foi o mais difícil de combinar?" (2 min).
- **Alunos:** classificam cinco combinados, escrevem os seus e assinam no *pull request*.
- **Recursos:** slides 30 a 34; `Codigo_Fonte/acordo_de_trabalho.md`; caderno (AT05); Material Teórico, seções 10 e 11.
- **Resultado esperado:** o acordo na `main` de cada trio, com "Li e concordo" de todos.

### E7 — Plantão de recuperação e desafio (T+160 a T+205, 45 min)

- **Docente:** abre a **AT06** para a turma (3 min); conduz o **plantão** com quem tem critério a recuperar (40 min, Critérios, seção 7); avisa o fim (2 min).
- **Alunos no plantão:** fazem a parte marcada da recuperação, explicam ao docente e completam o plano de estudos.
- **Os outros alunos:** fazem as fases do Campeonato da escola, no próprio ritmo.
- **Recursos:** slides 35 a 40; as recuperações das SA1 a SA4; `Codigo_Fonte/AT06_Campeonato`; caderno (AT06).
- **Resultado esperado:** cada aluno do plantão sai com um critério recuperado **ou** com o plano de estudos escrito.

### E8 — O fechamento da unidade (T+205 a T+225, 20 min)

- **Docente:** conduz a **autoavaliação da UC** (10 min); percorre a linha do tempo com a turma (5 min); mostra o que continua em Programação Back-End e em Projetos de Software (5 min). Recolhe a autoavaliação e a última folha do caderno.
- **Alunos:** preenchem a autoavaliação sozinhos; dizem o programa de que têm mais orgulho.
- **Recursos:** slides 41 a 48; `Atividades/Autoavaliacao_da_UC.pdf`; caderno (última folha); Material Teórico, seções 12 a 14.
- **Resultado esperado:** o docente tem o que precisa para fechar os registros da SA4 e da UC.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 16 seções curtas:

1. o último passo do caso;
2. o que é um parecer;
3. as cinco peças;
4. comparar de verdade;
5. do dado para a recomendação;
6. citar a fonte;
7. o parecer mora no repositório;
8. revisar um texto em equipe;
9. o painel;
10. o acordo de trabalho;
11. assinar no *pull request*;
12. a unidade em uma página;
13. recuperar é treinar o que faltou;
14. o que vem depois;
15. indústria;
16. resumo, palavras novas e verificação.

**Guias das ferramentas:** nenhuma seção nova. A aula usa o Guia do Git, seções 30 a 46.

**Apresentação:** `Apresentacao.pptx`, 48 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** mostram os dois problemas do exemplo, um parecer pronto nem as soluções do desafio.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio, no computador do projetor, na abertura da AT06. O caminho do *pull request* já foi demonstrado na Aula 18. |
| Como criar o projeto | O projeto vem pronto: `Codigo_Fonte/AT06_Campeonato`. |
| Passo a passo | Guia do Docente, seção 3, E7. |
| Código-fonte completo | Abaixo, o ponto de partida das fases; a solução está em `Material_do_Docente/Gabaritos/Codigo/AT06_Campeonato_solucao`. |
| Explicação do código | O programa lê `jogos.csv`, confere cada fase sozinho e mostra a tabela. O aluno completa três métodos e cria o quarto. |
| Resultado esperado | A cada fase pronta, `ainda não` vira `confere`. |
| Exemplos de entrada e saída | Abaixo. |
| Possíveis erros e correção | Aproveitamento sempre 0: divisão entre inteiros. `FormatException`: o laço começou no cabeçalho. Mais casos no Gabarito, seção 6. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

O que o aluno recebe na fase 1:

```csharp
// FASE 1 (SA1, contas): pontos feitos ÷ pontos possíveis × 100. Cada jogo vale PontosDaVitoria.
// Exemplo: 4 pontos em 3 jogos. Possíveis: 9. Aproveitamento: 44,4.
double Aproveitamento(int pontos, int jogos)
{
    return 0;
}
```

A tela do ponto de partida:

```text
CAMPEONATO DA ESCOLA
Fase 1 - aproveitamento: ainda não
Fase 2 - pontos de um jogo: ainda não
Fase 3 - pontos do time: ainda não
Time        Pontos  Aproveitamento
Corujas          0           0,0 %
Falcões          0           0,0 %
Lobos            0           0,0 %
Tubarões         0           0,0 %
```

A tela com as três primeiras fases prontas:

```text
CAMPEONATO DA ESCOLA
Fase 1 - aproveitamento: confere
Fase 2 - pontos de um jogo: confere
Fase 3 - pontos do time: confere
Time        Pontos  Aproveitamento
Corujas          1          11,1 %
Falcões          7          77,8 %
Lobos            5          55,6 %
Tubarões         3          33,3 %
```

**Validação técnica (24/12/2026):**

- 19 programas foram compilados e executados com o .NET SDK 10.0.100: o campeonato no ponto de partida, em cada fase e resolvido; **seis erros prováveis**, para saber o que cada um mostra na tela; o estoque e a nota do lanche, da recuperação, com as resoluções erradas.
- O caminho do parecer (AT02, AT03 e AT05) foi executado com três cópias do repositório, uma por pessoa, a partir de onde a Aula 19 terminou. Os três *pull requests* foram simulados com junções no servidor local: **não houve conflito**, e os três computadores terminaram com as seis partes, a capa e o acordo.
- Foram executados também: a *branch* que só está na nuvem, a que nunca existiu e o grupo de quatro.
- O conflito da recuperação foi feito a partir do arquivo `.bundle`, sem internet, do `git clone` ao commit de mesclagem.
- As quatro fases do desafio foram gravadas num repositório local, com a *branch* `mostra-lider`.
- A capa: a exibição do `README.md` de uma pasta, embaixo da lista de arquivos, foi conferida numa página pública do GitHub.

**Não testado nesta aula:**

- o caminho no site (abrir, comentar e juntar um *pull request*) não foi repetido. É o mesmo das Aulas 18 e 19, testado em 24/12/2026 num repositório privado;
- **Approve** com uma segunda conta (o mesmo limite das Aulas 18 e 19);
- o GitHub, a Atlassian e a Microsoft na rede da escola.

**Pendente (PEN-05):** conferir no laboratório, **antes da aula**, o acesso aos três sites. **Na véspera**, abrir as três páginas de preço: os números podem ter mudado.

## F. Atividades

`Atividades/Atividades_Aula_020.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação: onde o time treina? (trio, no papel) | 14 min |
| AT02 | Prática: a minha segunda parte do parecer (individual, no repositório do trio) | 34 min |
| AT03 | **Desafio profissional da SA4:** revisar e juntar o parecer (trio, cada um no seu computador) | 30 min |
| AT04 | Em equipe: o painel, três serviços e um cenário por trio (a turma toda) | 30 min |
| AT05 | Em equipe: o acordo de trabalho (trio) | 16 min |
| AT06 | Complementar, durante o plantão: o Campeonato da escola (individual ou dupla) | 40 min |
| AT07 | Apoio, para alunos com dificuldade: a parte do parecer, frase por frase | O mesmo da AT02 |

Anexos:

- a pasta `Codigo_Fonte/` (o começo do parecer e do acordo, e o campeonato);
- `Atividades/Exemplo_de_Parecer.pdf`, 1 página, para a AT01;
- `Atividades/Lista_do_Parecer.pdf`, 1 página, fica na mesa;
- `Atividades/Cartoes_do_Painel.pdf`, 6 cartões por folha;
- `Atividades/Acordo_de_Trabalho.pdf`, 1 página, para a aula sem internet;
- `Atividades/Autoavaliacao_da_UC.md` (e PDF), 2 páginas;
- a última folha do caderno: "Confira o parecer" e o semáforo.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_020.md`. Como está na linha LOG-A020 do plano de ensino: **somativa da SA4, recuperação paralela e autoavaliação da UC**.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Parecer técnico (LOG-CB09), **LOG-SA4-CR03** | Dicotômico, **registrado hoje** | Relatório com a lista D1 a D5 (MSEP p. 127-133) | A pasta `parecer` na `main` e uma pergunta a cada aluno |
| *Pull request* (LOG-CB14), **LOG-SA4-CR01** | Dicotômico, última oportunidade na aula | Lista P1 a P5, da Aula 18 | O *pull request* da AT03 |
| Conflito (LOG-CB14 e CB13), **LOG-SA4-CR02** | Dicotômico, só na recuperação | Lista M1 a M5, da Aula 19 | O conflito do estoque |
| Revisão de código (LOG-CB11), **LOG-SA4-CR04** | Gradual, **nível final** | Rubrica da Aula 18 | A melhor revisão de código |
| Inteligência emocional (LOG-CS03), **LOG-SA4-CR05** | Gradual, **quarta observação e nível final** | Ficha de observação e rubrica (Critérios, seção 5) | Anotações das Aulas 17 a 20 |
| Critérios das SA1 a SA4 ainda não atingidos | **Recuperação paralela** | Os materiais de recuperação de cada SA | O que o aluno faz e explica no plantão |
| Percepção do aluno | Autoavaliação da UC, sem nota | `Autoavaliacao_da_UC` (MSEP p. 129) | A folha preenchida |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PC p. 69; PEN-04). Este material não define nota mínima, nível mínimo nem data da recuperação. Os pesos das quatro SAs são os do plano de ensino aprovado.

### Decisões propostas na v0.1 (aprovadas em 24/12/2026)

1. **O parecer é ensinado com um exemplo do time**, de uma página, com dois problemas plantados. Achar o erro ensina a conferir.
2. **O parecer continua nas *branches* da Aula 19.** A pessoa 1 compara, a 2 recomenda, a 3 cuida das fontes e da capa. Um arquivo por pessoa: não há conflito.
3. **O CR03 tem quatro itens do trio e um individual (D5).** O parecer é da equipe, mas cada aluno precisa mostrar que sabe de onde veio o dado.
4. **A qualidade da recomendação não entra no critério.** O texto aprovado fala em comparar e citar fontes. O resto vira comentário.
5. **O painel temático segue a MSEP p. 123**, com a mediação do docente, 1 min 30 por trio e perguntas escritas. Não há critério de oratória.
6. **O acordo é assinado com um comentário no *pull request*.** Fica registrado quem leu e com qual texto.
7. **O plantão usa os materiais que já existem** para as SA1, SA2 e SA3, e um novo para a SA4, a cantina do time.
8. **No plantão, até dois critérios por aluno.** O resto vai para um plano de estudos escrito com ele.
9. **A Folha do Aluno é individual e discreta.** Entregue virada, sem lista projetada.
10. **O desafio complementar resume a UC:** um programa, quatro fases, uma para cada SA. O programa confere sozinho, para o docente ficar livre para o plantão.
11. **A rubrica do CR05 foi escrita agora**, no estilo das rubricas aprovadas nas SAs anteriores. O nível é o que se repete.
12. **A revisão do parecer não conta para o CR04**, que fala de código limpo.
13. **Níveis 1 e 2 entram na recuperação**, como foi aprovado na SA3.
14. **A UC termina olhando para a frente:** o que continua em Programação Back-End e em Projetos de Software, com as páginas do PC.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a preparação, com o tempo de cada tarefa;
    - o passo a passo de cada atividade, com as perguntas para fazer à turma;
    - como conduzir o painel e o plantão;
    - a aula sem internet, o que encurtar e o registro.
- `Gabaritos/Gabarito_Aula_020.md` — respostas de todas as atividades e da recuperação da SA4, com as saídas reais.
- `Gabaritos/Parecer_Exemplo/` — um parecer completo, para a carta 1, e um acordo de trabalho.
- `Gabaritos/Codigo/` — o campeonato, o estoque e a nota do lanche resolvidos.
- `../Avaliacao/`:
    - critérios e instrumentos da aula e o registro final da UC;
    - `Folha_do_Aluno.pdf`, com os 23 critérios da UC e o plano de estudos, em branco;
    - `Recuperacao_SA4_Cantina.md` (e PDF) e a pasta `Recuperacao_SA4`, para quem vai recuperar.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha LOG-A020 do plano de ensino aprovado: LOG-CB14 e CB09; socioemocional LOG-CS03; 7.2 e 7.3 (PC p. 29-30). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Estudo de caso (p. 116-117), painel temático (p. 123), avaliação (p. 125, 127-133), plano de aula (p. 143), mediação (p. 152), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 30). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: a Parte B da AT02 e o plantão com mais de oito alunos. O Guia do Docente diz o que encurtar em cada caso. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com um parecer do time do começo ao fim. |
| Existem exemplos práticos? | Sim: o parecer das quadras, os combinados do time e o campeonato da escola. |
| Existem atividades contextualizadas? | Sim: o parecer para a direção da Metalúrgica Horizonte (fictícia) e o painel. |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 24/12/2026. Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: LOG-SA4-CR01 a CR05, com listas e rubricas, e o registro final da UC. |
| Existem instrumentos de avaliação? | Sim: relatório com lista de verificação, ficha de observação, rubricas, autoavaliação e registro. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 24/12/2026. Livro do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: um exemplo curto antes do texto da empresa; frases começadas (AT07); desafio em fases. |
| Possui conexão com as aulas anteriores? | Sim: o Quadro da Aula 17, o fluxo da Aula 18, o rascunho da Aula 19 e as recuperações das Aulas 4, 8 e 16. |
| Está registrada no cronograma? | Sim, LOG-A020 no cronograma mestre (ENC-0096, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 24/12/2026 | Primeira versão completa, enviada para validação. Feita no molde das aulas anteriores, por orientação do docente. |
| v0.1 | 24/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
