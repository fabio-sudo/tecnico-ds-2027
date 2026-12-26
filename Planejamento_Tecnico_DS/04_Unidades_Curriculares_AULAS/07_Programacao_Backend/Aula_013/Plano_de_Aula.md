# BE-A013 — O que acontece quando o navegador pede uma página

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 26/12/2026 · **Validação:** aprovada pelo docente responsável em 26/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA3, aprovada em 24/12/2026.
> - BE-A001 a BE-A009 v0.1, aprovadas em 25/12/2026, e BE-A010 a BE-A012 v0.1, aprovadas em 26/12/2026.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - é a **primeira aula do segundo semestre** e a que abre a **terceira situação de aprendizagem**;
> - a web aparece primeiro **em pé, numa lanchonete**; depois, num site de campeonato; por fim, na oficina que a própria dupla fez;
> - **ninguém digita C\#**: os dois servidores vêm prontos, e o trabalho é observar, prever e explicar;
> - o mesmo mapa é desenhado no começo e no fim da aula: a pessoa vê o que aprendeu.
>
> Empresa, pessoas, times e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A013 |
| Número da aula | 13 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 2º semestre, variante de 3 semestres (PC p. 23). Primeira aula de BE do semestre |
| Data prevista | 02/08/2027 (segunda-feira) no cronograma mestre (ENC-0101). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). No mesmo cronograma, a Aula 14 é dois dias depois, 04/08/2027. |
| Modalidade | Presencial. A atividade não presencial BE-NP2a (5 h) só é entregue na Aula 14. |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 48,75 h das 195 h presenciais da UC |
| Tema | O caminho de um pedido: cliente, servidor e HTTP |
| Situação de aprendizagem | BE-SA3 — Qual framework a Horizonte deve adotar? **Aula 1 de 6 da SA** (Aula 13 da UC): Etapa 1, entender o pedido e a resposta e formular a pergunta da pesquisa (BE-SA3, seção 13). |
| Pré-requisitos | As Aulas 1 a 12. O `ordens.json` da oficina da dupla ajuda, mas há um pronto. Nenhum conhecimento de web é cobrado. |
| Nível de complexidade | Baixa (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51). Um espaço livre, para a fila da linha do tempo. |
| Ferramentas | Visual Studio 2026 Community com o .NET 10 e a parte de web instalada; navegador com as ferramentas do desenvolvedor (F12); `curl`, que já vem no Windows, só na atividade complementar; caderno, kit e cartões impressos. **Não usa internet.** A confirmação dos softwares e do F12 liberado com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **explicar** o caminho de um pedido, do endereço digitado até a página na tela, com os nomes certos;
- **encontrar** um pedido no F12 e dizer o endereço, o método e o código da resposta;
- **diferenciar** "o servidor respondeu que não tem" de "ninguém respondeu";
- **separar** o que é trabalho do navegador e o que é trabalho do servidor, com o porquê;
- **reconhecer** o que forma um ambiente de desenvolvimento web e como ele surgiu;
- **escrever**, em dupla, uma pergunta de pesquisa com critérios que nascem de fatos;
- **procurar** no material, na tela e com a turma antes de pedir a resposta.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT04 | Identificar as características de programação back-end em ambiente web | PC p. 48 | A cozinha que só trabalha com pedido (AT03); a janela do servidor e o F12 (AT04); o trabalho de cada lado (AT05); o mapa completo (AT01, Parte B) |
| BE-CS04 | Demonstrar autonomia | PC p. 49 | A regra dos três antes de chamar o docente (AT04 e AT05); definir o que procurar e em quem acreditar (AT06) |

São as capacidades da linha BE-A013 do plano de ensino aprovado. A AT02 retoma, sem ensinar de novo, a BE-CT01 (PC p. 48).

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 1 | Ambiente de desenvolvimento web | PC p. 48 | Desenvolvido: editor, servidor local e navegador |
| 1.1 | Definição | PC p. 48 | Desenvolvido (E4; Material Teórico, seção 10) |
| 1.2 | Histórico | PC p. 48 | Desenvolvido: seis momentos, de 1990 a 2016. As datas não são cobradas |
| 1.3 | Características | PC p. 48 | Desenvolvido: cinco características, cada uma com a prova vista na aula |
| 3 | Protocolo HTTP | PC p. 48 | Iniciado: o pedido e a resposta |
| 3.1 | Definição | PC p. 48 | Desenvolvido: as regras da conversa entre cliente e servidor |

**Fora do recorte de hoje:** escrever um servidor (Aula 17); os outros métodos (Aula 14); as famílias de códigos e os cabeçalhos (Aula 15); REST e XML (Aula 16); banco de dados (SA4). O `GET`, o 200 e o 404 aparecem porque estão na tela. O 500 só aparece se alguém errar no arquivo.

### Capacidade socioemocional

**BE-CS04 — Demonstrar autonomia** (PC p. 49) é a capacidade da SA3. Hoje é a **primeira observação, sem nível**. A turma recebe um combinado concreto, a regra dos três: o material, a tela, uma pessoa. O nível do BE-SA3-CR05 é registrado na Aula 18.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Leitura e Comunicação | Contar o que já tentou antes de pedir ajuda; escrever uma pergunta que outra pessoa entende (AT06) |
| Raciocínio Lógico e Análise de Dados | Prever antes de testar e comparar com o que apareceu (AT04, Parte C) |
| Relações no trabalho | Grupos e duplas novas; o preço riscado: por que o sistema não pode confiar só no que chega (AT03) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT03: circular entre as mesas | Mobilidade | O papel de cliente, cozinha ou observação, sentado; o garçom vem até a mesa |
| AT03 e linha do tempo: falar em pé, na frente | Ansiedade ou timidez | Orientar a fila sentado; ler o cartão com alguém do grupo |
| AT01: desenhar | Dificuldade motora ou de desenho | Explicar em voz alta; usar os quadros do mapa só com palavras |
| AT01, Parte B: 10 minutos sem consulta | Quem precisa de mais tempo | Fazer os quadros de cima e explicar o resto, falando |
| AT02: seis questões em 10 minutos | Tempo de resposta; dislexia | Fazer as questões 1, 2 e 5; imprimir com letra maior |
| F12: letra pequena, linhas próximas | Baixa visão | **Ctrl e +** com o painel do F12 selecionado; as telas impressas, ampliadas |
| F12: linha vermelha, círculo verde | Daltonismo | Ler a coluna **Status**: com número, alguém respondeu; sem número, ninguém |
| AT04: muitos passos | Atenção ou organização | A AT08, com as respostas para escolher, no lugar da AT04 |
| Som alto na lanchonete | Sensibilidade a ruído | O grupo num canto ou no corredor. A regra "só pelo papel" já reduz as vozes |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico; o recorte do kit usa tesoura.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - O preço riscado e o placar mudado no F12 mostram a **integridade** e a **segurança** pelo lado de quem programa o servidor: o dado que vale é o dele.
- **Na indústria:** o sistema que estava num computador só passa a ser aberto pelo navegador, e outros programas usam os mesmos dados. Quando alguém diz "não abre", a primeira pergunta é: apareceu algum código? (Material Teórico, seções 8 e 9.)
- **Pesquisar antes de escolher:** a empresa não quer uma ferramenta "porque está na moda". O parecer da Aula 18 é um documento que existe no trabalho.

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 48, 49 e 51 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Função F1 | PC p. 13 |
| Elementos do plano de aula | MSEP p. 143 |
| Pesquisa aplicada e estratégia desafiadora | MSEP p. 114-115 e 137 |
| Exposição dialogada, dinâmica de grupo, atividade prática | MSEP p. 121 |
| Funções da avaliação (diagnóstica e formativa) | MSEP p. 125 |
| Instrumentos: ficha de observação e autoavaliação | MSEP p. 127 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Diagnóstico e mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E3 e E4.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+30 | 30 | O caminho de hoje (4); a devolutiva da SA2 (6); AT01, Parte A (5); AT02 (15) | Exposição dialogada; atividade individual (diagnóstica) |
| E2 | T+30 a T+60 | 30 | AT03, na lanchonete: papéis (4), rodadas (16), de volta à web (8), os nomes certos (2) | **Dinâmica de grupo** |
| E3 | T+60 a T+115 | 55 | Um pedido de verdade (8); AT04 (42); conferência (5) | Demonstração; atividade prática em dupla |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E4 | T+115 a T+135 | 20 | A turma vira linha do tempo (10); o ambiente e as características (10) | Dinâmica de grupo; **exposição dialogada** |
| E5 | T+135 a T+165 | 30 | AT05, a oficina no navegador: Parte A (10), Parte B (10), Parte C (6), os porquês (4) | Atividade prática em dupla, com mediação |
| E6 | T+165 a T+180 | 15 | AT01, Parte B (10); correção (5) | Atividade individual; exposição dialogada |
| E7 | T+180 a T+215 | 35 | O problema e a chuteira (5); AT06 (25); partilha (5) | **Pesquisa orientada** |
| E8 | T+215 a T+225 | 10 | Cinco perguntas (4); antes de sair (4); próxima aula (2) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 30 + 30 + 55 + 20 + 30 + 15 + 35 + 10 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- retomada e diagnóstica (E1): 30 min;
- dinâmicas (E2 e metade da E4): 40 min;
- prática no computador (E3 e E5): 85 min;
- conceitos, mapa e pesquisa (o resto da E4, E6 e E7): 60 min;
- fechamento (E8): 10 min.

### E1 — De volta (T+0 a T+30, 30 min)

- **Docente:** apresenta a pergunta do dia sem responder (4 min); entrega a devolutiva da SA2, individual e escrita (6 min); pede o palpite, sem comentar (5 min); conduz a diagnóstica e a conferência (10 + 5 min).
- **Alunos:** leem a própria devolutiva e escolhem o próximo passo; desenham o que imaginam; respondem o que lembram do primeiro semestre.
- **Recursos:** slides 1 a 10; caderno (AT01 e AT02); `Avaliacao/Devolutiva_Individual_SA2`, preenchida antes da aula.
- **Resultado esperado:** cada pessoa sabe o que ficou da SA2; o docente sabe de onde a turma parte.

### E2 — Na lanchonete (T+30 a T+60, 30 min)

- **Docente:** organiza grupos de quatro e marca o tempo; garante o silêncio da rodada 4; pergunta o que foi diferente entre as rodadas 3 e 4; ajuda a dar os nomes da web.
- **Alunos:** fazem os quatro papéis em rodízio; anotam uma linha por rodada; ligam a lanchonete à web.
- **Recursos:** slides 11 a 17; `Atividades/Kit_da_Lanchonete_AT03.pdf`; caderno (AT03); Material Teórico, seções 2 a 5, entregue no fim.
- **Resultado esperado:** a turma diz a diferença entre "não temos" e "ninguém respondeu", e quem decide o preço.

### E3 — Os dois lados (T+60 a T+115, 55 min)

- **Docente:** mostra a janela do servidor, o F12 e o endereço por partes (8 min); lê a regra dos três; acompanha a **AT04** (42 min: Parte A 10, Parte B 12, Parte C 20), indica a AT08 a quem precisar e a AT07 a quem terminar; confere com três perguntas (5 min).
- **Alunos:** contam os pedidos de uma página; leem um pedido por dentro; fazem quatro experiências, com o palpite antes do teste.
- **Recursos:** slides 18 a 29; `Codigo_Fonte/AT04_SiteDoCampeonato`; navegador com F12; Material Teórico, seções 6 a 9.
- **Resultado esperado:** a dupla explica por que são seis pedidos, quem escreveu cada página de erro e por que o 9 a 1 sumiu.

### Intervalo (15 min, não letivo)

O slide 30 fica na tela. O docente olha as folhas da AT02 e forma as duplas novas.

### E4 — De onde isso veio (T+115 a T+135, 20 min)

- **Docente:** entrega os seis cartões sem os anos; pede o motivo a quem discorda; entrega os anos; apresenta o ambiente de desenvolvimento web e pede a prova de cada característica.
- **Alunos:** montam a fila; explicam por que um cartão vem depois do outro; dizem em que momento viram cada característica.
- **Recursos:** slides 31 a 36; `Material_do_Docente/Cartoes_da_Linha_do_Tempo.pdf`; Material Teórico, seções 10 e 11.
- **Resultado esperado:** a turma conta a mudança: páginas prontas, páginas montadas na hora, só os dados.

### E5 — A oficina no navegador, em dupla (T+135 a T+165, 30 min)

- **Docente:** acompanha a **AT05**; pergunta "e se fosse do outro lado, o que daria errado?"; pede que as duplas leiam os porquês antes de mostrar a tabela.
- **Alunos:** veem as próprias ordens num site; decidem de quem é cada tarefa; concluem a ordem 111 no lugar certo.
- **Recursos:** slides 37 a 41; `Codigo_Fonte/AT05_OficinaNaWeb`; o `ordens.json` da dupla; Material Teórico, seções 9 e 10.
- **Resultado esperado:** as oito tarefas com lado e três porquês; a mudança feita no servidor, vista com o F5.

### E6 — O mapa completo (T+165 a T+180, 15 min)

- **Docente:** aplica a Parte B da **AT01** sem ajudar; corrige com a turma; pergunta o que mudou no desenho; recolhe.
- **Alunos:** completam o mapa sem consulta; corrigem com outra cor; comparam com o palpite.
- **Recursos:** slides 42 e 43; caderno (AT01, Parte B).
- **Resultado esperado:** os seis passos em ordem, com os nomes certos. É a evidência da aula.

### E7 — A pergunta da pesquisa (T+180 a T+215, 35 min)

- **Docente:** conta o problema da Horizonte e mostra as seis aulas da SA3; usa a chuteira para mostrar que "melhor" depende de para quem; passa em todas as duplas na parte dos critérios; não diz o framework preferido.
- **Alunos:** em dupla nova, separam os fatos, escrevem quatro critérios e a pergunta, e decidem em que fonte acreditar.
- **Recursos:** slides 44 a 50; caderno (AT06); Material Teórico, seções 10 e 12.
- **Resultado esperado:** uma pergunta com as opções, para quem e os critérios. Ela abre o parecer.

### E8 — Fechamento (T+215 a T+225, 10 min)

- **Docente:** faz cinco perguntas; volta à pergunta da capa; recolhe o semáforo; anuncia a Aula 14.
- **Alunos:** respondem; marcam o semáforo e como resolveram quando travaram; fecham os servidores.
- **Recursos:** slides 51 a 53; caderno (fechamento).
- **Resultado esperado:** o docente sabe por onde começar a Aula 14.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 15 seções curtas:

1. o programa sai da tela preta;
2. a lanchonete e a web;
3. o caminho de um pedido;
4. o endereço, por partes;
5. HTTP: as regras da conversa;
6. uma página, vários pedidos;
7. o F12: a conversa à vista;
8. "não temos" não é "ninguém respondeu";
9. a cópia e a verdade;
10. o ambiente de desenvolvimento web;
11. de onde isso veio;
12. uma pergunta que dá para pesquisar;
13. autonomia não é fazer tudo sozinho;
14. palavras novas;
15. confira o que você aprendeu.

As telas do navegador são capturas reais, e as saídas da janela do servidor são as das execuções reais. As datas do histórico têm fonte (`Referencias.md`).

**Apresentação:** `Apresentacao.pptx`, 53 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides, **depois da aula**.
- As respostas ficam nas anotações e no gabarito.

**Guias das ferramentas:** o do Visual Studio é o mesmo de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança. O F12 está no Material Teórico, seção 7, e no Guia do Docente, seção 4.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10 e o navegador com F12. |
| Como criar o projeto | O projeto já vem pronto: `Codigo_Fonte/AT04_SiteDoCampeonato`. O docente copia a pasta para o computador do projetor e abre (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 5, E3 ("Um pedido de verdade"), e seção 4 (o F12). |
| Código-fonte completo | Na pasta do projeto: o `Program.cs` e as pastas `Jogos`, `Paginas` e `Servidor`. |
| Explicação do código | O programa conhece dois endereços, `/` e `/api/jogos`. Para qualquer outro, responde 404. A cada pedido, ele lê o `jogos.json`, monta a resposta e anota uma linha na janela. O código é assunto da Aula 17: **hoje não é explicado**. |
| Resultado esperado | A turma vê, ao mesmo tempo, a página no navegador e os pedidos chegando na janela do servidor. |
| Exemplos de entrada e saída | O programa não pede nada pelo teclado: a entrada é o pedido. A tela está abaixo. |
| Possíveis erros e correção | Programa ligado duas vezes, arquivo com erro (500), endereço que não existe (404) e servidor desligado: Guia do Docente, seção 7, e Gabarito, seção 4. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

Execução real:

```text
    Hora      Pedido                        Resposta
  1 16:51:09  GET /                         200
  2 16:51:09  GET /estilo.css               200
  3 16:51:09  GET /escudos/azul.svg         200
  4 16:51:09  GET /escudos/verde.svg        200
  5 16:51:09  GET /escudos/laranja.svg      200
  6 16:51:09  GET /escudos/roxo.svg         200
```

**Validação técnica:**

- Os dois servidores foram compilados e executados com o .NET SDK 10.0.100 em 26/12/2026. Foram testados: a página, os arquivos prontos, os dados em JSON, o endereço que não existe, o arquivo com erro de digitação, a mudança no arquivo com o servidor ligado e o programa ligado duas vezes (`_fontes/codigo_be_a013.py testar`).
- A AT05 foi testada com o arquivo que vem pronto e com os das duplas dos cartões X e Y da Aula 12: 390 → 270 min e 375 → 285 min.
- As telas do navegador foram feitas com o Microsoft Edge em português, abrindo os servidores de verdade, com o F12 nas abas Rede, Cabeçalhos, Resposta e Elementos (`_fontes/capturas_be_a013.py`).
- O programa da AT02 foi executado; a linha da questão 2 não compila, de propósito (CS0272); o JSON da questão 5 tem exatamente dois erros.
- O `curl` da AT07 foi executado no Windows, com o servidor ligado e desligado.
- O site foi executado no Visual Studio 2026 com **Ctrl + F5**, e a janela do servidor abriu. O plano B, com `dotnet run` no Terminal, também foi testado.
- As telas do material foram comparadas, linha por linha, com as execuções (`_fontes/confere_textos_be.py`). A hora de cada pedido muda.

**Não testado:**

- se o Visual Studio **abre o navegador sozinho** nos computadores da escola. O projeto pede isso; se não abrir, digita-se o endereço;
- a edição Community do Visual Studio (o teste foi na Enterprise) e o Google Chrome;
- o F12 num computador da escola: algumas redes bloqueiam;
- os tempos com uma turma real.

**Pendente (PEN-05):** conferir no laboratório o Visual Studio com o .NET 10 e a parte de web, e o F12 liberado no navegador, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_013.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Individual: o mapa do pedido, antes e depois (papel) | 5 min + 15 min |
| AT02 | Individual, diagnóstica: o que ficou do primeiro semestre (papel) | 15 min |
| AT03 | Em equipe: na lanchonete (kit de papel) | 30 min |
| AT04 | Prática guiada, em dupla: o site do campeonato por dentro (Visual Studio e F12) | 42 min |
| AT05 | Prática em dupla: a oficina no navegador (Visual Studio e F12) | 30 min |
| AT06 | **Início do desafio da SA3, em dupla nova:** a pergunta da pesquisa (papel) | 25 min + 5 de partilha |
| AT07 | Complementar, para quem terminar a AT04 antes: a resposta por escrito (`curl`) | 15 min |
| AT08 | Apoio, para alunos com dificuldade: a AT04 com respostas para escolher | 42 min, no lugar do enunciado da AT04 |

**Atividade não presencial:** nenhuma hoje. A BE-NP2a (5 h) é entregue na Aula 14; hoje, o docente descobre quem não tem computador ou internet fora da escola.

Anexos:

- `Atividades/Kit_da_Lanchonete_AT03.pdf` (3 folhas por grupo);
- a pasta `Codigo_Fonte/`, com os dois servidores;
- as tabelas e a página de fechamento, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_013.md`. A avaliação é **diagnóstica e formativa**, como está na linha BE-A013 do plano de ensino.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| O que ficou do 1º semestre (BE-CT01) | Diagnóstica, sem nota | As seis questões da AT02 e a contagem por questão | As folhas da AT02 |
| O caminho de um pedido (BE-CT04) | Formativa | Lista M1 a M6 (MSEP p. 129-133) | O mapa da AT01, Parte B |
| A pergunta da pesquisa (BE-CS04) | Formativa | Lista P1 a P4 | A folha da AT06 |
| Autonomia, **primeira observação** do BE-SA3-CR05 (BE-CS04) | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127) | Fatos anotados |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página de fechamento do caderno |

A **devolutiva individual da SA2** também é entregue hoje, com um modelo em branco pronto para preencher. A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 26/12/2026)

1. **Ninguém digita C\# hoje.** É a volta das férias e o assunto é novo. O primeiro servidor da turma é criado na Aula 17, como está no plano de ensino.
2. **A lanchonete vem antes da tela.** É o treino que a BE-SA3 pede (seção 17). As cinco rodadas foram escolhidas para voltarem, uma a uma, na AT04.
3. **O servidor vem pronto, com uma janela que mostra cada pedido.** Sem essa janela, o servidor seria invisível, e o assunto é exatamente ele.
4. **O servidor é feito em C\#, com o mesmo ASP.NET Core que a turma vai estudar.** Isso não é dito com destaque na E7, para não responder à pesquisa.
5. **O mesmo mapa no começo e no fim.** O palpite não é corrigido: serve para a pessoa comparar.
6. **A diagnóstica tem seis questões curtas** e conta acertos por questão, e não por pessoa. O que faltou volta em aquecimentos, na aula em que será usado.
7. **As ordens da própria dupla aparecem no site da AT05.** O trabalho do primeiro semestre não é jogado fora.
8. **O histórico é uma linha do tempo com a turma em pé.** São só seis momentos, e as datas não são cobradas.
9. **As duplas da SA3 são novas** e formadas pelo docente no intervalo, com a AT02 na mão. As da SA2 continuam juntas até a AT05.
10. **A regra dos três dá forma à autonomia:** o material, a tela, uma pessoa. Pedir ajuda depois de tentar também conta.
11. **A pergunta da pesquisa é escrita antes de abrir qualquer página.** Os critérios nascem dos fatos da empresa.
12. **O docente não diz o framework preferido.** O curso segue com ASP.NET Core nos dois casos, e isso é dito com clareza se alguém perguntar.
13. **O 500 fica fora do roteiro,** mas o servidor já o mostra com a linha do erro, para quem errar no arquivo.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática, o assunto em uma página e a preparação;
    - o F12, passo a passo, com telas reais;
    - o passo a passo de cada atividade, o registro, os problemas de laboratório e o plano B.
- `Gabaritos/Gabarito_Aula_013.md` — respostas de todas as atividades e do Material Teórico, com as saídas reais.
- `Cartoes_da_Linha_do_Tempo.pdf` — seis cartões e os seis anos.
- `../Avaliacao/` — critérios e instrumentos da aula e o modelo da devolutiva individual da SA2. A devolutiva preenchida é entregue só à própria pessoa.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A013 do plano de ensino aprovado: BE-CT04 (PC p. 48) e BE-CS04 (PC p. 49); 1, 1.1, 1.2, 1.3, 3 e 3.1 (PC p. 48). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Pesquisa aplicada (p. 114-115), estratégias (p. 121), avaliação (p. 125, 127, 129 e 129-133), estratégia desafiadora (p. 137), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 48). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: a Parte C da AT04 (20 min) e os critérios da AT06 (7 min). A AT08 encurta a escrita da AT04, e as fontes da AT06 podem ir para casa. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 15 seções, figuras e telas reais. |
| Existem exemplos práticos? | Sim: o site do campeonato e a oficina na web, dois servidores que funcionam. |
| Existem atividades contextualizadas? | Sim: a lanchonete, o campeonato do bairro, a chuteira e a oficina da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 26/12/2026 (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: as listas M1 a M6 e P1 a P4 e a primeira observação do BE-SA3-CR05. |
| Existem instrumentos de avaliação? | Sim: questões da diagnóstica com contagem, listas de verificação, ficha de observação, semáforo, registro e devolutiva da SA2. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 26/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: a ideia aparece em pé, antes da tela; nada para digitar; apoio (AT08) e extra (AT07). |
| Possui conexão com as aulas anteriores? | Sim: a devolutiva da SA2, a diagnóstica do semestre e as ordens da própria dupla; a pergunta que ficou da Aula 12, o painel em outra cidade, é respondida na E4. |
| Está registrada no cronograma? | Sim, BE-A013 no cronograma mestre (ENC-0101, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 8 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 26/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 26/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
