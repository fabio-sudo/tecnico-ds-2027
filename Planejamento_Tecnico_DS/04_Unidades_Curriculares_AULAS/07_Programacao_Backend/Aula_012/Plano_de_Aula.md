# BE-A012 — Entrega da SA2, apresentação e recuperação do semestre

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 26/12/2026 · **Validação:** aprovada pelo docente responsável em 26/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA2, aprovada em 24/12/2026.
> - BE-A001 a BE-A009 v0.1, aprovadas em 25/12/2026; BE-A010 e BE-A011 v0.1, aprovadas em 26/12/2026.
> - BE-A006: o molde de aula de entrega e a recuperação da SA1.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - **nenhum conteúdo novo de programação**: o dia é de incluir, apresentar e recuperar;
> - o gesto da prova é visto antes, num **jogo**: chega um ninja ao time, e a turma conta quantos arquivos mudam;
> - a prova é **em dupla**, com uma parte individual: o produto é dos dois, e o critério é de cada pessoa;
> - na segunda metade da aula, **cada um tem um trabalho diferente**: quem tem critério aberto recupera; quem não tem prepara a vitrine do projeto.
>
> Empresa, pessoas, clube e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A012 |
| Número da aula | 12 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23). **Última aula da UC no semestre** |
| Data prevista | 25/06/2027 (sexta-feira) no cronograma mestre (ENC-0100). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). No mesmo cronograma, é o **dia seguinte** ao da Aula 11. |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 45 h das 195 h presenciais da UC |
| Tema | Entrega da SA2, apresentação e recuperação do semestre |
| Situação de aprendizagem | BE-SA2 — Uma oficina, muitos equipamentos. **Aula 6 de 6 da SA**: Etapa 6, "Incluir o equipamento surpresa, apresentar e entregar" (BE-SA2, seção 13). **Em dupla.** |
| Pré-requisitos | A oficina da Aula 11, no repositório da dupla, com o `ordens.json`; o diagrama versão 4 (Aula 9). |
| Nível de complexidade | Alta (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; draw.io; Git para Windows e Terminal do Windows (PowerShell); GitHub; os cartões da prova; caderno, autoavaliação e roteiros impressos. **Nada novo para instalar.** A confirmação dos softwares e do acesso com a TI está pendente (PEN-05), e a das contas do GitHub também (PEN-10). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **prever** que arquivos uma novidade muda num projeto com herança;
- **incluir**, em dupla, um tipo novo de equipamento sem mudar as classes que já existiam;
- **acrescentar** uma ordem ao arquivo JSON e **provar** que ela volta igual;
- **atualizar** o diagrama de classes, escolhendo a ligação certa pelo código;
- **explicar** sozinho, com as próprias palavras, o que a dupla construiu;
- **apresentar** o resultado em dois minutos e **contar** como a dupla resolveu uma divergência;
- **recuperar** um critério que ficou aberto no semestre ou **escrever** a página de entrada do projeto.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | PC p. 48 | O equipamento surpresa herda da base e responde à inspeção do seu jeito; a ordem 111 vai para o arquivo e volta |
| BE-CT02 | Elaborar diagramas de classe | PC p. 48 | O diagrama versão 5: a caixa nova e as ligações escolhidas pelo código |
| BE-CT03 | Aplicar técnicas de código limpo (clean code) | PC p. 48 | A rubrica no código entregue: sem repetição, sem `if` por tipo, nomes que explicam |

São as capacidades técnicas da linha BE-A012 do plano de ensino aprovado.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 4.8 | Relacionamentos de objetos | PC p. 50 | Avaliado: os três tipos no diagrama e na explicação |
| 4.8.1 | Herança | PC p. 50 | Avaliado: a classe nova |
| 4.5 | Interface | PC p. 50 | Avaliado: o equipamento entra na inspeção pelo contrato que a base já assinou. **Escrever** uma interface aparece na recuperação (clube, Parte 1) |
| 4.6 | Polimorfismo | PC p. 50 | Avaliado: o `foreach` que não mudou |
| 8.6 | Manipulação de dados utilizando JSON | PC p. 50 | Avaliado: a ordem 111 e o arquivo com erro |

**Não há conhecimento novo de programação hoje.** Duas coisas aparecem pela primeira vez, só para ler: a forma curta do `git status` e a linha «usa» do diagrama.

**Fora do recorte de hoje:** servidor, cliente e internet (Aula 13); teste automático; *branch* e *pull request* na dupla (a dupla trabalha uma pessoa por vez).

### Capacidades socioemocionais

**BE-CS03 — Demonstrar inteligência emocional** (PC p. 49), capacidade socioemocional da SA2.

- Critério gradual BE-SA2-CR05: "Inteligência emocional: ouve, divide as tarefas e resolve as divergências da dupla com respeito (rubrica de 4 níveis)."
- Houve cinco observações sem nível, nas Aulas 7 a 11. **Hoje o nível é registrado.** Ele junta os fatos das seis aulas, e não só os de hoje.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Leitura e Comunicação | Explicar por escrito (Parte D); apresentar em dois minutos (AT03); escrever para quem não programa (AT05) |
| Raciocínio Lógico e Análise de Dados | Prever o que muda (AT01); escolher a ligação pelo código (AT02) |
| Relações no trabalho | Dividir, ouvir e discordar com uma razão; escrever sobre um colega com fatos (autoavaliação) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02, Parte D: responder por escrito | Dislexia, disgrafia ou dificuldade de escrita | Responder falando ao docente, ou digitando |
| AT02: 55 minutos de prova | Quem precisa de mais tempo | Terminar na E5; começar pela AT07; as Partes A e B já mostram dois critérios |
| AT02, Parte C: arrastar no draw.io | Mobilidade das mãos ou baixa visão | A outra pessoa arrasta, e esta diz qual ligação e onde; ou usar as setas do teclado |
| Cartão e caderno impressos | Baixa visão | Imprimir ampliado (A3) |
| AT03: falar para a turma | Ansiedade ou dificuldade de fala | Mostrar a tela enquanto a outra pessoa fala; apresentar só para o docente; gravar antes |
| AT03: ouvir a apresentação | Deficiência auditiva | Intérprete, quando houver; as três frases da dupla no projetor |
| Trabalho em dupla e avaliação por pares | Dificuldade de interação | Manter o arranjo combinado na Aula 7; responder só a parte 1 da folha e conversar com o docente |
| E5: cada um com um trabalho diferente | Exposição de quem vai recuperar | Roteiros entregues em mãos, sem nomes em voz alta; todos têm uma folha na mesa |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - O sistema que recebe um tipo novo sem mexer no que funciona protege a **qualidade**. O arquivo com erro que não derruba o programa é **robustez**.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - **Documentação:** o diagrama versão 5 e o README. **Versionamento e rastreabilidade:** o histórico mostra o que mudou, quem fez e que arquivos ficaram iguais.
- **Na indústria:** demonstração curta do que ficou pronto, revisão de uma mudança pequena e programação em dupla (Material Teórico, seção 14).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 48, 49, 50 e 51 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Situação-problema e estratégia desafiadora | MSEP p. 116 e 137 |
| Exposição dialogada, atividade prática, apresentação | MSEP p. 121 |
| Gameficação | MSEP p. 123 |
| Funções da avaliação (diagnóstica, formativa e somativa) | MSEP p. 125 |
| Instrumentos: ficha de observação, prova prática e autoavaliação | MSEP p. 127, 128 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Diagnóstico e mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E4 e E5.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+12 | 12 | O caminho de hoje (2); a frase com mais vermelhos (3); o projeto nos dois computadores (5); o que ficou da Aula 11 (2) | Exposição dialogada; diagnóstico |
| E2 | T+12 a T+30 | 18 | AT01, quantos arquivos mudam? (10); o docente demonstra: o ninja chega (8) | **Gameficação**; demonstração |
| E3 | T+30 a T+90 | 60 | Orientação (5); AT02, prova prática (55: Parte A 20, B 13, C 14, D 8) | **Avaliação prática**, em dupla, com parte individual |
| E4 | T+90 a T+118 | 28 | AT03, dois minutos de oficina (28: preparar 4, apresentar 24) | **Seminário**, com apresentações curtas |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+118 a T+195 | 77 | Autoavaliação e avaliação por pares (10); quem faz o quê (5); AT04, recuperação, ou AT05, a vitrine (62) | Autoavaliação; **recuperação** com roteiro individual; atividade prática |
| E6 | T+195 a T+225 | 30 | Correção (12); o semestre (5); devolutiva da turma (4); o segundo semestre (3); para levar (4); sair (2) | Exposição dialogada; devolutiva |

**Conferência do tempo:** 12 + 18 + 60 + 28 + 77 + 30 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- preparação e ensaio (E1 e E2): 30 min;
- entrega e apresentação (E3 e E4): 88 min;
- recuperação do semestre (E5): 77 min;
- correção e fechamento (E6): 30 min.

A BE-SA2, seção 17, pede para "reservar a segunda metade da aula 12 para a recuperação do semestre". A segunda metade começa em T+112; a E5 começa em T+118.

### E1 — O dia da entrega (T+0 a T+12, 12 min)

- **Docente:** mostra o caminho do dia (2 min); retoma a frase do semáforo da Aula 11 com mais vermelhos (3 min); confere se o projeto abre nos dois computadores de cada dupla (5 min); indica o que fazer a quem não terminou a Parte D da Aula 11 (2 min).
- **Alunos:** fazem o `git pull`, abrem, executam e marcam a lista de preparação.
- **Recursos:** slides 1 a 4; caderno (antes de começar); Guia do Git, seções 23 e 38; `Material_do_Docente/PontoDePartida_Aula11`.
- **Resultado esperado:** toda dupla começa com a oficina funcionando.

### E2 — Quantos arquivos mudam? (T+12 a T+30, 18 min)

- **Docente:** conduz a **AT01** (10 min: projeto 1, jogo 6, conferência 3); demonstra a chegada do ninja (8 min: a classe 3, o programa 2, o Git 2, as quatro perguntas 1).
- **Alunos:** dizem o nome dos arquivos que cada novidade abre; conferem com o `git status --short` do docente.
- **Recursos:** slides 5 a 13; caderno (AT01); `Material_do_Docente/Demonstracao/Demonstracao_TodosAtacam`; Material Teórico, seções 3 e 4.
- **Resultado esperado:** a turma sabe que um tipo novo é um arquivo novo e duas linhas no programa.

A gameficação usa elementos de jogo com um objetivo de aprendizagem claro (MSEP p. 123). Aqui o objetivo é um só: prever o que muda. Os pontos não viram nota.

### E3 — Prova prática da SA2 (T+30 a T+90, 60 min)

- **Docente:** orienta (5 min); observa sem interferir (0 a 12 min da prova); passa em cada dupla, olha a tela e o código e pergunta a cada pessoa sobre a parte que a outra digitou (12 a 47 min); acompanha a parte individual em silêncio (47 a 55 min).
- **Alunos:** incluem o equipamento do cartão (Parte A); escrevem a ordem 111 no arquivo e testam (Parte B); atualizam o diagrama (Parte C); gravam e enviam três versões; explicam sozinhos, por escrito (Parte D).
- **Recursos:** slides 14 a 21; caderno (AT02); `Avaliacao/Cartoes_da_Prova_AT02.pdf`; `Atividades/drawio/AT02_Pecas_v5.drawio`; o repositório da dupla; AT07, por indicação; `Avaliacao/Conferir_SA2.ps1` (opcional).
- **Resultado esperado:** o sistema da oficina recebe o equipamento sem mudar as classes que já existiam, e cada pessoa explica por quê.

### E4 — Dois minutos de oficina (T+90 a T+118, 28 min)

- **Docente:** marca o tempo; preenche a ficha de observação; protege quem for exposto.
- **Alunos:** preparam três frases (4 min); apresentam em dois minutos por dupla (até 12 duplas em 24 min); anotam um fato bom de três duplas.
- **Recursos:** slides 22 a 26; caderno (AT03); Material Teórico, seção 9.
- **Resultado esperado:** toda dupla apresentou, e as duas pessoas falaram.

**Com mais de 12 duplas,** duas rodas ao mesmo tempo.

### Intervalo (15 min, não letivo)

O slide 27 fica na tela.

### E5 — O que ficou aberto (T+118 a T+195, 77 min)

- **Docente:**
    - aplica a autoavaliação e a avaliação por pares e, enquanto isso, lê a Parte D de quem ficou em dúvida (10 min);
    - entrega os roteiros em mãos e diz quem faz o quê (5 min);
    - atende por critério, em grupos pequenos, e ouve a explicação que fecha cada um (62 min).
- **Alunos com critério aberto (AT04):** releem só a parte indicada, refazem com outro tema e explicam o que mudou.
- **Alunos sem critério aberto (AT05 e AT06):** escrevem o README da oficina e trocam com outra dupla; depois, fazem o painel.
- **Recursos:** slides 28 a 36; `Atividades/Autoavaliacao_SA2.pdf`; `Avaliacao/Roteiro_Individual_de_Recuperacao.pdf`; `Avaliacao/Recuperacao_SA2_Clube_do_Bairro.pdf` e a pasta `Recuperacao_SA2`; a loja de jogos da Aula 6; `Codigo_Fonte/AT05_Modelo_README`; `Codigo_Fonte/AT06_PainelDaOficina`.
- **Resultado esperado:** quem tinha um critério aberto sai com ele fechado ou com uma data combinada; os outros saem com a página do projeto pronta.

### E6 — Correção e fechamento do semestre (T+195 a T+225, 30 min)

- **Docente:** corrige com o código pronto e provoca dois erros ao vivo (12 min); retoma as doze aulas com a turma (5 min); dá uma devolutiva coletiva (4 min); apresenta a pergunta da SA3 (3 min); recolhe a página de fechamento (4 min); confere os envios e as contas (2 min).
- **Alunos:** comparam com o que fizeram; dizem o que fazem hoje que não faziam no começo; preenchem o fechamento.
- **Recursos:** slides 37 a 49; `Gabaritos/Codigo/Turno_X` e `Turno_Y`; caderno (fechamento); Guia do Git, seção 27.
- **Resultado esperado:** cada um sabe o que aprendeu e o que levar para o segundo semestre. Nenhuma conta fica aberta no laboratório.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 16 seções curtas:

1. o que é entregar, agora em dupla;
2. a SA2 em seis aulas;
3. chegou um tipo novo;
4. o Git conta o que mudou;
5. os sinais do diagrama;
6. um dado escrito à mão;
7. ouvir, dividir, discordar;
8. código limpo: a rubrica da SA2;
9. apresentar em dois minutos;
10. a vitrine: o README;
11. o semestre em doze aulas;
12. recuperar é refazer uma fase;
13. erros comuns;
14. indústria;
15. resumo e palavras novas;
16. verificação.

As saídas do console e do Git são as das execuções reais.

**Apresentação:** `Apresentacao.pptx`, 49 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides, **depois da aula**: os slides 37 a 44 são a correção da prova.

**Guias das ferramentas:** os mesmos de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10; Git para Windows; Terminal. |
| Como criar o projeto | O projeto já vem pronto: `Material_do_Docente/Demonstracao/Demonstracao_TodosAtacam` (E2). O docente copia a pasta, cria um repositório nela e faz um commit antes da aula. |
| Passo a passo | Tutorial do docente, seção 3, E2 ("O docente demonstra"). |
| Código-fonte completo | Na pasta do projeto. O resultado está em `Codigo_Fonte/Exemplo_ChegouONinja`. |
| Explicação do código | A classe `Ninja` herda de `Personagem`, guarda o que é só dela e responde ao `Atacar`. O programa cria e põe na lista. O `foreach` não muda. |
| Resultado esperado | O `git status --short` mostra um arquivo mudado e um novo. |
| Exemplos de entrada e saída | O programa não pede nada pelo teclado. A tela está abaixo. |
| Possíveis erros e correção | Sem o `Atacar`, aparece o CS0534, de propósito. Os outros erros da aula estão no Material Teórico, seção 13, e no Gabarito, seção 2. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

Execução real:

```text
O GRUPO ATACA
- Bruna: golpe de espada, 30 de dano
- Milo: bola de fogo, 45 de dano
- Nina: flecha certeira, 20 de dano
- Lia: não ataca: cura o grupo, 25 de vida
- Kai: some na fumaça e volta, 35 de dano
```

**Validação técnica:**

- 40 programas da aula foram testados com o .NET SDK 10.0.100 em 26/12/2026: a demonstração, os pontos de partida, a solução da prova nos dois cartões, os testes T1 a T3, 12 versões com erro, as quatro partes da recuperação do clube, o painel e os programas do Material Teórico.
- 37 compilaram e se comportaram como previsto, inclusive os que param de propósito. Os outros 3 não compilam, também de propósito.
- A solução de cada cartão foi executada oito vezes: sem a 111, com ela, concluindo, abrindo de novo, com o arquivo sem vírgula e com três enganos comuns de digitação.
- O roteiro de Git da dupla (três envios de duas pessoas, com `git pull` e `git restore`) foi executado com o Git 2.51.2 (`_fontes/codigo_be_a012.py testar`), com **duas pastas e um repositório no próprio computador**.
- O conferidor da SA2 foi executado em 17 projetos: dois certos e 15 com um defeito cada. Apontou cada defeito no lugar certo e não mudou nenhum projeto.
- As telas do material foram comparadas, linha por linha, com as execuções (`_fontes/confere_textos_be.py`).
- O passo de colar as peças no diagrama foi feito no draw.io da internet, em 26/12/2026.

**Não testado:**

- a edição Community do Visual Studio;
- o envio **deste** projeto ao GitHub com as contas de dois alunos. O `push` e o `pull` com o GitHub de verdade foram testados com uma conta, nas Aulas 18 e 19 de Lógica;
- o conferidor num computador do laboratório, em que a execução de scripts pode estar bloqueada;
- os tempos com uma turma real, principalmente o da prova em dupla.

**Pendente (PEN-05 e PEN-10):** conferir no laboratório o Visual Studio com o .NET 10, o draw.io, o Git, o acesso ao GitHub e as contas dos alunos, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_012.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Em dupla: jogo dos arquivos que mudam (papel) | 10 min |
| AT02 | **Desafio profissional da SA2: prova prática em dupla**, com parte individual (Visual Studio, draw.io, Terminal e GitHub) | 55 min |
| AT03 | Em dupla: apresentação em dois minutos (projetor) | 28 min |
| AT04 | **Recuperação do semestre**, individual, com roteiro (o material de cada critério) | 62 min |
| AT05 | Prática, para quem não tem critério aberto: o README do projeto (Visual Studio e GitHub) | 35 min |
| AT06 | Complementar: o painel da oficina (Visual Studio) | 25 min |
| AT07 | Apoio, para duplas com dificuldade: roteiro da AT02 com o código para completar | 55 min, no lugar do enunciado da AT02 |

**Atividade não presencial:** nenhuma.

Anexos:

- a pasta `Codigo_Fonte/` (1 exemplo, 1 ponto de partida e o modelo do README);
- `Atividades/drawio/AT02_Pecas_v5.drawio`, com as peças do diagrama;
- `Atividades/Autoavaliacao_SA2.md` (e PDF);
- a página de fechamento, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_012.md`. A avaliação é **somativa da SA2 e recuperação das SAs 1 e 2**, como está na linha BE-A012 do plano de ensino.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| BE-SA2-CR01 (BE-CT01) | Somativa, dicotômica | Prova prática e lista de verificação (MSEP p. 128-133) | O equipamento surpresa no sistema; o `git status --short`; a explicação individual |
| BE-SA2-CR02 (BE-CT01) | Somativa, dicotômica | Prova prática e lista de verificação | A ordem 111 no `ordens.json`; os testes T2 e T3; a explicação individual |
| BE-SA2-CR03 (BE-CT02) | Somativa, dicotômica | Lista de verificação do diagrama | O diagrama versão 5; um exemplo de cada ligação |
| BE-SA2-CR04 (BE-CT03) | Somativa, gradual | Rubrica de 4 níveis | O código entregue |
| BE-SA2-CR05 (BE-CS03) | Somativa, gradual | Rubrica de 4 níveis, com a ficha de observação (MSEP p. 127) das Aulas 7 a 12 e a avaliação por pares | Os fatos anotados; a apresentação; os commits |
| Critérios abertos das SAs 1 e 2 | Recuperação (MSEP p. 157) | Roteiro individual | A parte refeita, com outro tema, e a explicação |
| Percepção do aluno | Autoavaliação, sem nota (MSEP p. 129) | Folha da autoavaliação | A folha preenchida |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data de recuperação.

### Decisões propostas na v0.1 (aprovadas em 26/12/2026)

1. **O produto é da dupla, e o critério é de cada pessoa.** A Parte D é individual, e o docente pergunta a cada um sobre a parte que o outro digitou.
2. **Dois equipamentos surpresa,** ponte rolante e serra de fita, com o mesmo desenho e a mesma dificuldade. Vizinhos recebem cartões diferentes.
3. **O cartão não sugere os nomes da classe nem dos dados.** O nome faz parte do CR04.
4. **O gesto da prova é ensaiado com um ninja,** no jogo e na demonstração, no mesmo dia.
5. **O `git status --short` é a prova do CR01.** Ele mostra, sem discussão, que nenhuma classe antiga mudou.
6. **A ordem 111 é escrita à mão no arquivo.** É rápido e mostra se a pessoa entende o que o programa grava.
7. **O diagrama recebe peças prontas.** As duas classes da Aula 11 vêm desenhadas; a dupla preenche a caixa do equipamento novo e escolhe duas entre três ligações.
8. **A linha «usa» não conta no critério.** Ela não está no texto do CR03 nem na ementa.
9. **A consulta é livre ao próprio material.** Não vale consultar outra dupla nem assistente de inteligência artificial.
10. **A apresentação não vale nota.** Ela é uma evidência do CR05: importa como a dupla conta uma divergência, e não a oratória.
11. **A avaliação por pares é lida só pelo docente** e nunca decide sozinha.
12. **A recuperação é por critério e por partes,** com outro tema: a loja de jogos para a SA1 e o clube do bairro para a SA2. A SA1 vem primeiro.
13. **Quem não tem nada aberto prepara o README.** É trabalho de verdade, não conta como critério e deixa o docente livre para quem recupera.
14. **O CR05 não se recupera num dia.** O caso escrito é o começo; o nível novo vem da próxima atividade em dupla, na SA3.
15. **A demonstração usa um projeto com um commit pronto,** para o Git ter com o que comparar.

## H. Material do docente

`Material_do_Docente/`:

- `Guia_do_Docente.md` (e PDF) — o tutorial da aula:
    - o que preparar uma semana antes, um dia antes e no dia;
    - o passo a passo de cada atividade, com a rota da prova minuto a minuto;
    - como conduzir a recuperação com cada um num ponto diferente;
    - os problemas de laboratório, o conferidor e o registro.
- `Gabaritos/Gabarito_Aula_012.md` — respostas de todas as atividades e da recuperação do clube, com as saídas reais dos cartões X e Y.
- `Gabaritos/Codigo/` — as soluções da prova (`Turno_X` e `Turno_Y`), do painel e da recuperação; `Gabaritos/drawio/`, os diagramas.
- `Demonstracao/Demonstracao_TodosAtacam` — o time da Aula 9, para a demonstração.
- `PontoDePartida_Aula11/SA1_CadastroDaOficina` — a oficina como ficou na Aula 11, para a dupla que está sem projeto.
- `../Avaliacao/` — critérios, rubricas, cartões da prova, conferidor, roteiro individual e a recuperação do clube.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A012 do plano de ensino aprovado: BE-CT01, BE-CT02 e BE-CT03 (PC p. 48) e BE-CS03 (PC p. 49); 4.5, 4.6, 4.8, 4.8.1 e 8.6 (PC p. 50). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Situação-problema (p. 116), estratégias (p. 121), gameficação (p. 123), avaliação (p. 125, 127, 128 e 129-133), estratégia desafiadora (p. 137), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 50). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: a Parte A (20 min) e a Parte C (14 min) da prova; a passagem do docente com mais de 10 duplas; mais de 12 apresentações. Há AT07, peças prontas, conferidor e tempo para terminar na E5. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 2 programas inteiros e 6 figuras. |
| Existem exemplos práticos? | Sim: o ninja, o time de futsal, a praça e o clube do bairro. Todos executados. |
| Existem atividades contextualizadas? | Sim: a oficina da Metalúrgica Horizonte (fictícia), que recebe um equipamento novo. |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 26/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: os cinco critérios da SA2, com casos de dúvida e duas rubricas de 4 níveis. |
| Existem instrumentos de avaliação? | Sim: prova prática com dois cartões, lista de verificação, rubricas, ficha de observação, autoavaliação com avaliação por pares, roteiro individual de recuperação e registro. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 26/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: nenhum conteúdo novo; o gesto da prova é visto antes; apoio (AT07) e extra (AT06); recuperação em partes pequenas. |
| Possui conexão com as aulas anteriores? | Sim: herança (Aula 8), polimorfismo e contrato (Aula 9), JSON (Aula 11) e ligações (Aula 7) numa tarefa só; o diagrama recebe as duas classes que a Aula 11 deixou para hoje. |
| Está registrada no cronograma? | Sim, BE-A012 no cronograma mestre (ENC-0100, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 26/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 26/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
