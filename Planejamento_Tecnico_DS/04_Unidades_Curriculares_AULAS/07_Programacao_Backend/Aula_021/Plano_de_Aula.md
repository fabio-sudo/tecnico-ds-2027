
# BE-A021 — POST: abrir uma ordem com dados validados

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 28/12/2026 · **Validação:** aprovada pelo docente responsável em 28/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA4, aprovada em 24/12/2026.
> - BE-A001 a BE-A020 v0.1, aprovadas entre 25 e 28/12/2026.
> - A decisão do docente em 27/12/2026: seguir no Back-End, na ordem do plano de ensino.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula tem **duas frases**: "peça só o que a pessoa sabe; o resto é com a API" e "certo: 201 e guardou; errado: 400 e nada mudou";
> - a mesma ideia aparece quatro vezes: na **tela de um jogo**, no **balcão de inscrições** de papel, no **campeonato**, com o docente, e na **oficina**, em dupla;
> - no fim, uma dupla tenta enganar a API da outra.
>
> Empresa, máquinas, pessoas, times, jogos e ordens são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A021 |
| Número da aula | 21 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 2º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 30/08/2027 (segunda-feira) no cronograma mestre (ENC-0121). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). No mesmo cronograma, a Aula 22 é em 01/09/2027 (ENC-0123). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 78,75 h das 195 h presenciais da UC |
| Tema | Abrir uma ordem: receber só os dados necessários, recusar o que falta e responder 201 |
| Situação de aprendizagem | BE-SA4 — API de ordens de serviço. **Aula 3 de 16 da SA** (Aula 21 da UC). Etapa 1. |
| Pré-requisitos | As rotas `GET` de ordens (Aula 20); a tabela de rotas (Aula 19); `POST`, corpo, 201, `Location` e 415 no Postman (Aulas 14 e 15); classe, construtor e propriedades (Aula 3); a palavra DTO (Aula 11); *pull* e *push* em dupla (Aulas 18 a 20 de Lógica). |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51). Só é usado a partir da AT03. |
| Ferramentas | Visual Studio 2026 Community com o .NET 10 e a parte de web; Postman, sem conta; Terminal; Git e conta no GitHub; kit do balcão e caderno impressos. **Precisa de internet** só para o GitHub, na AT04; há um plano B. A confirmação dos softwares com a TI está pendente (PEN-05), e a das contas, também (PEN-10). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **separar** os dados que a pessoa informa dos que a API decide;
- **escrever** a classe que recebe só o que a pessoa informa (DTO);
- **escrever** o método que cria, guarda e responde 201 com o endereço do que nasceu;
- **explicar** por que a lista precisa ser uma só para todos os pedidos;
- **recusar** um dado que falta, com 400 e uma mensagem que diz o que fazer;
- **testar** a rota com pedidos certos e errados, e conferir se a lista mudou;
- **guardar** os pedidos com corpo no projeto;
- **encontrar** o que a validação ainda deixa passar e registrar no quadro.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT12 | Desenvolver API (web services) para integração de dados entre plataformas | PC p. 48 | As rotas `POST` dos jogadores (AT03) e das ordens (AT04), testadas no Postman |
| BE-CT06 | Definir os elementos de entrada, processamento e saída para a programação da aplicação web | PC p. 48 | O que entra e o que a API decide (AT01); conferir, guardar e responder (AT02); a linha da `ROTAS.md` cumprida (AT04) |

São as capacidades da linha BE-A021 do plano de ensino aprovado.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 3.2.2 | POST | PC p. 49 | Desenvolvido: o método que cria, no código |
| 3.3.2 | *Body parameters* | PC p. 49 | Desenvolvido: o corpo vira uma classe só com os dados necessários |
| 3.4.6 | *Content-Type* | PC p. 49 | Aplicado: no Postman e no arquivo `.http`; o 415 quando está errado |
| 3.4.7 | *application/json* | PC p. 49 | Aplicado: o formato que a API lê; o JSON quebrado |
| 3.6.2 | 2XX | PC p. 49 | Desenvolvido: 201 e a etiqueta `Location` |
| 3.6.4 | 4XX | PC p. 49 | Desenvolvido: 400 com mensagem própria; 415 e 405 como sinais de engano |

**Fora do recorte de hoje:** mudar e apagar (Aula 22); regras do negócio, como "a máquina existe?" (Aula 23); guardar em banco de dados (Aula 32). A lista `static` é **provisória**, e isso é dito à turma. As regras de hoje são `[Required]` e, para quem terminar antes, `[Range]`.

### Capacidade socioemocional

**BE-CS01 — Demonstrar autogestão** (PC p. 49) é a capacidade da SA4. Hoje é o terceiro dia de **fatos anotados**. O nível parcial sai no fim da etapa, na Aula 25.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Raciocínio Lógico e Análise de Dados | Conferir na ordem e comparar o esperado com o que veio (AT02, AT03 e AT05) |
| Relações Socioprofissionais | Os quatro papéis no balcão (AT02) e o revezamento na dupla (AT04) |
| Leitura e Comunicação | Escrever uma mensagem para quem não programa (AT04); um "não" que ajuda (E8) |
| Planejamento e Organização do Trabalho | O cartão do quadro e o cartão novo da PRENSA-99 (AT04 e AT05) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT01: marcar e escrever nas tabelas | Dislexia ou dificuldade motora | A pessoa responde em voz alta, e a dupla escreve |
| AT02: atender na frente do grupo | Ansiedade | Começar no papel de quem confere, com a folha na mão |
| AT02: trocar de lugar a cada cartão | Mobilidade | Os papéis giram, e as pessoas ficam sentadas |
| Cartões com letra de código | Baixa visão | Imprimir o kit em A3; no editor, **Ctrl** e roda do mouse; Lupa do Windows |
| Códigos por cor, no Postman | Daltonismo | Ler sempre o **número** do código, e não a cor |
| AT03: digitar a classe e o método | Dificuldade motora, ou ritmo diferente | A AT07: o código quase pronto, com linhas para escolher |
| AT05: ir à mesa de outra dupla | Mobilidade ou ansiedade | A outra dupla vem até a mesa; o bilhete substitui a conversa |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico; o recorte do kit usa tesoura e pode ser feito antes.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Uma mensagem que diz o que fazer é **usabilidade**.
    - Não guardar ordem incompleta é **integridade**.
    - Não deixar a pessoa escolher o número nem o status é **segurança**.
- **Na indústria:** toda tela de cadastro tem, atrás dela, uma API que confere de novo. A tela pode falhar, e o pedido pode vir de outro programa.
- **Na oficina da Horizonte:** o operador abre a ordem ao lado da máquina parada, sem papel e sem telefonema.

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 48 a 51 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Função F1 | PC p. 13 |
| Elementos do plano de aula | MSEP p. 143 |
| Projeto: etapas, entregas em prazos espaçados e redirecionamento | MSEP p. 118-119 |
| Exposição dialogada, atividade prática e trabalho em grupo | MSEP p. 120-121 |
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
| E1 | T+0 a T+15 | 15 | O caminho de hoje (1); a dúvida da Aula 20 (4); os filmes (4); o cartão (2); as duplas (4) | Exposição dialogada |
| E2 | T+15 a T+35 | 20 | AT01: sozinho (5), em dupla (8), a turma (7) | Atividade prática, no papel |
| E3 | T+35 a T+65 | 30 | AT02: explicação (5), rodada 1 (6), rodada 2 (11), a turma (8) | **Trabalho em grupo**, com simulação de um balcão |
| E4 | T+65 a T+100 | 35 | AT03: o formulário e o método (20); a lista que esquece (15) | **Atividade prática guiada** |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+100 a T+125 | 25 | AT03: a regra (15) e os pedidos no `.http` (10) | **Atividade prática guiada** |
| E6 | T+125 a T+185 | 60 | AT04: combinar (5), Parte A (22), Parte B (14), Parte C (13), Parte D (6) | Atividade prática, em dupla |
| E7 | T+185 a T+210 | 25 | AT05: trocar (2), testar (12), corrigir (8), conferir (3) | Trabalho em grupo |
| E8 | T+210 a T+225 | 15 | O que já funciona (2); um "não" que ajuda (3); a próxima aula (2); antes de sair (8) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 15 + 20 + 30 + 35 + 25 + 60 + 25 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- retomada (E1): 15 min;
- papel (E2 e E3): 50 min;
- prática guiada, individual (E4 e E5): 60 min;
- prática em dupla, no projeto (E6): 60 min;
- teste entre duplas (E7): 25 min;
- fechamento (E8): 15 min.

### E1 — Retomada (T+0 a T+15, 15 min)

- **Docente:** retoma a frase do semáforo que teve mais vermelhos na Aula 20; faz a votação dos filmes; mostra a linha do `POST` na `ROTAS.md`; pergunta pelos novos planos.
- **Alunos:** votam e explicam; sentam em dupla; dizem se o combinado aconteceu.
- **Recursos:** slides 1 a 5.
- **Resultado esperado:** a turma lembra a diferença entre 404 e lista vazia, e sabe o que entrega hoje.

### E2 — A tela do personagem (T+15 a T+35, 20 min)

- **Docente:** aplica a **AT01**; pergunta "de onde veio este valor?"; só mostra o formulário e a ficha no fim.
- **Alunos:** separam seis dados do jogo; julgam três formulários; fazem o mesmo com a ordem de serviço.
- **Recursos:** slides 6 a 10; caderno (AT01).
- **Resultado esperado:** a turma conclui que a ordem precisa de só dois dados do operador.

### E3 — O balcão de inscrições (T+35 a T+65, 30 min)

- **Docente:** organiza os grupos da **AT02**; deixa a rodada 1 dar errado; entrega o caderno único; acompanha com perguntas.
- **Alunos:** atendem dois pedidos com folhas separadas; depois, oito pedidos com um caderno só; respondem com o código.
- **Recursos:** slides 11 a 16; `Atividades/Kit_do_Balcao_AT02.pdf`; caderno (AT02).
- **Resultado esperado:** quatro linhas novas no caderno do balcão, e a frase completa.

### E4 — A inscrição no campeonato, Partes A e B (T+65 a T+100, 35 min)

- **Docente:** acompanha a **AT03**; mostra o pedido com corpo no Postman; deixa a lista esquecer a Nina antes de apresentar o `static`.
- **Alunos:** criam o formulário e o método; enviam o `POST`; descobrem que ninguém ficou guardado; corrigem com o `static`.
- **Recursos:** slides 17 a 24; Visual Studio; Postman; caderno (AT03).
- **Resultado esperado:** 201, e a Nina na lista, na tela de cada pessoa.

### Intervalo (15 min, não letivo)

O slide 25 fica na tela. É a hora de entregar o Material Teórico e a AT07 a quem precisar.

### E5 — A inscrição no campeonato, Partes C e D (T+100 a T+125, 25 min)

- **Docente:** pede o voto antes do pedido sem nome; apresenta a regra em cima do dado; confere os pedidos guardados.
- **Alunos:** veem uma pessoa sem nome entrar; escrevem as regras e as mensagens; testam cinco corpos; guardam três pedidos no `.http`.
- **Recursos:** slides 26 a 30; Visual Studio; Postman; caderno (AT03).
- **Resultado esperado:** 400 com o aviso em português, e só um dos cinco pedidos na lista.

### E6 — Abrir uma ordem (T+125 a T+185, 60 min)

- **Docente:** acompanha a **AT04** com os três marcos de tempo; anota fatos de autogestão; pede que as mensagens sejam escritas no papel primeiro.
- **Alunos:** a Pessoa 1 faz o formulário e o `POST`; a Pessoa 2, as regras; os dois, ao mesmo tempo, os pedidos e os papéis; por fim, conferem no outro computador.
- **Recursos:** slides 31 a 37; Visual Studio; Postman; Terminal; GitHub; caderno (AT04).
- **Resultado esperado:** a rota `POST /api/ordens` pronta, com *commit* das duas pessoas.

### E7 — A outra dupla tenta enganar a API (T+185 a T+210, 25 min)

- **Docente:** forma os pares de duplas na **AT05**; confere a lista C1 a C6; valoriza quem encontrou o furo da PRENSA-99.
- **Alunos:** escrevem o esperado de oito pedidos; testam a API da outra dupla, sem mexer no código; escrevem um bilhete; corrigem a própria API; abrem um cartão novo.
- **Recursos:** slides 38 a 41; `Codigo_Fonte/AT05_Testes`; Postman; caderno (AT05).
- **Resultado esperado:** a rota conferida por outra pessoa: a terceira peça do portfólio.

### E8 — Fechamento (T+210 a T+225, 15 min)

- **Docente:** mostra o que já funciona; ouve três mensagens de erro; anuncia a Aula 22; recolhe as folhas.
- **Alunos:** marcam o semáforo; respondem ao filme sem título; dizem se fizeram o que tinham escrito; desligam os servidores e saem das contas.
- **Recursos:** slides 42 a 46; caderno (fechamento).
- **Resultado esperado:** o docente sabe por onde começar a Aula 22 e o que cada dupla deve.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 16 seções curtas:

1. criar um personagem;
2. o formulário e a ficha;
3. o método que cria;
4. a resposta 201;
5. a lista que esquece;
6. a regra em cima do dado;
7. quem confere;
8. um exemplo inteiro;
9. e quando o dado é um número;
10. o pedido com corpo;
11. os códigos de hoje;
12. quando aparece um erro;
13. o que a API ainda deixa passar;
14. para ir além: outra forma de escrever o 201;
15. palavras novas;
16. confira o que você aprendeu.

O exemplo inteiro é de uma coleção de jogos. As atividades são de um campeonato e da oficina. Assim, o material ajuda sem dar a resposta da oficina. **Entregue no intervalo**, depois da Parte B da AT03.

**Apresentação:** `Apresentacao.pptx`, 46 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Os slides 10, 13, 15, 16, 20, 22, 24, 27, 40 e 42 mostram respostas: só projete na conferência.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides, **depois da aula**.
- As demais respostas ficam nas anotações e no gabarito.

**Guias das ferramentas:** os do Visual Studio e do Git são os mesmos de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança. As telas do Postman estão no Guia do Docente, seção 4.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10 e a parte de web, Postman sem conta, Terminal e GitHub. |
| Como criar o projeto | Não se cria projeto hoje: usam-se o do campeonato e o da oficina, da Aula 20. Quem não tem copia a pasta pronta. |
| Passo a passo | Guia do Docente, seção 4 (o Postman) e seção 5, E3 a E6. |
| Código-fonte completo | `Material_do_Docente/Gabaritos/Codigo/`: um projeto para cada atividade (AT03, AT04, AT06 e AT07). |
| Explicação do código | Material Teórico, seções 2 a 8; Guia do Docente, seção 2. |
| Resultado esperado | A API abre a ordem com 201, dá o número e o status, e recusa com 400 o que falta. |
| Exemplos de entrada e saída | A entrada é o corpo do pedido. As saídas estão abaixo. |
| Possíveis erros e correção | Gabarito, seções 4 e 5; Material Teórico, seção 12; Guia do Docente, seção 7. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

O formulário e o método da oficina, no fim da AT04:

```csharp
public class NovaOrdem
{
    [Required(ErrorMessage = "Escreva o equipamento.")]
    public string Equipamento { get; set; } = "";

    [Required(ErrorMessage = "Escreva o problema.")]
    public string Problema { get; set; } = "";
}
```

```csharp
[HttpPost]
public ActionResult<OrdemDeServico> Abrir(NovaOrdem nova)
{
    OrdemDeServico ordem = new OrdemDeServico(proximoNumero, nova.Equipamento, nova.Problema,
        StatusDaOrdem.Aberta, null, null);
    ordens.Add(ordem);
    proximoNumero++;

    return Created($"/api/ordens/{ordem.Numero}", ordem);
}
```

O que a API da oficina respondeu, na execução real de 28/12/2026:

| O pedido | A resposta |
|---|---|
| `POST /api/ordens`, com os dois dados | 201 e a ordem 16, `Aberta` |
| `GET /api/ordens` | 200 e nove ordens |
| `POST`, sem o problema | 400: "Escreva o problema." |
| `POST`, com `{}` | 400, com os dois avisos |
| `POST`, com número 1 e status `Concluida` | 201, com o próximo número e `Aberta` |
| `POST`, com o corpo em *Text* | 415 |
| `POST`, com a máquina PRENSA-99 | 201: a API ainda não confere (Aula 23) |

**Validação técnica (28/12/2026):**

- Todos os projetos do gabarito, o da AT07, o exemplo do Material Teórico e o plano B foram compilados e executados com o .NET SDK 10.0.100. Os pedidos das atividades foram enviados e as respostas, conferidas (`_fontes/codigo_be_a021.py`).
- Os oito cartões da AT02 foram enviados à API, na mesma ordem: as respostas do gabarito são as dela.
- As telas são do **Postman de verdade**, sem conta (`_fontes/capturas_be_a021.py`).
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

`Atividades/Atividades_Aula_021.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Individual, depois em dupla: a tela do personagem (papel) | 20 min |
| AT02 | Em grupos de quatro: o balcão de inscrições (kit de cartões) | 30 min |
| AT03 | Prática guiada, individual: a inscrição no campeonato (Visual Studio e Postman) | 60 min (35 + 25) |
| AT04 | Prática em dupla: abrir uma ordem (Visual Studio, Postman e GitHub) | 60 min |
| AT05 | Em duas duplas: a outra dupla tenta enganar a API (Postman) | 25 min |
| AT06 | Complementar, para quem terminar antes: cadastrar uma máquina | 20 min |
| AT07 | Apoio, para alunos com dificuldade: complete o `POST` | 25 min, no lugar da Parte A e do começo da B da AT03 |

**Atividade não presencial:** nenhuma começa hoje. A BE-NP2b, a coleção de testes, é entre as Aulas 22 e 25. Os pedidos certos e errados guardados hoje no `.http` já fazem parte dela.

Anexos:

- `Atividades/Kit_do_Balcao_AT02.pdf` (3 folhas por grupo);
- a pasta `Codigo_Fonte/`, com o projeto de partida e os pedidos da AT05;
- as tabelas, as listas de verificação e a página de fechamento, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_021.md`. A avaliação é **formativa**, como está na linha BE-A021 do plano de ensino. Nenhum critério da SA4 é fechado hoje.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Rota `POST` com validação, testada no Postman (BE-CT12): parte do BE-SA4-CR01 | Formativa, em dupla; **terceira peça do portfólio** (MSEP p. 128) | Lista C1 a C6, depois do teste de outra dupla | `ApiDaOficina.http` e o projeto no GitHub |
| O que entra e o que sai de acordo com a tabela (BE-CT06): parte do BE-SA4-CR02 | Formativa, em dupla | Lista C1 a C6, itens C3, C4 e C5 | `NovaOrdem.cs` e `ROTAS.md` |
| Autogestão (BE-CS01): parte do BE-SA4-CR08 | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127), a da Aula 19 | Fatos anotados |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página de fechamento do caderno |

**Recuperação:** contínua. Cada etapa é revista antes da seguinte (Critérios, seção 5; MSEP p. 157).

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 28/12/2026)

1. **A pergunta "quem sabe este dado?" vem antes do código,** com a tela de um jogo. É ela que explica o DTO.
2. **"Formulário" é a palavra da aula.** DTO aparece uma vez, com o nome certo, e fica no quadro de palavras novas.
3. **A API é vivida num balcão de papel,** com a mesma conferência que o programa faz depois.
4. **A lista esquece antes de o `static` aparecer.** O 201 que não guardou é o problema; o `static` é a solução.
5. **A lista `static` é dita provisória.** O banco de dados entra na Aula 32, como no plano de ensino.
6. **Duas regras bastam na oficina,** as duas com `[Required]` e mensagem própria. O `[Range]` é da AT06.
7. **As mensagens são escritas para o operador,** no papel, antes do código.
8. **O dado a mais é ignorado,** e não recusado. A turma vê o esperto ficar com o número 17 e o status `Aberta`.
9. **A PRENSA-99 entra de propósito.** É o furo que justifica a Aula 23, e vira cartão no quadro.
10. **O 201 é escrito com `Created`** e o endereço pronto. O `CreatedAtAction` fica no "para ir além".
11. **Quem foi a Pessoa 2 na Aula 20 digita primeiro.** As Partes A e B são em revezamento; a C é ao mesmo tempo, em arquivos diferentes.
12. **Os pedidos são guardados no arquivo `.http`,** sem conta no Postman (decisão do docente na Aula 14).

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática, o assunto em uma página e a preparação;
    - o Postman com corpo, passo a passo, com telas reais;
    - o passo a passo de cada atividade, o registro e os problemas de laboratório.
- `Gabaritos/Gabarito_Aula_021.md` — respostas de todas as atividades e do Material Teórico.
- `Gabaritos/Codigo/` — os projetos prontos.
- `Plano_B/` — testar sem o Postman, o projeto pronto para quem se atrasou e o trabalho sem internet ou sem conta.
- `../Avaliacao/` — critérios e instrumentos da aula, com a recuperação e o registro.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A021 do plano de ensino aprovado: BE-CT06 e BE-CT12 (PC p. 48); 3.2.2, 3.3.2, 3.4.6, 3.4.7, 3.6.2 e 3.6.4 (PC p. 49). BE-CS01 (PC p. 49). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Projeto (p. 118-119), estratégias (p. 120-121), avaliação (p. 125, 127, 128, 129 e 129-133), estratégia desafiadora (p. 137), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 49). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: a troca de papéis no balcão (AT02), a Parte A da AT03 e a da AT04. Se faltar tempo, há uma ordem de cortes no plano B, seção 5. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 16 seções e figuras. |
| Existem exemplos práticos? | Sim: quatro projetos no gabarito, o exemplo dos jogos e o plano B, todos funcionando. |
| Existem atividades contextualizadas? | Sim: a tela do personagem, o campeonato, a coleção de jogos e a oficina da Horizonte. |
| Os exemplos de código estão corretos? | Sim: compilados e executados em 28/12/2026 (seção E). A conferência no laboratório está pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a lista C1 a C6 e a rubrica do BE-SA4-CR08, da Aula 19. |
| Existem instrumentos de avaliação? | Sim: lista de verificação, ficha de observação, portfólio, semáforo e registro. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 28/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: o papel antes da tela, uma novidade por parte, a mesma ideia quatro vezes; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: as rotas da Aula 20, a tabela da Aula 19, o `POST` das Aulas 14 e 15, o DTO da Aula 11 e as propriedades da Aula 3. |
| Está registrada no cronograma? | Sim, BE-A021 no cronograma mestre (ENC-0121, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 28/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 28/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
