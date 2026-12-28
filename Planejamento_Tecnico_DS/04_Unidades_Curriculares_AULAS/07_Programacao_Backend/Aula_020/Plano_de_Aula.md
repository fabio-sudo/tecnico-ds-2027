
# BE-A020 — GET: listar e buscar ordens

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 28/12/2026 · **Validação:** aprovada pelo docente responsável em 28/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA4, aprovada em 24/12/2026.
> - BE-A001 a BE-A019 v0.1, aprovadas entre 25 e 28/12/2026.
> - A decisão do docente em 27/12/2026: seguir no Back-End, na ordem do plano de ensino.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula tem **duas frases**, uma para cada metade: "uma: achou ou 404; algumas: a lista, mesmo vazia" e "teste o certo e teste o errado";
> - a mesma ideia aparece quatro vezes: no **álbum de figurinhas**, no **quebra-cabeça** de papel, no **campeonato**, com o docente, e na **oficina**, em dupla;
> - no fim, uma dupla testa a API da outra.
>
> Empresa, máquinas, pessoas, times e ordens são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A020 |
| Número da aula | 20 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 2º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 25/08/2027 (quarta-feira) no cronograma mestre (ENC-0118). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). No mesmo cronograma, a Aula 21 é em 30/08/2027. |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 75 h das 195 h presenciais da UC |
| Tema | Listar as ordens, buscar por número, filtrar por status e responder 404 quando não existe |
| Situação de aprendizagem | BE-SA4 — API de ordens de serviço. **Aula 2 de 16 da SA** (Aula 20 da UC). Etapa 1. |
| Pré-requisitos | A tabela de rotas e o projeto da dupla (Aula 19); método, endereço, filtro e códigos (Aulas 13 a 16); `Where`, `ToList` e `First` (Aula 10); `enum` (Aula 4); Postman sem conta (Aula 14); *pull* e *push* em dupla (Aulas 18 a 20 de Lógica). |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51). Só é usado a partir da AT03. |
| Ferramentas | Visual Studio 2026 Community com o .NET 10 e a parte de web; Postman, sem conta; Terminal; Git e conta no GitHub; kit de tiras e caderno impressos. **Precisa de internet** só para o GitHub, na AT04; há um plano B. A confirmação dos softwares com a TI está pendente (PEN-05), e a das contas, também (PEN-10). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **escolher** entre pedir uma coisa pelo número e pedir algumas por um filtro;
- **decidir** quando a resposta é 404 e quando é 200 com lista vazia;
- **escrever** o método que procura uma pelo número e responde 404 quando não acha;
- **escrever** o filtro, que pode vir ou não no endereço;
- **seguir** um pedido, linha por linha, do endereço até o código da resposta;
- **testar** a rota com pedidos certos e com pedidos errados, no Postman;
- **guardar** os pedidos no projeto, com o que se espera de cada um;
- **conferir** a API de outra dupla pelo combinado e escrever um retorno que ajuda.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT12 | Desenvolver API (web services) para integração de dados entre plataformas | PC p. 48 | As rotas `GET` dos jogadores (AT03) e das ordens (AT04), testadas no Postman |
| BE-CT06 | Definir os elementos de entrada, processamento e saída para a programação da aplicação web | PC p. 48 | O que entra e o que sai em cada pedido (AT01); o caminho do pedido (AT02); a `ROTAS.md` completada (AT04) |

São as capacidades da linha BE-A020 do plano de ensino aprovado.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 3.2.1 | GET | PC p. 49 | Desenvolvido: a lista, a busca de uma e o filtro, no código |
| 3.3.1 | *Query parameters* | PC p. 49 | Desenvolvido: um filtro, que pode não vir |
| 3.6.2 | 2XX | PC p. 49 | Desenvolvido: 200, também com lista vazia; 204 como sinal de engano |
| 3.6.4 | 4XX | PC p. 49 | Desenvolvido: 404 pelo método, 404 pelo endereço e 400 automático |

**Fora do recorte de hoje:** receber dados e responder 201 (Aula 21); mudar e apagar (Aula 22); regras no serviço (Aula 23); dois filtros juntos, ordenação e páginas. O 400 aparece porque o *framework* responde sozinho; as mensagens de validação são da Aula 21.

### Capacidade socioemocional

**BE-CS01 — Demonstrar autogestão** (PC p. 49) é a capacidade da SA4. Hoje é o segundo dia de **fatos anotados**: quem cumpriu o que escreveu na Aula 19, quem atualiza o quadro antes de começar, quem avisa que vai atrasar. O nível parcial sai no fim da etapa, na Aula 25.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Raciocínio Lógico e Análise de Dados | Seguir o pedido lugar por lugar (AT02); comparar o esperado com o que veio (AT03 e AT05) |
| Relações Socioprofissionais | O revezamento na dupla (AT04) e o bilhete para a outra dupla (AT05) |
| Leitura e Comunicação | Dizer com clareza o que não deu, no trabalho e no código (E8) |
| Planejamento e Organização do Trabalho | Os três cartões do quadro (AT04) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT01: conversa e escrita rápidas | Dislexia ou dificuldade motora | A pessoa responde em voz alta, e a dupla escreve |
| AT02: recortar e mover tiras | Dificuldade motora | Kit já recortado; a pessoa dita a letra, e outra move |
| AT02: nove tiras de uma vez | Atenção ou organização | Começar só com as seis certas; as três extras entram depois |
| Tiras com letra de código | Baixa visão | Imprimir o kit em A3; no editor, **Ctrl** e roda do mouse; Lupa do Windows |
| Códigos por cor, no Postman | Daltonismo | Ler sempre o **número** do código, e não a cor |
| AT03: digitar os dois métodos | Dificuldade motora, ou ritmo diferente | A AT07: o código quase pronto, com linhas para escolher |
| AT05: ir à mesa de outra dupla | Mobilidade ou ansiedade | A outra dupla vem até a mesa; o bilhete substitui a conversa |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico; o recorte do kit usa tesoura.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Responder 404 no lugar de um vazio é **usabilidade** para quem faz a tela.
    - Não cair quando o número não existe é **robustez**.
    - Testar também o pedido errado é **qualidade**.
- **Na indústria:** quem testa uma API usa o contrato, sem abrir o código. É o que a outra dupla faz na AT05.
- **Na oficina da Horizonte:** o supervisor quer ver só as ordens abertas. Quando não houver nenhuma, a tela tem de dizer isso, e não mostrar um erro.

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 48 a 51 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Função F1 | PC p. 13 |
| Elementos do plano de aula | MSEP p. 143 |
| Projeto: etapas, entregas em prazos espaçados e redirecionamento | MSEP p. 118-119 |
| Demonstração, atividade prática e trabalho em grupo | MSEP p. 120-121 |
| Estratégia desafiadora | MSEP p. 137 |
| Função formativa da avaliação | MSEP p. 125 |
| Instrumentos: ficha de observação, portfólio e autoavaliação | MSEP p. 127, 128 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Diagnóstico e mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E4 e E5.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+15 | 15 | O caminho de hoje (1); a dúvida da Aula 19 (4); só os tornos (4); os cartões (3); as duplas (3) | Exposição dialogada |
| E2 | T+15 a T+35 | 20 | AT01: sozinho (5), em dupla (8), a turma (7) | Atividade em dupla |
| E3 | T+35 a T+65 | 30 | AT02: as peças novas (8), montar (9), o caminho (8), a turma (5) | **Demonstração**; atividade em dupla |
| E4 | T+65 a T+95 | 30 | AT03: a lista (12) e a busca de um (18) | **Atividade prática guiada** |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+95 a T+120 | 25 | AT03: o filtro (15) e os pedidos no `.http` (10) | **Atividade prática guiada** |
| E6 | T+120 a T+185 | 65 | AT04: combinar (5), Parte A (24), Parte B (16), Parte C (14), Parte D (6) | Atividade prática, em dupla |
| E7 | T+185 a T+210 | 25 | AT05: trocar (2), testar (12), corrigir (8), conferir (3) | Trabalho em grupo |
| E8 | T+210 a T+225 | 15 | O que já funciona (2); um "não achei" bem dito (3); a próxima aula (2); antes de sair (8) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 15 + 20 + 30 + 30 + 25 + 65 + 25 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- retomada (E1): 15 min;
- papel (E2 e E3): 50 min;
- prática guiada, individual (E4 e E5): 55 min;
- prática em dupla, no projeto (E6): 65 min;
- teste entre duplas (E7): 25 min;
- fechamento (E8): 15 min.

### E1 — Retomada (T+0 a T+15, 15 min)

- **Docente:** retoma a frase do semáforo que teve mais vermelhos na Aula 19; faz a votação dos tornos; mostra as três linhas da `ROTAS.md` que mudam hoje; pergunta pelos novos planos.
- **Alunos:** votam e explicam; sentam em dupla; dizem se o combinado aconteceu.
- **Recursos:** slides 1 a 5.
- **Resultado esperado:** a turma lembra o caminho e o filtro, e sabe o que entrega hoje.

### E2 — O álbum de figurinhas (T+15 a T+35, 20 min)

- **Docente:** aplica a **AT01**; conta quantas duplas puseram 404 no Amarelo; conduz a conversa entre as duas respostas.
- **Alunos:** respondem cinco mensagens em português; transformam cada uma em pedido, código e corpo.
- **Recursos:** slides 6 a 10; caderno (AT01).
- **Resultado esperado:** a turma completa a frase: uma, achou ou 404; algumas, a lista, mesmo vazia.

### E3 — O quebra-cabeça do método (T+35 a T+65, 30 min)

- **Docente:** apresenta as três peças novas; acompanha a **AT02** com perguntas; só mostra o método montado no fim.
- **Alunos:** montam o método com seis tiras; dizem por que três não servem; seguem três pedidos, lugar por lugar.
- **Recursos:** slides 11 a 17; `Atividades/Kit_do_Metodo_AT02.pdf`; caderno (AT02).
- **Resultado esperado:** todos sabem apontar onde nasce o 404.

### E4 — Os jogadores do campeonato, Partes A e B (T+65 a T+95, 30 min)

- **Docente:** acompanha a **AT03**; cobra o palpite escrito; conduz o experimento sem o `if`.
- **Alunos:** criam o `JogadoresController`; copiam o método do tabuleiro; testam quatro pedidos; veem o 204 e desfazem o experimento.
- **Recursos:** slides 18 a 24; Visual Studio; Postman; pasta `AT03_ParaCopiar`; caderno (AT03).
- **Resultado esperado:** 200 no 3 e 404 no 99, na tela de cada pessoa.

### Intervalo (15 min, não letivo)

O slide 25 fica na tela. É a hora de entregar o Material Teórico e a AT07 a quem precisar.

### E5 — Os jogadores do campeonato, Partes C e D (T+95 a T+120, 25 min)

- **Docente:** pede o voto antes do pedido com filtro; mostra o filtro pronto; confere os pedidos guardados.
- **Alunos:** descobrem que o filtro sem código é ignorado; escrevem o filtro; testam cinco pedidos; guardam cinco no `.http`.
- **Recursos:** slides 26 a 32; Visual Studio; Postman; caderno (AT03).
- **Resultado esperado:** cinco pedidos no projeto, cada um com o que se espera.

### E6 — As ordens da oficina (T+120 a T+185, 65 min)

- **Docente:** acompanha a **AT04** com os três marcos de tempo; anota fatos de autogestão; mostra o `push` recusado quando ele acontecer.
- **Alunos:** a Pessoa 1 faz a lista e a busca; a Pessoa 2, o filtro; os dois, ao mesmo tempo, os pedidos e os papéis; por fim, conferem no outro computador.
- **Recursos:** slides 33 a 41; Visual Studio; Postman; Terminal; GitHub; pasta `AT04_ParaCopiar`; caderno (AT04).
- **Resultado esperado:** três rotas prontas, com *commit* das duas pessoas.

### E7 — A outra dupla testa (T+185 a T+210, 25 min)

- **Docente:** forma os pares de duplas na **AT05**; confere a lista B1 a B6; pede a cada dupla a ordem 99.
- **Alunos:** escrevem o esperado de oito pedidos; testam a API da outra dupla, sem abrir o código; escrevem um bilhete; corrigem a própria API.
- **Recursos:** slides 42 a 45; Postman; caderno (AT05).
- **Resultado esperado:** a coleção de pedidos conferida por outra pessoa: a segunda peça do portfólio.

### E8 — Fechamento (T+210 a T+225, 15 min)

- **Docente:** mostra o que já funciona; ouve duas situações; anuncia a Aula 21; recolhe as folhas.
- **Alunos:** marcam o semáforo; respondem aos filmes; dizem se fizeram o que tinham escrito; desligam os servidores e saem das contas.
- **Recursos:** slides 46 a 50; caderno (fechamento).
- **Resultado esperado:** o docente sabe por onde começar a Aula 21 e o que cada dupla deve.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 16 seções curtas:

1. abrir um jogo ou filtrar a loja;
2. uma ou algumas;
3. o número que vem no endereço;
4. procurar uma;
5. a interrogação;
6. o 404 é trabalho seu;
7. separar algumas;
8. um exemplo inteiro;
9. o status só aceita três palavras;
10. os códigos de hoje;
11. teste o certo e teste o errado;
12. quando aparece um erro;
13. dois no mesmo projeto;
14. para ir além: `lider` ou `{id}`;
15. palavras novas;
16. confira o que você aprendeu.

O exemplo inteiro é de uma coleção de jogos. As atividades são de um campeonato e da oficina. Assim, o material ajuda sem dar a resposta. **Entregue no intervalo**, depois da Parte B da AT03.

**Apresentação:** `Apresentacao.pptx`, 50 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Os slides 9, 10, 17, 21, 23, 27, 30 e 46 mostram respostas: só projete na conferência.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides, **depois da aula**.
- As demais respostas ficam nas anotações e no gabarito.

**Guias das ferramentas:** os do Visual Studio e do Git são os mesmos de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança. As telas do Postman estão no Guia do Docente, seção 4.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10 e a parte de web, Postman sem conta, Terminal e GitHub. |
| Como criar o projeto | Não se cria projeto hoje: usam-se o do campeonato e o da oficina, da Aula 19. Quem não tem copia a pasta pronta. |
| Passo a passo | Guia do Docente, seção 4 (o Postman) e seção 5, E3 a E6. |
| Código-fonte completo | `Material_do_Docente/Gabaritos/Codigo/`: um projeto para cada atividade (AT03, AT04, AT06 e AT07). |
| Explicação do código | Material Teórico, seções 3 a 8; Guia do Docente, seção 2. |
| Resultado esperado | A API lista, busca e filtra as ordens, e responde 404 e 400 quando é o caso. |
| Exemplos de entrada e saída | A entrada é o pedido. As saídas estão abaixo. |
| Possíveis erros e correção | Gabarito, seções 4 e 5; Material Teórico, seção 12; Guia do Docente, seção 7. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

Os dois métodos do `OrdensController`, no fim da AT04:

```csharp
[HttpGet]
public List<OrdemDeServico> Listar(StatusDaOrdem? status)
{
    if (status == null)
    {
        return ordens;
    }

    return ordens.Where(ordem => ordem.Status == status).ToList();
}

[HttpGet("{numero}")]
public ActionResult<OrdemDeServico> Buscar(int numero)
{
    OrdemDeServico? achada = ordens.FirstOrDefault(ordem => ordem.Numero == numero);

    if (achada == null)
    {
        return NotFound();
    }

    return Ok(achada);
}
```

O que a API da oficina respondeu, na execução real de 28/12/2026:

| O pedido | A resposta |
|---|---|
| `GET /api/ordens` | 200 e as oito ordens |
| `GET /api/ordens/12` | 200 e a ordem da PRENSA-11 |
| `GET /api/ordens/99` | 404, com corpo |
| `GET /api/ordens/abc` | 400: `The value 'abc' is not valid.` |
| `GET /api/ordens?status=Aberta` | 200 e quatro ordens |
| `GET /api/ordens?status=Banana` | 400: `The value 'Banana' is not valid.` |
| `GET /api/ordem/12` | 404, sem corpo |

**Validação técnica (28/12/2026):**

- Todos os projetos do gabarito, o da AT07, o exemplo do Material Teórico e o plano B foram compilados e executados com o .NET SDK 10.0.100. Os pedidos das atividades foram enviados e as respostas, conferidas (`_fontes/codigo_be_a020.py`).
- As telas são do **Postman de verdade**, sem conta (`_fontes/capturas_be_a020.py`).
- Os erros comuns foram provocados de propósito, e as mensagens do gabarito foram copiadas da tela.
- O revezamento da AT04 foi executado inteiro, com duas pessoas fictícias e uma pasta no lugar do GitHub, com o `push` recusado e a correção.
- As telas em texto foram comparadas, linha por linha, com as execuções (`_fontes/confere_textos_be.py`).

**Não testado:**

- o `pull` e o `push` desta aula pelo **site** do GitHub: o caminho foi testado nas Aulas 15 a 19 de Lógica;
- o botão "Enviar solicitação" do arquivo `.http`, no Visual Studio;
- a edição Community do Visual Studio;
- o laboratório e a rede da escola;
- os tempos com uma turma real.

**Pendente:** conferir no laboratório o Postman sem conta e o acesso ao GitHub (PEN-05), e as contas dos alunos (PEN-10), **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_020.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Individual, depois em dupla: o álbum de figurinhas (papel) | 20 min |
| AT02 | Em dupla: o quebra-cabeça do método (kit de tiras) | 30 min |
| AT03 | Prática guiada, individual: os jogadores do campeonato (Visual Studio e Postman) | 55 min (30 + 25) |
| AT04 | Prática em dupla: as ordens da oficina (Visual Studio, Postman e GitHub) | 65 min |
| AT05 | Em duas duplas: a outra dupla testa (Postman) | 25 min |
| AT06 | Complementar, para quem terminar antes: só os tornos | 20 min |
| AT07 | Apoio, para alunos com dificuldade: complete o *controller* | 25 min, no lugar das Partes B e C da AT03 |

**Atividade não presencial:** nenhuma começa hoje. A BE-NP2b, a coleção de testes, é entre as Aulas 22 e 25. Os pedidos guardados hoje no `.http` são o começo dela.

Anexos:

- `Atividades/Kit_do_Metodo_AT02.pdf` (2 folhas por dupla);
- a pasta `Codigo_Fonte/`, com o que não vale a pena digitar;
- as tabelas, as listas de verificação e a página de fechamento, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_020.md`. A avaliação é **formativa**, como está na linha BE-A020 do plano de ensino. Nenhum critério da SA4 é fechado hoje.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Rotas `GET` testadas no Postman (BE-CT12): parte do BE-SA4-CR01 | Formativa, em dupla; **segunda peça do portfólio** (MSEP p. 128) | Lista B1 a B6, depois do teste de outra dupla | `ApiDaOficina.http` e o projeto no GitHub |
| A tabela de rotas de acordo com a API (BE-CT06): parte do BE-SA4-CR02 | Formativa, em dupla | Lista B1 a B6, itens B3 e B5 | `ROTAS.md` |
| Autogestão (BE-CS01): parte do BE-SA4-CR08 | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127), a da Aula 19 | Fatos anotados |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página de fechamento do caderno |

**Recuperação:** contínua. Cada etapa é revista antes da seguinte (Critérios, seção 5; MSEP p. 157).

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 28/12/2026)

1. **A diferença entre 404 e lista vazia vem antes do código,** com um álbum de figurinhas. É o centro da aula.
2. **O método é montado em papel** antes de ser digitado. O tabuleiro fica na mesa e serve de cola na AT03.
3. **O treino é individual, no campeonato; o projeto é em dupla, na oficina.** É o mesmo desenho da Aula 19.
4. **Um filtro só, no mesmo método da lista.** Dois métodos `[HttpGet]` iguais dão erro.
5. **O `FirstOrDefault`, com o teste do `null`, é a novidade do código.** O `First` é da Aula 10; hoje a turma vê por que ele não serve para uma API.
6. **O engano do 204 é provocado de propósito.** A turma vê que compilar não é funcionar.
7. **O status errado dá 400 porque é um `enum`.** O time que não existe dá lista vazia, porque é um texto. A turma compara os dois.
8. **O filtro diferencia maiúscula no time.** Tratar isso no código fica fora da aula.
9. **Os pedidos são guardados no arquivo `.http`,** sem conta no Postman (decisão do docente na Aula 14).
10. **Quem foi a Pessoa 2 na Aula 19 digita primeiro.** As Partes A e B são em revezamento; a C é ao mesmo tempo, em arquivos diferentes.
11. **A API é conferida por outra dupla,** pelo combinado, sem abrir o código.
12. **Os dados das ordens já vêm prontos,** em `Ordens.txt`: oito ordens, com duas iguais de propósito, para a Aula 22.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática, o assunto em uma página e a preparação;
    - o Postman, passo a passo, com telas reais;
    - o passo a passo de cada atividade, o registro e os problemas de laboratório.
- `Gabaritos/Gabarito_Aula_020.md` — respostas de todas as atividades e do Material Teórico.
- `Gabaritos/Codigo/` — os projetos prontos.
- `Plano_B/` — testar sem o Postman, o projeto pronto para quem se atrasou e o trabalho sem internet ou sem conta.
- `../Avaliacao/` — critérios e instrumentos da aula, com a recuperação e o registro.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A020 do plano de ensino aprovado: BE-CT06 e BE-CT12 (PC p. 48); 3.2.1, 3.3.1, 3.6.2 e 3.6.4 (PC p. 49). BE-CS01 (PC p. 49). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Projeto (p. 118-119), estratégias (p. 120-121), avaliação (p. 125, 127, 128, 129 e 129-133), estratégia desafiadora (p. 137), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 49). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: montar o método (AT02), a Parte A da AT04 e a troca de mesas (AT05). Se faltar tempo, há uma ordem de cortes no plano B, seção 5. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 16 seções e figuras. |
| Existem exemplos práticos? | Sim: quatro projetos no gabarito, o exemplo dos jogos e o plano B, todos funcionando. |
| Existem atividades contextualizadas? | Sim: o álbum de figurinhas, o campeonato, a coleção de jogos e a oficina da Horizonte. |
| Os exemplos de código estão corretos? | Sim: compilados e executados em 28/12/2026 (seção E). A conferência no laboratório está pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a lista B1 a B6 e a rubrica do BE-SA4-CR08, da Aula 19. |
| Existem instrumentos de avaliação? | Sim: lista de verificação, ficha de observação, portfólio, semáforo e registro. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 27 e 28/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: o papel antes da tela, uma rota por vez, a mesma ideia quatro vezes; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: a tabela de rotas e os dois projetos da Aula 19, o Postman da Aula 14, os códigos da Aula 15, os endereços da Aula 16 e as consultas da Aula 10. |
| Está registrada no cronograma? | Sim, BE-A020 no cronograma mestre (ENC-0118, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 28/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 28/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
