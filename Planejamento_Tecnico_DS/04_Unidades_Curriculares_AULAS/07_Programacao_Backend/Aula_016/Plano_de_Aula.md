# BE-A016 — Que endereço é esse? REST, JSON e XML

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 27/12/2026 · **Validação:** aprovada pelo docente responsável em 27/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA3, aprovada em 24/12/2026.
> - BE-A001 a BE-A015 v0.1, aprovadas entre 25 e 27/12/2026.
> - Uma escolha do docente em 27/12/2026: usar o **Insomnia sem conta**, com telas reais.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula tem **duas regras**, uma para cada metade: "o endereço diz a coisa; o método diz a ação" e "o dado é o mesmo; só muda a roupa";
> - a turma **monta pedidos com cartões**, antes do computador;
> - depois **conserta** os endereços de uma API antiga, que fica ligada ao lado da nova;
> - termina com as rotas da oficina, que voltam na SA4.
>
> Empresa, pessoas, times e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A016 |
| Número da aula | 16 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 2º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 11/08/2027 (quarta-feira) no cronograma mestre (ENC-0108). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). No mesmo cronograma, a Aula 17 é em 16/08/2027. |
| Modalidade | Presencial. Segue em casa a atividade não presencial BE-NP2a, entregue na Aula 14. |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 60 h das 195 h presenciais da UC |
| Tema | *Web services*: REST, JSON e XML |
| Situação de aprendizagem | BE-SA3 — Qual framework a Horizonte deve adotar? **Aula 4 de 6 da SA** (Aula 16 da UC): última da Etapa 2, explorar uma API pronta (BE-SA3, seção 13). |
| Pré-requisitos | Os métodos HTTP (Aula 14); os códigos, o `Accept` e o Insomnia (Aula 15); o JSON (Aulas 11 e 14). |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51) |
| Ferramentas | **Insomnia, sem conta**; navegador; Visual Studio 2026 Community com o .NET 10 e a parte de web, para ligar a API e abrir os arquivos XML; kit de cartões e caderno impressos. **Não precisa de internet.** A confirmação dos softwares com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **explicar** o que é um *web service* e o que é um recurso, com um exemplo do dia a dia;
- **corrigir** um endereço que tem uma ação dentro, escolhendo o método, o caminho e o filtro;
- **provar**, no Insomnia, que o endereço corrigido faz o mesmo trabalho;
- **dizer** o que entra e o que sai de cada rota;
- **pedir** o mesmo dado em JSON e em XML e comparar os dois;
- **consertar** um XML com as quatro regras e escrever um do zero;
- **reconhecer** um pedido SOAP e dizer onde está a ação.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT04 | Identificar as características de programação back-end em ambiente web | PC p. 48 | Os endereços (AT01), as rotas corrigidas (AT03), JSON e XML (AT04 e AT05) e a folha individual (AT06) |
| BE-CT06 | Definir os elementos de entrada, processamento e saída para a programação da aplicação web | PC p. 48 | Montar o pedido com as peças certas (AT02) e dizer o que entra e o que sai de cada rota (AT06) |

São as capacidades da linha BE-A016 do plano de ensino aprovado. A BE-NP2a, fora da aula, continua a desenvolver BE-CT08 (PC p. 48) e BE-CS04 (PC p. 49).

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 2 e 2.1 | *Web services*: definição | PC p. 48 | Desenvolvidos: serviço para gente e serviço para programa |
| 2.2 | REST | PC p. 48 | Desenvolvido como um **jeito de desenhar** endereços. As outras regras do estilo não entram |
| 2.2.1 | Recursos | PC p. 48 | Desenvolvido: a coisa, uma delas, as de dentro |
| 2.2.2 | Semântica da URL REST | PC p. 48 | Desenvolvido: é o centro das AT02, AT03 e AT06 |
| 2.3 | Padrão JSON | PC p. 48 | Retomado das Aulas 11 e 14 e comparado com o XML |
| 2.4 e 2.4.1 | XML e sintaxe básica | PC p. 48 | Desenvolvidos: tags, atributos e quatro regras |
| 2.4.2 | Tipos de dados | PC p. 48 | Desenvolvido: no XML tudo é texto; quem confere é o programa |
| 2.4.3 | Formatação | PC p. 48 | Desenvolvido: recuo, listas e os sinais `&amp;` e `&lt;` |

**SOAP.** Está nas recomendações do Plano de Curso (PC p. 51). A BE-SA3 (seção 17) orienta: "só comparar com REST, sem desenvolver". Ocupa 10 minutos (E7) e uma atividade opcional (AT07).

**Fora do recorte de hoje:** escrever uma API (Aulas 17 e 20); desenhar as rotas da API de ordens (Aula 19); ler e escrever XML em C\# (Aula 42); esquemas e *namespaces* do XML, que só são citados quando aparecem na carta SOAP.

### Capacidade socioemocional

**BE-CS04 — Demonstrar autonomia** (PC p. 49) é a capacidade da SA3. Hoje é a **quarta observação, sem nível**, e a última antes da avaliação. As duas APIs ajudam: a nova explica o que estranhou, e a dupla corrige sem chamar o docente. O nível do BE-SA3-CR05 é registrado na Aula 18.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Leitura e Comunicação | Ler um pedido em voz alta (AT02); dar nomes que outra pessoa entende (AT03 e E8) |
| Raciocínio Lógico e Análise de Dados | Descobrir uma regra pelos cartões que sobram (AT02); comparar dois formatos (AT04) |
| Relações Socioprofissionais | Seguir um combinado, mesmo quando há duas respostas certas (AT06 e E8) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: recortar e mover cartões | Dificuldade motora | Kit já recortado; a pessoa dita, e outra monta |
| AT02: ler a missão em voz alta | Ansiedade, gagueira ou timidez | Mostrar o cartão; cuidar da folha de respostas |
| AT02: cartões por cor | Daltonismo | O nome da peça está escrito em cada cartão |
| E5: responder com a mão aberta ou fechada | Dificuldade motora, ou não querer se expor | Escrever "vale" ou "não vale" num papel |
| Insomnia: letra pequena | Baixa visão | **Ctrl e +**; janela maximizada; as telas impressas, ampliadas |
| Insomnia: só em inglês | Quem não lê inglês | O caderno numera cada botão |
| AT05: achar um sinal num texto cheio de tags | Dislexia ou baixa visão | Letra ampliada; a mensagem da API, que diz a linha |
| AT03: oito endereços | Atenção ou organização | A AT08, com as respostas para escolher |
| AT06: escrever o XML à mão | Dificuldade de escrita ou mais tempo | Digitar no Bloco de Notas; explicar falando |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico; o recorte do kit usa tesoura.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Um endereço padronizado é **qualidade** e **usabilidade** para quem programa.
    - Um `GET` que não apaga nada é **integridade** e **segurança**.
- **Na indústria:** sistemas novos conversam em JSON e no estilo REST. Muitos dos antigos falam XML e SOAP. Quem trabalha com integração lê os dois.
- **Um exemplo público:** a nota fiscal eletrônica brasileira é um arquivo XML.

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos, ambiente e recomendação do SOAP | PC p. 48, 49 e 51 |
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
| E1 | T+0 a T+15 | 15 | O caminho de hoje e a dúvida da Aula 15 (3); AT01 (12) | Exposição dialogada; atividade individual |
| E2 | T+15 a T+45 | 30 | Serviço, coisa e ação (10); AT02: recortar (3), montar (12), conferir (5) | Exposição dialogada; **trabalho em grupo** |
| E3 | T+45 a T+95 | 50 | O link que apaga (8); AT03: preparar (4), consertar (28), conferência (10) | Demonstração; **atividade prática** em dupla |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E4 | T+95 a T+130 | 35 | Como se lê um XML (5); AT04: Parte A (10), Parte B (10), conferência (10) | Exposição dialogada; atividade prática em dupla |
| E5 | T+130 a T+170 | 40 | As quatro regras (8); AT05: Parte A (14), Parte B (10), conferência (8) | Exposição dialogada; atividade prática em dupla |
| E6 | T+170 a T+200 | 30 | AT06: rotas (14), XML e comparação (10), conferência (6) | Atividade individual |
| E7 | T+200 a T+210 | 10 | REST e SOAP (5); a carta, ao vivo (5) | Exposição dialogada; demonstração |
| E8 | T+210 a T+225 | 15 | O combinado da equipe (3); a pesquisa em casa (5); onde estamos (1); antes de sair (5); próxima aula (1) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 15 + 30 + 50 + 35 + 40 + 30 + 10 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- retomada (E1): 15 min;
- grupo, com o kit (E2): 30 min;
- prática no computador, com as exposições (E3, E4 e E5): 125 min;
- atividade individual (E6): 30 min;
- SOAP (E7): 10 min;
- fechamento (E8): 15 min.

### E1 — O que este endereço faz? (T+0 a T+15, 15 min)

- **Docente:** retoma a frase do semáforo que teve mais vermelhos na Aula 15 (3 min); aplica a **AT01** e confere (8 + 4 min).
- **Alunos:** dizem o que seis endereços fazem só pela leitura, dão uma nota a cada um e apontam o que dá medo.
- **Recursos:** slides 1 a 6; caderno (AT01).
- **Resultado esperado:** a turma percebe que os endereços fáceis falam de coisas.

### E2 — Monte o pedido (T+15 a T+45, 30 min)

- **Docente:** apresenta *web service*, recurso e as cinco ações (10 min), **sem** montar nenhum endereço; acompanha a **AT02** com perguntas; pede a regra a um grupo antes de mostrá-la.
- **Alunos:** montam oito pedidos com cartões; leem cada um em voz alta; descobrem por que os cartões pretos sobraram.
- **Recursos:** slides 7 a 14; `Atividades/Kit_Monte_o_Pedido_AT02.pdf`; caderno (AT02).
- **Resultado esperado:** a turma diz, com as palavras dela, que o endereço diz a coisa e o método diz a ação.

### E3 — Conserte os endereços (T+45 a T+95, 50 min)

- **Docente:** clica num link que apaga uma ficha (8 min); acompanha a **AT03** (32 min); confere a tabela e o time 99 (10 min); indica a AT08 a quem precisar.
- **Alunos:** escrevem o endereço corrigido **antes** de testar; leem o corpo da resposta quando não dá certo; comparam as duas portas.
- **Recursos:** slides 15 a 22; `Codigo_Fonte/AT03_DuasPortas`; Insomnia; navegador; quadro de consulta da Aula 15.
- **Resultado esperado:** a tabela de rotas corrigida, com os oito códigos.

### Intervalo (15 min, não letivo)

O slide 23 fica na tela. A API e o Insomnia podem ficar abertos. É a hora de entregar o Material Teórico.

### E4 — O mesmo dado, em duas roupas (T+95 a T+130, 35 min)

- **Docente:** mostra um jogo de uma loja nos dois formatos e as partes de um XML (5 min); acompanha a **AT04** (20 min); confere os três usos (10 min).
- **Alunos:** pedem o mesmo time em JSON e em XML; copiam seis dados dos dois lados; descobrem uma diferença; veem que o projeto do Visual Studio é um XML.
- **Recursos:** slides 24 a 30; Insomnia; Visual Studio; caderno (AT04); Material Teórico, seções 6 a 10.
- **Resultado esperado:** a comparação JSON × XML e a pergunta certa: "que formato o outro lado recebe?".

### E5 — Conserte o XML (T+130 a T+170, 40 min)

- **Docente:** apresenta as quatro regras, uma de cada vez (8 min); acompanha a **AT05** (24 min); confere a diferença entre XML bem escrito e dado certo (8 min); indica a AT07 a quem terminar.
- **Alunos:** mandam quatro fichas com erro, leem a mensagem, consertam; escrevem a ficha da Vivi do zero.
- **Recursos:** slides 31 a 37; `Fichas/ficha_1.xml` a `ficha_4.xml`; Insomnia; caderno (AT05); Material Teórico, seção 8.
- **Resultado esperado:** quatro códigos 201 e um XML escrito sem modelo.

### E6 — As rotas da oficina (T+170 a T+200, 30 min)

- **Docente:** aplica a **AT06** sem ajudar nas rotas; recolhe as folhas; confere em voz alta.
- **Alunos:** corrigem quatro rotas de um sistema novo; dizem o que entra e o que sai; escrevem uma ordem em XML; comparam os formatos.
- **Recursos:** slides 38 a 41; caderno (AT06, frente e verso).
- **Resultado esperado:** a evidência individual da aula.

### E7 — Outro jeito: SOAP (T+200 a T+210, 10 min)

- **Docente:** mostra o mesmo pedido em REST e em SOAP; envia a carta ao vivo e pede um time que não existe.
- **Alunos:** dizem onde está a ação em cada um. Quem fez a AT07 conta o que achou.
- **Recursos:** slides 42 e 43; Insomnia; `Fichas/carta_soap.xml`; Material Teórico, seção 11.
- **Resultado esperado:** a turma reconhece um SOAP quando encontrar um. **Ninguém desenvolve.**

### E8 — Fechamento (T+210 a T+225, 15 min)

- **Docente:** mostra por que uma equipe combina os nomes; atende as últimas dúvidas da BE-NP2a; recolhe o semáforo; anuncia a Aula 17.
- **Alunos:** dizem quantas fichas da pesquisa estão prontas; marcam o semáforo e como resolveram quando travaram; fecham os programas.
- **Recursos:** slides 44 a 48; caderno (fechamento).
- **Resultado esperado:** o docente sabe por onde começar a Aula 17 e quem precisa de ajuda na pesquisa.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 14 seções curtas:

1. site para gente, serviço para programas;
2. REST: coisas e ações;
3. as peças de um endereço;
4. antes e depois;
5. por que um `GET` nunca apaga;
6. o mesmo dado, em duas roupas;
7. JSON: o que você já sabe, com nome;
8. XML: tags que abrem e fecham;
9. tipos de dados: quem sabe que é número?;
10. JSON ou XML?;
11. SOAP: a ação dentro da carta;
12. consulta rápida;
13. palavras novas;
14. confira o que você aprendeu.

Os exemplos das explicações são de uma loja de jogos. Os das atividades são do campeonato. Assim, o material ajuda sem dar a resposta. **Entregue no intervalo**, depois da AT03.

**Apresentação:** `Apresentacao.pptx`, 48 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- O slide 21 traz a tabela de rotas corrigida: só projete na conferência.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides, **depois da aula**.
- As demais respostas ficam nas anotações e no gabarito.

**Guias das ferramentas:** o do Visual Studio é o mesmo de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança. O Insomnia está no Guia do Docente, seção 4, e no da Aula 15.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10, Insomnia sem conta e navegador. |
| Como criar o projeto | O projeto já vem pronto: `Codigo_Fonte/AT03_DuasPortas`. O docente copia a pasta para o computador do projetor e abre (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 4 (as ferramentas) e seção 5, E3, E4, E5 e E7. |
| Código-fonte completo | Na pasta do projeto: o `Program.cs` e as pastas `Campeonato`, `Dados`, `Paginas` e `Servidor`. As fichas da AT05 e a carta da AT07 estão em `Fichas`. As fichas consertadas: `Material_do_Docente/Gabaritos/Codigo/`. |
| Explicação do código | Duas portas para o mesmo cadastro: a antiga, em `/antiga`, e a nova, em `/api`. A nova escreve JSON ou XML, conforme o `Accept`. O código é assunto das Aulas 17 e 20: **hoje não é explicado**. |
| Resultado esperado | A turma vê a mesma ação feita por um endereço ruim e por um bom, e o mesmo dado em dois formatos. |
| Exemplos de entrada e saída | A entrada é o pedido. As saídas estão abaixo. |
| Possíveis erros e correção | Gabarito, seções 3 a 6, e Guia do Docente, seções 4 e 7. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

Execução real, na porta nova (as rotas da AT03):

```text
  1 14:52:37  GET /api/times                                    200     listou os times
  2 14:52:37  GET /api/times/1                                  200     mostrou o time 1
  3 14:52:37  GET /api/times/1/jogadores                        200     listou os jogadores do time 1
  4 14:52:37  GET /api/jogadores?posicao=Gol                    200     listou 1 de 6 fichas
  5 14:52:37  POST /api/jogadores                               201     criou a ficha 7
  6 14:52:37  PATCH /api/jogadores/3                            200     trocou só posicao na ficha 3
  7 14:52:37  DELETE /api/jogadores/4                           204     apagou a ficha 4
  8 14:52:37  GET /api/times                                    200     listou os times, em XML
```

**Validação técnica (27/12/2026):**

- A API foi compilada e executada com o .NET SDK 10.0.100. Foram testados os pedidos das AT03, AT04, AT05, AT07 e AT08, as quatro fichas com erro e consertadas, a ficha da Vivi e os erros que a turma pode cometer (`_fontes/codigo_be_a016.py testar`).
- As opções erradas da AT08 e as seis situações da recuperação foram enviadas num teste à parte (`_fontes/codigo_be_a016.py conferir`). Nenhuma opção errada muda o cadastro.
- Os pedidos foram enviados pelo **Insomnia 13.5.0 de verdade, sem conta**, e as telas do material saíram dali (`_fontes/capturas_be_a016.py`). Nesse teste apareceram as armadilhas descritas no Guia do Docente, seção 4.
- A página da API antiga foi aberta no Microsoft Edge.
- As telas em texto foram comparadas, linha por linha, com as execuções (`_fontes/confere_textos_be.py`). A hora de cada pedido muda.
- As regras do XML foram conferidas na norma (W3C, XML 1.0, 5ª edição); o método seguro, na RFC 9110, seção 9.2.1; o 500 do SOAP, na nota do SOAP 1.1.

**Não testado:**

- o **clique** em *Enviar solicitação*, dentro do Visual Studio, no arquivo do plano B;
- a edição Community do Visual Studio;
- o Insomnia num computador da escola: a rede ou a TI podem bloquear. Há um plano B com o Postman e outro com o arquivo de pedidos;
- os tempos com uma turma real.

**Pendente (PEN-05):** conferir no laboratório o Insomnia **sem conta** e o Visual Studio com o .NET 10 e a parte de web, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_016.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Individual: o que este endereço faz? (papel) | 12 min |
| AT02 | Em equipe: monte o pedido (kit de cartões) | 20 min |
| AT03 | Prática guiada, em dupla: conserte os endereços (Insomnia) | 32 min + 10 de conferência |
| AT04 | Prática em dupla: o mesmo time, em duas roupas (Insomnia) | 20 min + 10 de conferência |
| AT05 | Prática em dupla: conserte o XML (Insomnia) | 24 min + 8 de conferência |
| AT06 | Desafio profissional, individual: as rotas da oficina (papel) | 24 min + 6 de conferência |
| AT07 | Complementar, para quem terminar antes: a carta do serviço antigo | 20 min |
| AT08 | Apoio, para alunos com dificuldade: a AT03 com respostas para escolher | 42 min, no lugar do enunciado da AT03 |

**Atividade não presencial:** a BE-NP2a, entregue na Aula 14, continua até a Aula 17, quando as três fichas são conferidas no começo. Hoje há 5 minutos para as últimas dúvidas.

Anexos:

- `Atividades/Kit_Monte_o_Pedido_AT02.pdf` (3 folhas por grupo);
- a pasta `Codigo_Fonte/`, com a API e as fichas;
- as tabelas e a página de fechamento, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_016.md`. A avaliação é **formativa**, como está na linha BE-A016 do plano de ensino.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| As rotas da oficina (BE-CT04 e BE-CT06) | Formativa, individual | Lista R1 a R5 (MSEP p. 129-133) | A folha da AT06: rotas corrigidas e comparação JSON × XML |
| Rotas corrigidas e comparação (BE-CT04) | Formativa, em dupla | Conferência coletiva | A tabela da AT03 e a da AT04 |
| Autonomia, **quarta observação** do BE-SA3-CR05 (BE-CS04) | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127) | Fatos anotados |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página de fechamento do caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 27/12/2026)

1. **Uma API com duas portas.** A antiga é mal desenhada **de propósito**. A turma compara as duas em vez de só ouvir que uma é melhor.
2. **Os cartões vêm antes do computador.** Os pretos trazem ações para o endereço. Eles sobram na mesa, e a regra aparece daí.
3. **Um link que apaga de verdade.** Fica só na máquina da aula. Mostra por que um `GET` não pode mudar nada.
4. **O endereço é escrito antes do teste**, e a API nova explica o que estranhou. É também treino de autonomia.
5. **REST é apresentado como um jeito de desenhar endereços.** As outras regras do estilo ficam fora: não ajudam quem está começando.
6. **O XML é pedido pelo `Accept`**, a etiqueta da Aula 15. Não há um endereço para cada formato.
7. **As explicações usam uma loja de jogos; as atividades, o campeonato.** Quem lê o slide ainda precisa pensar.
8. **O Material Teórico sai no intervalo,** depois da AT03, porque traz um "antes e depois" parecido.
9. **O SOAP é só mostrado,** em 10 minutos, como pede a BE-SA3. A AT07 é opcional.
10. **A AT06 usa as rotas da oficina.** É um rascunho: o desenho de verdade é da Aula 19.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática, o assunto em uma página e a preparação;
    - o Insomnia, passo a passo, com telas reais e as armadilhas;
    - o passo a passo de cada atividade, o registro, os problemas de laboratório e o plano B.
- `Gabaritos/Gabarito_Aula_016.md` — respostas de todas as atividades e do Material Teórico.
- `Gabaritos/Codigo/` — as quatro fichas consertadas.
- `Plano_B/Pedidos_da_Aula_016.http` — os pedidos da aula, para quando o Insomnia não abrir. Não traz as respostas da AT03.
- `../Avaliacao/` — critérios e instrumentos da aula, com seis situações para a recuperação.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A016 do plano de ensino aprovado: BE-CT04 e BE-CT06; 2, 2.1, 2.2, 2.2.1, 2.2.2, 2.3, 2.4 e 2.4.1 a 2.4.3 (PC p. 48). SOAP, nas recomendações (PC p. 51). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Pesquisa aplicada (p. 114-115), estratégias (p. 121), avaliação (p. 125, 127, 129 e 129-133), estratégia desafiadora (p. 137), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 48). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: as oito missões da AT02, os oito endereços da AT03 e o XML escrito à mão na AT06. Se faltar tempo, a ficha 4 da AT05 pode ser feita no projetor. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 14 seções e figuras. |
| Existem exemplos práticos? | Sim: uma API que funciona, com duas portas e dois formatos. |
| Existem atividades contextualizadas? | Sim: endereços de sites, o campeonato, as fichas de inscrição e as ordens da oficina. |
| Os exemplos de código estão corretos? | Sim: compilados, executados e enviados pelo Insomnia em 27/12/2026 (seção E). O clique no arquivo do plano B e a conferência no laboratório estão pendentes (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a lista R1 a R5 e a quarta observação do BE-SA3-CR05. |
| Existem instrumentos de avaliação? | Sim: lista de verificação, ficha de observação, semáforo, registro e situações de recuperação. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 27/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: duas regras; o papel antes da tela; apoio (AT08) e extra (AT07). |
| Possui conexão com as aulas anteriores? | Sim: os métodos da Aula 14, o `Accept` e o quadro da Aula 15, o mesmo campeonato. |
| Está registrada no cronograma? | Sim, BE-A016 no cronograma mestre (ENC-0108, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 8 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 27/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 27/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
