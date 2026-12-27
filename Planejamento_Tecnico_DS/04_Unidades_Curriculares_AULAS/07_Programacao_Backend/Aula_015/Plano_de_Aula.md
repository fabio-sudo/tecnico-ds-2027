# BE-A015 — De quem é a vez? Códigos de status, cabeçalhos e tipos de mídia

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 27/12/2026 · **Validação:** aprovada pelo docente responsável em 27/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA3, aprovada em 24/12/2026.
> - BE-A001 a BE-A014 v0.1, aprovadas entre 25 e 27/12/2026.
> - Uma escolha do docente em 27/12/2026: usar o **Insomnia sem conta**, com telas reais.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula tem **uma regra**: o primeiro número do código diz de quem é a vez;
> - a turma descobre a regra num **jogo de cartas**, antes do computador;
> - depois **provoca** cada família no Insomnia, com um portal pronto que erra de propósito;
> - tudo vai para um **quadro de consulta**: ninguém decora.
>
> Empresa, pessoas, times, arquivos e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A015 |
| Número da aula | 15 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 2º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 09/08/2027 (segunda-feira) no cronograma mestre (ENC-0106). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). No mesmo cronograma, a Aula 16 é em 11/08/2027 e a Aula 17, em 16/08/2027. |
| Modalidade | Presencial. Segue em casa a atividade não presencial BE-NP2a, entregue na Aula 14. |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 56,25 h das 195 h presenciais da UC |
| Tema | Códigos de status, cabeçalhos e tipos de mídia |
| Situação de aprendizagem | BE-SA3 — Qual framework a Horizonte deve adotar? **Aula 3 de 6 da SA** (Aula 15 da UC): Etapa 2, explorar uma API pronta (BE-SA3, seção 13). |
| Pré-requisitos | Os métodos HTTP e a leitura de uma resposta (Aula 14) e o F12 do navegador (Aula 13). |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51) |
| Ferramentas | **Insomnia, sem conta**; navegador com o F12; Visual Studio 2026 Community com o .NET 10 e a parte de web, para ligar o portal; kit do jogo, quadro e caderno impressos. **Não precisa de internet.** A confirmação dos softwares com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **dizer** de quem é a vez de agir, pelo primeiro número do código, inclusive com um código que nunca viu;
- **provocar** uma resposta de cada família e ler o código e o corpo;
- **explicar** a diferença entre um erro do pedido (4XX) e um erro do servidor (5XX);
- **ler** as etiquetas de um pedido e mudar uma delas para obter outro formato, outro idioma ou acesso;
- **separar** `Accept` (o que quero receber) de `Content-Type` (o que está dentro);
- **achar** o tipo de mídia de um arquivo e explicar o que acontece quando ele está errado;
- **montar** o próprio quadro de consulta: código, significado e quem precisa agir.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT04 | Identificar as características de programação back-end em ambiente web | PC p. 48 | As cinco famílias (AT02), as respostas do portal (AT03), os cabeçalhos (AT04), os tipos de mídia (AT05) e o quadro individual (AT06) |

É a capacidade da linha BE-A015 do plano de ensino aprovado. A AT01 retoma os códigos vistos na Aula 14. A BE-NP2a, fora da aula, continua a desenvolver BE-CT08 (PC p. 48) e BE-CS04 (PC p. 49).

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 3.4 | Cabeçalhos HTTP | PC p. 49 | Desenvolvido: o que são, quem escreve e o que mudam |
| 3.4.1 a 3.4.5 | Host, Accept, User-Agent, Request Method, Accept-Language | PC p. 49 | Reconhecidos no espelho; Accept e Accept-Language são **usados**. O Request Method é o método da Aula 14, que as ferramentas mostram junto dos cabeçalhos |
| 3.4.6 e 3.4.7 | Content-Type e application/json | PC p. 49 | Desenvolvidos: a etiqueta certa, a errada e o 415 |
| 3.4.8 | Authorization | PC p. 49 | Iniciado: mostrar um crachá. Autenticação é das Aulas 48 e 49 |
| 3.5, 3.5.1 a 3.5.5 | *Media types*: application, text, video, image, vnd | PC p. 49 | Desenvolvidos: um arquivo de cada tipo |
| 3.6, 3.6.1 a 3.6.5 | Códigos de status, de 1XX a 5XX | PC p. 49 | Desenvolvidos: a regra das famílias e onze códigos provocados |
| 5.2.3 | Insomnia | PC p. 50 | Iniciado: enviar pedidos, etiquetas e ler respostas, sem conta |

**Por que tantos itens numa aula.** A BE-SA3 (seção 17) já previa: eles são **reconhecidos num quadro de consulta** e praticados aos poucos nas aulas seguintes; não devem ser decorados.

**Fora do recorte de hoje:** REST, JSON × XML e a escolha do formato (Aula 16); escrever uma API que devolve esses códigos (Aulas 17 e 20); login e proteção de verdade (Aulas 48 e 49). Cookies, cache e CORS não entram. O 403 aparece no Material Teórico e na AT07.

### Capacidade socioemocional

**BE-CS04 — Demonstrar autonomia** (PC p. 49) é a capacidade da SA3. Hoje é a **terceira observação, sem nível**. O quadro de consulta é, ele mesmo, uma ferramenta de autonomia: a pessoa procura antes de perguntar. O nível do BE-SA3-CR05 é registrado na Aula 18.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Leitura e Comunicação | Relatar um erro com fatos: "mandei isto, voltou aquilo" (E8); escrever significados com as próprias palavras (AT06) |
| Raciocínio Lógico e Análise de Dados | Descobrir uma regra a partir de dezesseis casos (AT02); mudar uma coisa por vez e comparar (AT04) |
| Planejamento e Organização do Trabalho | Montar um material de consulta ao longo do dia (AT06) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: ler a carta em voz alta | Ansiedade, gagueira ou timidez | Mostrar a carta em vez de ler; cuidar das placas |
| AT02: recortar e manusear cartas | Dificuldade motora | Cartas já recortadas |
| Final: mostrar a resposta com os dedos | Dificuldade motora, ou não querer se expor | Escrever o número num papel; outra pessoa do grupo mostra |
| Final: 30 segundos | Mais tempo para ler ou decidir | Projetar a situação e lê-la em voz alta; contar o tempo depois da leitura |
| Códigos verdes, amarelos e vermelhos no Insomnia | Daltonismo | Ler o **número**: a cor repete a informação |
| Insomnia e F12: letra pequena | Baixa visão | **Ctrl e +**; janela maximizada; as telas impressas, ampliadas |
| Insomnia: só em inglês | Quem não lê inglês | O caderno numera cada botão; as palavras usadas estão no Material Teórico |
| AT05: vídeo | Baixa visão ou surdez | O vídeo é curto e **não tem som**. O que se pede é o tipo, e não o conteúdo |
| AT03: dez pedidos | Atenção ou organização | A AT08, com as respostas para escolher |
| AT06: escrever o quadro | Dificuldade de escrita ou mais tempo | Desenhos e setas valem; explicar falando |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico; o recorte do kit usa tesoura.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - O 500 que não conta o motivo para quem pediu, e conta para quem cuida: **segurança** e **robustez**.
    - Os códigos e os tipos de mídia são **normas** públicas: qualquer programa do mundo entende.
- **Na indústria:** quando dois sistemas não conversam, a primeira pergunta é "que código voltou?". Ela separa, em segundos, o que é problema de quem pede e o que é de quem responde.
- **Duas ferramentas para a mesma tarefa:** Postman e Insomnia. O que se aprende é o pedido, e não o botão.

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 48 a 51 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Função F1 | PC p. 13 |
| Elementos do plano de aula | MSEP p. 143 |
| Pesquisa aplicada e estratégia desafiadora | MSEP p. 114-115 e 137 |
| Exposição dialogada e atividade prática | MSEP p. 121 |
| Gameficação: o jogo dos códigos, com o objetivo definido pela BE-CT04 | MSEP p. 123 |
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
| E1 | T+0 a T+15 | 15 | O caminho de hoje e a dúvida da Aula 14 (3); AT01 (12) | Exposição dialogada; atividade individual |
| E2 | T+15 a T+45 | 30 | AT02, o jogo: preparar (5), separar (12), descobrir (5), testar (8) | **Gameficação** |
| E3 | T+45 a T+95 | 50 | O portal e o Insomnia (10); AT03 (30) e conferência (10) | Demonstração; **atividade prática** em dupla |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E4 | T+95 a T+140 | 45 | A etiqueta (8); AT04, Parte A (9) e Parte B (18); conferência (10) | Demonstração; atividade prática em dupla |
| E5 | T+140 a T+175 | 35 | Os tipos de mídia e o F12 (7); AT05 (20) e conferência (8) | Demonstração; atividade prática em dupla |
| E6 | T+175 a T+190 | 15 | AT06: terminar o quadro (7), usar (5), conferir (3) | Atividade individual |
| E7 | T+190 a T+210 | 20 | AT02, a final: regras (2), dez rodadas (15), o código que não existe (3) | **Gameficação** |
| E8 | T+210 a T+225 | 15 | Relatar um erro (3); a pesquisa em casa (5); onde estamos (1); antes de sair (5); próxima aula (1) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 15 + 30 + 50 + 45 + 35 + 15 + 20 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- retomada (E1): 15 min;
- jogo (E2 e E7): 50 min;
- prática no computador, com as demonstrações (E3, E4 e E5): 130 min;
- quadro individual (E6): 15 min;
- fechamento (E8): 15 min.

### E1 — De quem é a vez? (T+0 a T+15, 15 min)

- **Docente:** retoma a frase do semáforo que teve mais vermelhos na Aula 14 e devolve os arquivos de pedidos comentados (3 min); aplica a **AT01** e confere (8 + 4 min). Não confirma a suspeita sobre o primeiro número.
- **Alunos:** dizem quem precisa agir em cinco respostas de um balcão; separam sete códigos da Aula 14.
- **Recursos:** slides 1 a 6; caderno (AT01).
- **Resultado esperado:** a turma desconfia de que o primeiro número quer dizer alguma coisa.

### E2 — Jogo dos códigos, primeiro tempo (T+15 a T+45, 30 min)

- **Docente:** organiza grupos de três ou quatro; ouve as discussões sem corrigir; pede a regra a dois grupos; testa com cinco códigos novos; entrega o Quadro de Consulta e o Material Teórico.
- **Alunos:** separam dezesseis situações por quem precisa agir; olham os números e descobrem a regra; preenchem a parte 1 do quadro.
- **Recursos:** slides 7 a 12; `Atividades/Kit_do_Jogo_dos_Codigos_AT02.pdf`; `Atividades/Quadro_de_Consulta_AT06.pdf`; caderno (AT02).
- **Resultado esperado:** a turma diz de quem é a vez num código que não estava nas cartas.

### E3 — Provocar cada família (T+45 a T+95, 50 min)

- **Docente:** liga o portal e mostra o Insomnia sem conta (10 min); acompanha a **AT03** (30 min), com atenção ao pedido 8; confere os motivos dos erros e os dois recados do 500 (10 min); indica a AT08 a quem precisar.
- **Alunos:** escrevem o palpite; enviam oito pedidos no Insomnia e abrem dois endereços no navegador; procuram na janela preta o motivo do 500; preenchem a parte 2 do quadro.
- **Recursos:** slides 13 a 22; `Codigo_Fonte/AT03_PortalDoCampeonato`; Insomnia; navegador; Material Teórico, seções 3 a 6.
- **Resultado esperado:** a dupla provocou as cinco famílias e explica por que, no 500, não havia nada errado no pedido.

### Intervalo (15 min, não letivo)

O slide 23 fica na tela. O portal e o Insomnia podem ficar abertos.

### E4 — As etiquetas do pacote (T+95 a T+140, 45 min)

- **Docente:** compara o pedido com um pacote dos Correios e escreve uma etiqueta ao vivo (8 min); acompanha a **AT04** (27 min); confere os seis significados (10 min).
- **Alunos:** comparam as etiquetas do navegador e do Insomnia; mudam idioma, formato e crachá, um por vez; mandam uma ficha certa com a etiqueta errada; preenchem a parte 3 do quadro.
- **Recursos:** slides 24 a 30; caderno (AT04); Material Teórico, seções 7, 8 e 10.
- **Resultado esperado:** a turma completa sozinha: "Accept é o que eu quero; Content-Type é o que está dentro".

### E5 — Que tipo é este arquivo? (T+140 a T+175, 35 min)

- **Docente:** mostra a família e o formato e acha um tipo no F12 (7 min); acompanha a **AT05** (20 min); confere o escudo trocado (8 min); indica a AT07 a quem terminar.
- **Alunos:** acham o tipo de seis arquivos; explicam por que dois arquivos iguais aparecem de jeitos diferentes; preenchem a parte 4 do quadro.
- **Recursos:** slides 31 a 36; navegador com o F12; caderno (AT05); Material Teórico, seção 9.
- **Resultado esperado:** a turma troca "está estragado" por "o Content-Type está errado".

### E6 — Meu quadro de consulta (T+175 a T+190, 15 min)

- **Docente:** aplica a **AT06** sem ajudar na segunda parte; confere em voz alta; recolhe a folha.
- **Alunos:** terminam o quadro com as próprias palavras; usam-no em quatro situações, uma delas com um código que não está lá.
- **Recursos:** slides 37 e 38; quadro; caderno (AT06).
- **Resultado esperado:** o quadro completo, que é a evidência da aula, e o 422 resolvido pela família.

### E7 — Jogo dos códigos, a final (T+190 a T+210, 20 min)

- **Docente:** lê dez situações, conta 30 segundos e sorteia o grupo que explica; fecha com um código que não existe.
- **Alunos:** consultam só o quadro; mostram a família com os dedos ou num papel; dizem quem age e o que faz.
- **Recursos:** slides 39 a 50; quadro; caderno (AT02, a final).
- **Resultado esperado:** a turma decide sem procurar o número exato. O placar não vira nota.

### E8 — Fechamento (T+210 a T+225, 15 min)

- **Docente:** mostra como se relata um erro; atende dúvidas da BE-NP2a (no máximo duas em voz alta); recolhe a AT06 e o semáforo; anuncia a Aula 16.
- **Alunos:** contam em que ponto está a pesquisa; marcam o semáforo e como resolveram quando travaram; apagam a planilha baixada e fecham os programas.
- **Recursos:** slides 51 a 55; caderno (fechamento).
- **Resultado esperado:** o docente sabe por onde começar a Aula 16 e quem precisa de ajuda na pesquisa.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 14 seções curtas:

1. a resposta diz de quem é a vez;
2. as cinco famílias;
3. os que dão certo: 1, 2 e 3;
4. quando a vez é de quem pediu: 4XX;
5. quando a vez é de quem cuida do servidor: 5XX;
6. Insomnia: outro cliente;
7. as etiquetas: cabeçalhos HTTP;
8. Accept e Content-Type: não confunda;
9. os tipos de mídia;
10. o crachá;
11. o formulário de um site também faz isso;
12. como investigar, em quatro passos;
13. palavras novas;
14. confira o que você aprendeu.

As telas são capturas reais do Insomnia, do navegador e da janela do portal. As respostas em JSON são as das execuções reais.

**Apresentação:** `Apresentacao.pptx`, 55 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Doze slides são da final do jogo: as regras, um para cada rodada e o desempate.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides, **depois da aula**.
- As respostas ficam nas anotações e no gabarito.

**Guias das ferramentas:** o do Visual Studio é o mesmo de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança. O Insomnia está no Material Teórico, seção 6, e no Guia do Docente, seção 4.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10, Insomnia sem conta e navegador com o F12. |
| Como criar o projeto | O projeto já vem pronto: `Codigo_Fonte/AT03_PortalDoCampeonato`. O docente copia a pasta para o computador do projetor e abre (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 4 (as ferramentas) e seção 5, E3, E4 e E5. |
| Código-fonte completo | Na pasta do projeto: o `Program.cs` e as pastas `Jogadores`, `Paginas` e `Servidor`. O conserto da AT07: `Material_do_Docente/Gabaritos/Codigo/Cadastro_consertado.cs`. |
| Explicação do código | É a API da Aula 14 com páginas, arquivos, um aviso em três idiomas, uma área com crachá e um erro de propósito na média. O código é assunto das Aulas 17 e 20: **hoje não é explicado**, fora o método `Media`, na AT07. |
| Resultado esperado | A turma vê as cinco famílias em respostas de verdade e muda uma resposta só trocando a etiqueta. |
| Exemplos de entrada e saída | A entrada é o pedido. As saídas estão abaixo. |
| Possíveis erros e correção | Gabarito, seções 3 e 4, e Guia do Docente, seções 4 e 7. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

Execução real (os dez pedidos da AT03):

```text
  1 13:42:23  GET /api/jogadores                  200     mostrou 6 de 6
  2 13:42:23  POST /api/jogadores                 400     nada mudou
  3 13:42:23  POST /api/jogadores                 201     criou a ficha 7
  4 13:42:23  DELETE /api/jogadores/6             204     apagou a ficha 6
  5 13:42:23  GET /api/jogadores/99               404     nada mudou
  7 13:42:23  DELETE /api/jogadores               405     nada mudou
  8 13:42:23  GET /api/sumula                     401     nada mudou
 14 13:42:23  GET /api/media?time=Amarelo         500     ERRO NOSSO: DivideByZeroException em Cadastro.cs, linha 69
 15 13:42:23  GET /ranking                        301     disse que mudou para /artilharia
 16 13:42:23  GET /artilharia                     200     montou a artilharia
 17 13:42:23  GET /ao-vivo/canal                  101     abriu a conversa ao vivo
```

**Validação técnica (27/12/2026):**

- O portal foi compilado e executado com o .NET SDK 10.0.100. Foram testados todos os pedidos das AT03 a AT05 e AT07, o conserto do 500 e os erros que a turma pode cometer, com a mensagem de cada um (`_fontes/codigo_be_a015.py testar`).
- Os pedidos também foram enviados pelo **Insomnia 13.5.0 de verdade, sem conta**, e as telas do material saíram dali (`_fontes/capturas_be_a015.py`). Nesse teste apareceram as armadilhas descritas no Guia do Docente, seção 4.
- As páginas `/ranking`, `/ao-vivo` e `/arquivos` foram abertas no Microsoft Edge com o F12: 301, 101 e os seis tipos.
- Os dois escudos são iguais, byte por byte. Só a etiqueta muda.
- Os 13 pedidos do plano B foram lidos do arquivo e enviados por programa, com os códigos esperados.
- As telas em texto foram comparadas, linha por linha, com as execuções (`_fontes/confere_textos_be.py`). A hora de cada pedido muda.
- A regra das famílias foi conferida na norma do HTTP (RFC 9110, seção 15), e os tipos de mídia, na lista da IANA.

**Não testado:**

- o **clique** em *Enviar solicitação*, dentro do Visual Studio, no arquivo do plano B;
- a edição Community do Visual Studio;
- o Insomnia num computador da escola: a rede ou a TI podem bloquear. Há um plano B com o Postman e outro com o arquivo de pedidos;
- os tempos com uma turma real.

**Pendente (PEN-05):** conferir no laboratório o Insomnia **sem conta**, o F12 e o Visual Studio com o .NET 10 e a parte de web, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_015.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Individual: de quem é a vez? (papel) | 12 min |
| AT02 | Em equipe: jogo dos códigos (kit de papel) | 30 min + 20 min na final |
| AT03 | Prática guiada, em dupla: provocar cada família (Insomnia e navegador) | 30 min + 10 de conferência |
| AT04 | Prática em dupla: mude uma etiqueta (Insomnia) | 27 min + 10 de conferência |
| AT05 | Prática em dupla: que tipo é este arquivo? (navegador) | 20 min + 8 de conferência |
| AT06 | Individual: meu quadro de consulta (papel) | 15 min |
| AT07 | Complementar, para quem terminar antes: conserte o servidor | 20 min |
| AT08 | Apoio, para alunos com dificuldade: a AT03 com respostas para escolher | 40 min, no lugar do enunciado da AT03 |

**Atividade não presencial:** a BE-NP2a, entregue na Aula 14, continua até a Aula 17. Hoje há 5 minutos para dúvidas.

Anexos:

- `Atividades/Kit_do_Jogo_dos_Codigos_AT02.pdf` (3 folhas por grupo);
- `Atividades/Quadro_de_Consulta_AT06.pdf` (1 folha por pessoa);
- a pasta `Codigo_Fonte/`, com o portal;
- as tabelas e a página de fechamento, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_015.md`. A avaliação é **formativa (jogo dos códigos)**, como está na linha BE-A015 do plano de ensino.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Quadro de consulta (BE-CT04) | Formativa, individual | Lista Q1 a Q4 (MSEP p. 129-133) | O quadro: código, significado e quem precisa agir |
| Usar a regra (BE-CT04) | Formativa, individual | Quatro situações | A folha da AT06 |
| Jogo dos códigos (BE-CT04) | Formativa, em grupo | Rodadas com mais erros | A anotação do docente. O placar não é nota |
| Autonomia, **terceira observação** do BE-SA3-CR05 (BE-CS04) | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127) | Fatos anotados |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página de fechamento do caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 27/12/2026)

1. **Uma regra no lugar de uma lista.** O primeiro número diz de quem é a vez. Os códigos exatos ficam no quadro.
2. **O jogo vem antes do computador, e o número só é olhado depois.** Se a turma separar pelo número, não há conversa.
3. **O quadro cresce durante o dia** e é a única consulta na final. Ele é a evidência do plano de ensino.
4. **A turma provoca os erros.** O portal tem um erro de propósito, na média de um time sem jogadores.
5. **O 500 não explica o motivo para quem pediu.** O detalhe aparece só na janela do servidor. É a primeira conversa de segurança da SA.
6. **Os pedidos 9 e 10 são no navegador.** O Insomnia segue o 301 sozinho e esconderia a família 3.
7. **"Etiqueta" é a palavra do dia para cabeçalho.** O nome oficial aparece junto, no caderno, nos slides e no Material Teórico.
8. **O crachá é um texto fixo, de mentira.** Serve para ver o 401 virar 200. Autenticação de verdade é das Aulas 48 e 49.
9. **O 403 fica no Material Teórico e na AT07,** para não pesar nas atividades de todos.
10. **Insomnia sem conta,** como no Postman. A tela de entrada informa que o uso implica aceitar os termos do programa: a escola precisa saber disso antes (Guia, seção 3).
11. **O jogo não vira nota.** O placar mostra o que a turma ainda confunde.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática, o assunto em uma página e a preparação;
    - o Insomnia e o F12, passo a passo, com telas reais e as armadilhas;
    - o passo a passo de cada atividade, o registro, os problemas de laboratório e o plano B.
- `Gabaritos/Gabarito_Aula_015.md` — respostas de todas as atividades, das dez rodadas e do Material Teórico.
- `Gabaritos/Codigo/Cadastro_consertado.cs` — o conserto da AT07.
- `Plano_B/Pedidos_da_Aula_015.http` — os pedidos da aula, para quando o Insomnia não abrir.
- `../Avaliacao/` — critérios e instrumentos da aula, com seis situações para a recuperação.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. A capacidade e os conhecimentos da linha BE-A015 do plano de ensino aprovado: BE-CT04 (PC p. 48); 3.4, 3.4.1 a 3.4.8, 3.5, 3.5.1 a 3.5.5, 3.6 e 3.6.1 a 3.6.5 (PC p. 49); 5.2.3 (PC p. 50). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Pesquisa aplicada (p. 114-115), estratégias (p. 121), gameficação (p. 123), avaliação (p. 125, 127, 129 e 129-133), estratégia desafiadora (p. 137), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 49 e 50). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: os primeiros minutos no Insomnia, os dez pedidos da AT03 e a Parte B da AT04. Se faltar tempo, a final pode ter seis rodadas no lugar de dez. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 14 seções, figuras e telas reais. |
| Existem exemplos práticos? | Sim: um portal que funciona, com páginas, ao vivo, arquivos e uma área com crachá. |
| Existem atividades contextualizadas? | Sim: o balcão da lanchonete, o campeonato, jogos e aplicativos do dia a dia. |
| Os exemplos de código estão corretos? | Sim: compilados, executados e enviados pelo Insomnia em 27/12/2026 (seção E). O clique no arquivo do plano B e a conferência no laboratório estão pendentes (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a lista Q1 a Q4, as quatro situações e a terceira observação do BE-SA3-CR05. |
| Existem instrumentos de avaliação? | Sim: lista de verificação, ficha de observação, semáforo, registro e situações de recuperação. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 27/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: uma regra só; o papel antes da tela; quadro para consultar; apoio (AT08) e extra (AT07). |
| Possui conexão com as aulas anteriores? | Sim: os códigos da Aula 14, o F12 da Aula 13, a mesma API e as mesmas fichas. |
| Está registrada no cronograma? | Sim, BE-A015 no cronograma mestre (ENC-0106, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 8 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 27/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 27/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
