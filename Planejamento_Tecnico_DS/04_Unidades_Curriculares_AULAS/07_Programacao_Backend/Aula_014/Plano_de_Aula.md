# BE-A014 — Ver, criar, trocar e apagar: os métodos HTTP

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 27/12/2026 · **Validação:** aprovada pelo docente responsável em 27/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA3, aprovada em 24/12/2026.
> - BE-A001 a BE-A013 v0.1, aprovadas entre 25 e 26/12/2026.
> - Duas escolhas do docente em 27/12/2026: usar o **Postman sem conta** e guardar os pedidos **num arquivo `.http`**.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - os seis métodos aparecem primeiro **em papel, na secretaria de um campeonato**; depois, no Postman; por fim, num arquivo do projeto;
> - **ninguém digita C\#**: a API vem pronta, e o trabalho é conversar com ela;
> - a API **explica cada erro em português**: ler a resposta é parte da aula;
> - sai hoje a pesquisa em casa sobre frameworks, com a primeira linha feita junto.
>
> Empresa, pessoas, times e dados das atividades são **fictícios**, criados para fins didáticos. Os frameworks da pesquisa e as páginas deles são reais.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A014 |
| Número da aula | 14 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 2º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 04/08/2027 (quarta-feira) no cronograma mestre (ENC-0103). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). No mesmo cronograma, a Aula 15 é em 09/08/2027 e a Aula 17, em 16/08/2027. |
| Modalidade | Presencial. **Hoje é entregue a atividade não presencial BE-NP2a (5 h)**, conferida na Aula 17. |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 52,5 h das 195 h presenciais da UC |
| Tema | Métodos HTTP e parâmetros: conversando com uma API pronta |
| Situação de aprendizagem | BE-SA3 — Qual framework a Horizonte deve adotar? **Aula 2 de 6 da SA** (Aula 14 da UC): Etapa 2, explorar uma API pronta (BE-SA3, seção 13). |
| Pré-requisitos | O caminho de um pedido (Aula 13), JSON (Aula 11) e o envio ao repositório com o Git. |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10 e a parte de web; **Postman, sem conta**; navegador; Git; caderno, kit e roteiro impressos. **Internet só na E7** (pesquisa) e no `git push`. A confirmação dos softwares com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **escolher** o método certo para ver, criar, trocar um pedaço, trocar tudo, apagar e perguntar o que pode;
- **enviar** pedidos no Postman e ler o código e o corpo da resposta;
- **dizer** se o dado vai no caminho, na query ou no corpo, e por quê;
- **explicar** a diferença entre `PATCH` e `PUT`, com o que acontece com os campos que não vieram;
- **separar**, no papel, a entrada, o processamento e a saída de um pedido;
- **guardar** um pedido de cada método num arquivo do projeto;
- **anotar** um dado de framework com o endereço e o dia da página oficial.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT04 | Identificar as características de programação back-end em ambiente web | PC p. 48 | A secretaria que só faz o que o pedido diz (AT02); os pedidos à API pronta (AT03 a AT05) |
| BE-CT06 | Definir os elementos de entrada, processamento e saída para a programação da aplicação web | PC p. 48 | Método, endereço e corpo na entrada; código e corpo na saída (AT02, AT04 e AT05); a folha individual (AT06) |

São as capacidades da linha BE-A014 do plano de ensino aprovado. A AT01 retoma, sem ensinar de novo, a BE-CT01 (PC p. 48). A BE-NP2a, fora da aula, desenvolve BE-CT08 — "Definir os frameworks a serem utilizados no desenvolvimento da aplicação web" (PC p. 48) — e BE-CS04 (PC p. 49).

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 3.2 | Métodos HTTP | PC p. 48 | Desenvolvido: o que o método diz ao servidor |
| 3.2.1 a 3.2.6 | GET, POST, PUT, DELETE, PATCH, OPTIONS | PC p. 49 | Desenvolvidos: os seis, com o papel, no Postman e no arquivo |
| 3.3 | Tipos de passagem de parâmetros | PC p. 49 | Desenvolvido: caminho, query e corpo |
| 3.3.1 | *Query parameters* | PC p. 49 | Desenvolvido: um filtro, dois filtros e filtro sem ninguém |
| 3.3.2 | *Body parameters* | PC p. 49 | Desenvolvido: a ficha inteira e só um pedaço, em JSON |
| 5.2.2 | Postman | PC p. 50 | Iniciado: enviar pedidos e ler respostas. A documentação de API é da Aula 25 |

**Fora do recorte de hoje:** as famílias de códigos e os cabeçalhos (Aula 15); REST e XML (Aula 16); escrever uma API (Aulas 17 e 20); quem pode pedir o quê (Aulas 48 e 49). Os códigos 200, 201, 204, 400, 404, 405 e 415 e a linha `Content-Type` aparecem porque estão na tela, sem estudo próprio. A figura da AT07, sobre repetir um pedido, é só para quem terminar antes.

### Capacidade socioemocional

**BE-CS04 — Demonstrar autonomia** (PC p. 49) é a capacidade da SA3. Hoje é a **segunda observação, sem nível**. A regra dos três da Aula 13 ganha uma fonte nova: a mensagem de erro da própria API. O nível do BE-SA3-CR05 é registrado na Aula 18.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Leitura e Comunicação | Escrever um pedido que o outro entende sem adivinhar (AT02); ler o arquivo de outra dupla (AT05) |
| Raciocínio Lógico e Análise de Dados | Prever como a ficha vai ficar antes de enviar (AT04, Parte B); filtrar uma lista (AT03) |
| Planejamento e Organização do Trabalho | Planejar no papel antes de escrever no arquivo (AT05 e AT06); marcar dia e lugar da pesquisa (BE-NP2a) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: recortar e manusear fichas | Dificuldade motora | Fichas e cartões já recortados; o papel de cliente ou de conferência |
| AT02: ler em voz alta | Ansiedade, gagueira ou timidez | Mostrar o cartão em vez de ler; começar na conferência |
| Postman: letra pequena e tela cheia | Baixa visão | **Ctrl e +**; janela maximizada; as telas impressas, ampliadas |
| Postman: só em inglês | Quem não lê inglês | O caderno numera cada botão; as palavras usadas estão no Material Teórico |
| Códigos verdes e vermelhos no Postman | Daltonismo | Ler o **número**: a cor repete a informação |
| AT01 e AT06: escrever à mão | Dificuldade de escrita ou mais tempo | Fazer duas notícias em vez de três; explicar falando |
| AT04: muitos passos | Atenção ou organização | A AT08, com as respostas para escolher, no lugar da AT04 |
| BE-NP2a: sem computador ou internet em casa | Acesso | Horário no laboratório ou na biblioteca, combinado antes de sair |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico; o recorte do kit usa tesoura.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - O `PUT` pela metade apaga dados sem dar erro: é um caso de **integridade**.
    - A lista que não aceita `DELETE` mostra que quem programa escolhe o que o servidor permite: **segurança**.
- **Na indústria:** quem programa a tela, quem programa o aplicativo e quem testa usam uma ferramenta como o Postman para conversar com a API antes de a tela existir. "Não funcionou" vira "enviei este pedido e voltou este código".
- **Arquivo no projeto:** os pedidos guardados no repositório servem de teste e de explicação para quem chega depois.

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 48 a 51 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Função F1 | PC p. 13 |
| Elementos do plano de aula | MSEP p. 143 |
| Pesquisa aplicada e estratégia desafiadora | MSEP p. 114-115 e 137 |
| Exposição dialogada, dinâmica de grupo, atividade prática | MSEP p. 121 |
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
| E1 | T+0 a T+20 | 20 | O caminho de hoje e a dúvida da Aula 13 (4); AT01 (12); a pergunta do dia (4) | Exposição dialogada; atividade individual |
| E2 | T+20 a T+55 | 35 | AT02, a secretaria: papéis (5), cartões (18), conversa (7), os nomes certos (5) | **Dinâmica de grupo** |
| E3 | T+55 a T+110 | 55 | A API e o Postman (10); AT03 (20) e conferência (5); um pedido com corpo (5); AT04, Parte A (15) | Demonstração; atividade prática em dupla |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E4 | T+110 a T+145 | 35 | AT04, Parte B (15), Parte C (12) e conferência (8) | Atividade prática em dupla, com mediação |
| E5 | T+145 a T+180 | 35 | O arquivo de pedidos (6); AT05 (24); guardar e trocar com outra dupla (5) | Demonstração; **atividade prática guiada** |
| E6 | T+180 a T+195 | 15 | AT06 (10) e correção (5) | Atividade individual; exposição dialogada |
| E7 | T+195 a T+215 | 20 | O que é um framework (5); escolher dois (4); a primeira linha, juntos (8); combinar dia e lugar (3) | **Pesquisa orientada** |
| E8 | T+215 a T+225 | 10 | Cinco perguntas (4); onde estamos (1); antes de sair (4); próxima aula (1) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 20 + 35 + 55 + 35 + 35 + 15 + 20 + 10 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- retomada (E1): 20 min;
- dinâmica em papel (E2): 35 min;
- prática no computador, com as demonstrações (E3, E4 e E5): 125 min;
- planejamento no papel (E6): 15 min;
- preparação da pesquisa (E7): 20 min;
- fechamento (E8): 10 min.

### E1 — Do objeto ao JSON (T+0 a T+20, 20 min)

- **Docente:** retoma a frase do semáforo que teve mais vermelhos na Aula 13 (com a pergunta do dia, 4 min); aplica a **AT01** e confere (8 + 4 min); mostra três notícias que o navegador não resolve (4 min).
- **Alunos:** dizem quantos gols cada objeto guarda; escrevem uma ficha em JSON à mão; acham dois erros.
- **Recursos:** slides 1 a 7; caderno (AT01).
- **Resultado esperado:** a turma lembra onde vão as vírgulas e as aspas e percebe que ver não basta.

### E2 — A secretaria do campeonato (T+20 a T+55, 35 min)

- **Docente:** organiza grupos de três ou quatro; marca dois minutos por cartão; pergunta "estava no cartão?"; conduz a conversa e dá os nomes da web.
- **Alunos:** fazem os três papéis em rodízio; mexem só no que o cartão pede; anotam o que foi feito e respondido.
- **Recursos:** slides 8 a 13; `Atividades/Kit_da_Secretaria_AT02.pdf`; caderno (AT02); Material Teórico, seções 2 e 3, entregue no fim.
- **Resultado esperado:** a turma explica por que a posição da Duda ficou vazia e por que dois cartões iguais têm respostas diferentes.

### E3 — Ver e criar, no Postman (T+55 a T+110, 55 min)

- **Docente:** liga a API e mostra o Postman sem conta, o primeiro pedido e o filtro (10 min); acompanha a **AT03** (20 min) e confere (5 min); mostra um pedido com corpo e um erro 415 de propósito (5 min); acompanha a **AT04**, Parte A (15 min); indica a AT08 a quem precisar.
- **Alunos:** pedem a lista, uma ficha e listas filtradas; criam a ficha da Gabi; leem o corpo quando dá erro.
- **Recursos:** slides 14 a 28; `Codigo_Fonte/AT03_ApiDoCampeonato`; Postman; navegador; Material Teórico, seções 4, 5 e 8.
- **Resultado esperado:** a dupla diz por que a ficha 99 dá 404 e o time Amarelo dá 200, e cria uma ficha pelo Postman.

### Intervalo (15 min, não letivo)

O slide 28 fica na tela. A janela da API continua aberta.

### E4 — Trocar e apagar (T+110 a T+145, 35 min)

- **Docente:** exige o palpite antes do envio; passa em todas as duplas na linha 3 da Parte B; pergunta "voltou 200, então estava tudo certo?"; indica a AT07 a quem terminar.
- **Alunos:** trocam um pedaço, trocam tudo e trocam pela metade; consertam a ficha; apagam duas vezes; perguntam o que cada endereço aceita.
- **Recursos:** slides 29 a 33; caderno (AT04); Material Teórico, seções 6 e 7.
- **Resultado esperado:** a turma completa sozinha: `PATCH` troca um pedaço, `PUT` troca a ficha inteira.

### E5 — Dia de transferência, em dupla (T+145 a T+180, 35 min)

- **Docente:** mostra o arquivo `Pedidos.http` (6 min); confere a tabela no papel antes de liberar o teclado; acompanha a **AT05** (24 min); organiza a troca de arquivos entre duplas (5 min).
- **Alunos:** escolhem o método de cada notícia; escrevem quatro pedidos; enviam; comparam a lista final; guardam no repositório; leem o arquivo de outra dupla.
- **Recursos:** slides 34 a 37; `Pedidos.http`, no projeto; Git; Material Teórico, seção 10.
- **Resultado esperado:** um pedido de cada método, num arquivo que outra pessoa entende. É a evidência da aula.

### E6 — Entrada, processamento e saída (T+180 a T+195, 15 min)

- **Docente:** lê o modelo; aplica a **AT06** sem ajudar; corrige por coluna; recolhe.
- **Alunos:** planejam três pedidos no papel, com o computador fechado; corrigem com outra cor.
- **Recursos:** slides 38 a 40; caderno (AT06 e a tabela das seis fichas); Material Teórico, seção 9.
- **Resultado esperado:** as três partes separadas, e uma saída que não é 200.

### E7 — A pesquisa em casa (T+195 a T+215, 20 min)

- **Docente:** explica framework e biblioteca com um campeonato e uma bola; anota quem escolheu o quê; preenche com a turma a primeira linha da ficha do ASP.NET Core, na página oficial; combina dia e lugar. **Não diz qual é o preferido.**
- **Alunos:** escolhem dois frameworks; copiam a linha-modelo com o endereço e o dia; escrevem quando e onde vão pesquisar.
- **Recursos:** slides 41 a 45; `Atividades/Roteiro_BE-NP2a.pdf`; páginas oficiais (`Referencias.md`); Material Teórico, seção 12.
- **Resultado esperado:** ninguém sai sem os três frameworks, o modelo e um lugar para pesquisar.

### E8 — Fechamento (T+215 a T+225, 10 min)

- **Docente:** faz cinco perguntas; volta à da capa; recolhe a AT06 e o semáforo; anuncia a Aula 15.
- **Alunos:** respondem; marcam o semáforo e como resolveram quando travaram; fecham a API e o Postman.
- **Recursos:** slides 46 a 49; caderno (fechamento).
- **Resultado esperado:** o docente sabe por onde começar a Aula 15.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 14 seções curtas:

1. ver não basta;
2. a secretaria e a API;
3. os seis métodos;
4. Postman: um cliente sem enfeite;
5. onde vai o dado;
6. trocar um pedaço ou trocar tudo;
7. apagar, e perguntar o que pode;
8. deu errado? Leia o corpo;
9. entrada, processamento e saída;
10. guardar os pedidos num arquivo;
11. e se eu mandar duas vezes?;
12. antes da pesquisa: o que é um framework;
13. palavras novas;
14. confira o que você aprendeu.

As telas são capturas reais do Postman, do Visual Studio, do navegador e da janela da API. As respostas em JSON são as das execuções reais.

**Apresentação:** `Apresentacao.pptx`, 49 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides, **depois da aula**.
- As respostas ficam nas anotações e no gabarito.

**Guias das ferramentas:** os do Visual Studio e do Git são os mesmos de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança. O Postman está no Material Teórico, seção 4, e no Guia do Docente, seção 4.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10, Postman sem conta e navegador. |
| Como criar o projeto | O projeto já vem pronto: `Codigo_Fonte/AT03_ApiDoCampeonato`. O docente copia a pasta para o computador do projetor e abre (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 4 (o Postman) e seção 5, E3 e E5. |
| Código-fonte completo | Na pasta do projeto: o `Program.cs` e as pastas `Jogadores`, `Paginas` e `Servidor`. Os pedidos prontos: `Material_do_Docente/Gabaritos/Codigo/Pedidos_exemplo.http`. |
| Explicação do código | O programa conhece dois endereços: a lista, `/api/jogadores`, e uma ficha, `/api/jogadores/2`. Guarda as fichas na memória e anota uma linha na janela a cada pedido. O código é assunto das Aulas 17 e 20: **hoje não é explicado**. |
| Resultado esperado | A turma vê o mesmo pedido em três lugares: no Postman, na janela da API e na página da artilharia. |
| Exemplos de entrada e saída | A entrada é o pedido. As saídas estão abaixo. |
| Possíveis erros e correção | 400, 405 e 415, com a explicação que a API devolve: Gabarito, seção 4, e Guia do Docente, seções 4 e 7. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

Execução real (os pedidos da AT05, na ordem):

```text
  2 09:31:52  GET /api/jogadores?time=Verde             200     mostrou 2 de 6
  3 09:31:52  POST /api/jogadores                       201     criou a ficha 7
  4 09:31:52  PATCH /api/jogadores/2                    200     trocou só gols na ficha 2
  5 09:31:52  PUT /api/jogadores/3                      200     trocou a ficha 3 inteira
  6 09:31:52  DELETE /api/jogadores/4                   204     apagou a ficha 4
  7 09:31:52  OPTIONS /api/jogadores                    204     disse o que aceita
```

**Validação técnica (27/12/2026):**

- A API foi compilada e executada com o .NET SDK 10.0.100. Foram testados todos os pedidos das AT03 a AT07, os seis da recuperação e onze tipos de erro que a turma pode cometer, com a mensagem de cada um (`_fontes/codigo_be_a014.py testar`).
- Os pedidos também foram enviados pelo **Postman 12.42.3 de verdade, sem conta**, e as telas do material saíram dali (`_fontes/capturas_be_a014.py`). Nesse teste apareceram as armadilhas descritas no Guia do Docente, seção 4.
- O `Pedidos.http` foi aberto no Visual Studio 2026, que reconheceu os pedidos e mostrou *Enviar solicitação* em cima de cada um. Os mesmos pedidos, lidos do arquivo, deram os códigos esperados.
- O trecho em C\# da AT01 foi executado, e os três JSON foram conferidos: só o C é válido.
- As telas do material foram comparadas, linha por linha, com as execuções (`_fontes/confere_textos_be.py`). A hora de cada pedido muda.
- As páginas oficiais dos cinco frameworks foram abertas e lidas em 27/12/2026.

**Não testado:**

- o **clique** em *Enviar solicitação*, dentro do Visual Studio. O docente faz uma vez na preparação (Guia, seção 3). Se não funcionar, os pedidos seguem pelo Postman e o arquivo serve para guardar;
- a edição Community do Visual Studio (o teste foi na Enterprise);
- o Postman num computador da escola: a rede ou a TI podem bloquear. Há um plano B sem ele;
- os tempos com uma turma real.

**Pendente (PEN-05):** conferir no laboratório o Postman **sem conta**, o Visual Studio com o .NET 10 e a parte de web, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_014.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Individual: do objeto ao JSON (papel) | 12 min |
| AT02 | Em equipe: a secretaria do campeonato (kit de papel) | 35 min |
| AT03 | Prática guiada, em dupla: ver, no Postman | 20 min + 5 de conferência |
| AT04 | Prática em dupla: criar, trocar e apagar (Postman) | 15 min + 35 min |
| AT05 | Prática em dupla: dia de transferência, com um pedido de cada método (`Pedidos.http` e Git) | 24 min + 5 para guardar e trocar |
| AT06 | Individual: entrada, processamento e saída (papel) | 15 min |
| AT07 | Complementar, para quem terminar antes: e se eu mandar duas vezes? | 15 min |
| AT08 | Apoio, para alunos com dificuldade: a AT04 com respostas para escolher | 50 min, no lugar do enunciado da AT04 |

**Atividade não presencial:** `Atividades/Roteiro_BE-NP2a.md` (e PDF), 5 h, entre a Aula 14 e a Aula 17: a coleta da pesquisa sobre frameworks, em três fichas com fonte. Conhecimentos 7.1 e 7.2 (PC p. 50). A devolutiva é na Aula 17.

Anexos:

- `Atividades/Kit_da_Secretaria_AT02.pdf` (3 folhas por grupo);
- a pasta `Codigo_Fonte/`, com a API;
- as tabelas e a página de fechamento, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_014.md`. A avaliação é **formativa**, como está na linha BE-A014 do plano de ensino.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Um pedido de cada método (BE-CT04, BE-CT06) | Formativa | Lista C1 a C5 (MSEP p. 129-133) | O arquivo `Pedidos.http`, no repositório |
| Entrada, processamento e saída (BE-CT06) | Formativa, individual | Lista T1 a T4 | A folha da AT06 |
| Autonomia, **segunda observação** do BE-SA3-CR05 (BE-CS04) | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127) | Fatos anotados |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página de fechamento do caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 27/12/2026)

1. **A evidência é um arquivo `.http`, e não uma coleção do Postman.** O plano de ensino escreve "Coleção do Postman com um pedido de cada método". Sem conta, o Postman não guarda coleções. O docente escolheu o arquivo em 27/12/2026, e a BE-SA3 já o previa como alternativa (seção 17). O plano aprovado **não foi alterado**. A mesma decisão vai ser necessária na BE-NP2b e nas aulas da SA4, que também falam em coleção.
2. **Ninguém cria conta em nenhum site.** Vale para o Postman hoje e para as próximas ferramentas, até o docente decidir outra coisa.
3. **A secretaria de papel vem antes do Postman.** Os oito cartões foram escolhidos para voltarem, um a um, nas AT03 a AT05.
4. **`PATCH` é ensinado antes de `PUT`.** Trocar um pedaço é o caso comum; o `PUT` aparece depois, e o estrago de mandar pela metade fica visível na tela.
5. **O `PUT` desta API esvazia o que não veio.** Há sistemas que recusam ou completam. Aqui, o efeito precisa aparecer para a diferença fazer sentido.
6. **A API explica cada erro em português,** dizendo onde olhar. É o que torna a regra dos três possível hoje.
7. **As fichas ficam na memória e voltam ao começo.** Ninguém tem medo de apagar.
8. **O caminho (`/2`) entra ao lado da query e do corpo.** O PC lista query e corpo (3.3.1 e 3.3.2). Sem o caminho, a turma não saberia dizer onde vai o número da ficha.
9. **O palpite é escrito antes do envio** na Parte B da AT04.
10. **A BE-NP2a tem quatro critérios fixos,** tirados dos fatos da Horizonte, e um ou dois da dupla. Assim as fichas podem ser comparadas na Aula 17.
11. **ASP.NET Core é pesquisado por todos.** Os outros dois a dupla escolhe entre os citados no PC (p. 51). O docente não diz o preferido.
12. **Assistente de inteligência artificial traduz e explica, mas não é fonte.**
13. **Repetir um pedido fica na atividade complementar.** A palavra técnica, idempotência, só aparece nas referências do docente.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática, o assunto em uma página e a preparação;
    - o Postman, passo a passo, com telas reais e as armadilhas;
    - o passo a passo de cada atividade, o registro, os problemas de laboratório e o plano B.
- `Gabaritos/Gabarito_Aula_014.md` — respostas de todas as atividades, do Material Teórico e da BE-NP2a (o que as páginas oficiais diziam em 27/12/2026).
- `Gabaritos/Codigo/Pedidos_exemplo.http` — o arquivo da AT05 completo.
- `../Avaliacao/` — critérios e instrumentos da aula, com seis pedidos para a recuperação.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A014 do plano de ensino aprovado: BE-CT04 e BE-CT06 (PC p. 48); 3.2 (PC p. 48); 3.2.1 a 3.2.6, 3.3, 3.3.1 e 3.3.2 (PC p. 49); 5.2.2 (PC p. 50). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Pesquisa aplicada (p. 114-115), estratégias (p. 121), avaliação (p. 125, 127, 129 e 129-133), estratégia desafiadora (p. 137), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 48 a 50). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: os primeiros minutos no Postman (AT03) e a escrita da AT05. A AT08 encurta a AT04, e a troca entre duplas da AT05 pode ficar para o começo da Aula 15. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 14 seções, figuras e telas reais. |
| Existem exemplos práticos? | Sim: uma API que funciona, com página, janela de pedidos e arquivo `.http`. |
| Existem atividades contextualizadas? | Sim: a secretaria, a chegada da Gabi, o dia de transferência e o parecer para a Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados, executados e enviados pelo Postman em 27/12/2026 (seção E). O clique em *Enviar solicitação* e a conferência no laboratório estão pendentes (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: as listas C1 a C5 e T1 a T4 e a segunda observação do BE-SA3-CR05. |
| Existem instrumentos de avaliação? | Sim: listas de verificação, ficha de observação, semáforo, registro e pedidos de recuperação. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 27/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: a ideia aparece no papel antes da tela; nada de C\# para digitar; apoio (AT08) e extra (AT07). |
| Possui conexão com as aulas anteriores? | Sim: a dúvida do semáforo e a diagnóstica da Aula 13, o JSON do primeiro semestre, a pergunta da pesquisa (AT06 da Aula 13) e o envio com o Git. |
| Está registrada no cronograma? | Sim, BE-A014 no cronograma mestre (ENC-0103, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 8 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 27/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 27/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
