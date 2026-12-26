# BE-A009 — Polimorfismo e interface: o mesmo pedido, respostas diferentes

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 25/12/2026 · **Validação:** aprovada pelo docente responsável em 25/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA2, aprovada em 24/12/2026.
> - BE-A001 a BE-A008 v0.1, aprovadas em 25/12/2026.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula começa por um esquecimento que ninguém percebeu: a **arqueira que se defende com magia**, porque caiu no `else` de outra pessoa;
> - o polimorfismo aparece primeiro em **cartas de papel**: um pedido só, e cada pessoa responde pelo papel que tirou;
> - treino com **personagens de jogo** que atacam e com uma **sala que explode**; depois, a oficina faz a inspeção do dia;
> - um conceito por vez: a promessa da base, a resposta da derivada e, por último, o contrato.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A009 |
| Número da aula | 9 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 17/06/2027 (quinta-feira) no cronograma mestre (ENC-0094). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). No mesmo cronograma, a Aula 10 é no **dia seguinte**. |
| Modalidade | Presencial. No fim da aula, o docente entrega a atividade não presencial BE-NP1b (5 h). |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 33,75 h das 195 h presenciais da UC |
| Tema | Polimorfismo e interface: o mesmo pedido, respostas diferentes |
| Situação de aprendizagem | BE-SA2 — Uma oficina, muitos equipamentos. **Aula 3 de 6 da SA** (Aula 9 da UC): Etapa 3, "Fazer cada tipo responder à inspeção do seu jeito" (BE-SA2, seção 13). **Em dupla.** |
| Pré-requisitos | A oficina da Aula 8, no repositório da dupla, com `Equipamento`, `Prensa` e `Torno`. Back-End, Aulas 1 a 8: a recusa com `throw`, `List` e `foreach`, as duas peças da classe derivada, `abstract` na classe, o triângulo. |
| Nível de complexidade | Alta (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; draw.io; Git para Windows e Terminal do Windows (PowerShell); GitHub, no navegador; as cartas da AT02, um jogo para cada quatro alunos; as duas placas da AT04, um par por dupla; caderno impresso. **A AT05 usa internet** para o `git pull` e o `git push`, e há um plano B. A confirmação dos softwares e do acesso com a TI está pendente (PEN-05), e a das contas do GitHub também (PEN-10). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **explicar** por que uma fila de `if` por tipo dá problema quando o programa cresce;
- **prometer** um método na classe base, com `abstract`, e **responder** em cada derivada, com `override`;
- **decidir**, com as frases "todo ___ é um ___" e "___ sabe ___", entre a classe base e a interface;
- **escrever** uma interface e uma classe que cumpre o contrato;
- **percorrer** com um `foreach` só uma lista de objetos de tipos diferentes;
- **pedir**, em dupla, a inspeção de uma lista de equipamentos em que cada tipo responde do seu jeito, sem `if` que pergunte o tipo.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | PC p. 48 | A promessa da base e a resposta de cada um; a interface `IInspecionavel` na oficina |
| BE-CT03 | Aplicar técnicas de código limpo (clean code) | PC p. 48 | A fila de `if` por tipo e as tabelas repetidas saem do programa; incluir uma medida não mexe no relatório |

São as capacidades da linha BE-A009 do plano de ensino aprovado.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 4.6 | Polimorfismo | PC p. 50 | Desenvolvido: `abstract` no método, `override` e a resposta padrão com `virtual` |
| 4.5 | Interface | PC p. 50 | Desenvolvido: o contrato, quem assina e quem cumpre; uma lista do contrato |

São retomados 4.8.1 Herança (PC p. 50) e 4.3.1 Abstrata (PC p. 49), agora com o método abstrato. O diagrama de classes (5.1, PC p. 50) ganha três sinais: a caixa da interface, a linha tracejada e o método em itálico.

**Fora do recorte de hoje:** consultar a lista ("quais estão acima do limite?"), que é da Aula 10, com o LINQ; `sealed`, a palavra `new` no método e a interface com resposta pronta, que só aparecem se alguém perguntar (Gabarito, seção 9).

### Capacidades socioemocionais

O plano de ensino aprovado não traz capacidade socioemocional na linha BE-A009. A capacidade da SA2 é **BE-CS03 — Demonstrar inteligência emocional** (PC p. 49). A dupla continua, com os papéis trocados: há uma **terceira observação, sem nível**, com a mesma ficha. O fato novo de hoje é apagar um código que a outra pessoa escreveu.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Saúde e Segurança do Trabalho | A inspeção do dia: temperatura, vibração e o quadro de ferramentas incompleto (AT05). A conversa: onde podem estar as duas ferramentas que faltam? |
| Raciocínio Lógico e Análise de Dados | Decidir o que junta dois elementos, a família ou a habilidade (AT04, Parte A) |
| Leitura e Comunicação | Dar uma resposta curta que os outros entendam (AT02); ler a Lista de Erros como lista de tarefas (AT03) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: escrever e ler a frase em voz alta | Fala, escrita ou timidez | Responder com um desenho ou um gesto; outra pessoa do grupo lê a frase |
| AT02: inventar uma resposta na hora | Tempo de resposta | Entregar a carta e os três pedidos antes da rodada |
| AT04: distinguir as placas | Daltonismo | As placas têm o texto escrito; nada depende só da cor |
| AT04: ouvir os pares | Audição | Os seis pares estão no slide e no caderno |
| AT05: prender a linha tracejada com o mouse | Coordenação motora | Aumentar o zoom do draw.io, ou trabalhar com um colega que arrasta enquanto a pessoa diz onde |
| AT05: mudar vários arquivos | Atenção ou memória de trabalho | Usar a Lista de Erros como lista de tarefas, riscando no papel cada classe que já respondeu |
| AT05: trabalhar em dupla | Dificuldade de interação | Manter o arranjo combinado na Aula 7 |
| Letra pequena no projetor | Baixa visão | Entregar o caderno ampliado e, depois da AT02, o PDF dos slides |
| AT05: 76 minutos de trabalho | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo; terminar a Parte D até a Aula 10 |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Um tipo esquecido deixa de passar calado: o compilador cobra. Isso é **robustez**. O relatório recebe um item novo sem que ninguém mexa nele. Isso é **qualidade**.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - **Boas práticas:** nenhuma fila de `if` por tipo. **Documentação de sistemas:** o diagrama, versão 4. **Versionamento:** um commit que apaga mais do que escreve.
- **Na indústria:** formas de pagamento, a própria `List` do C\# e as páginas do ASP.NET Core (Material Teórico, seção 17).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 48-51 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Situação-problema e estratégia desafiadora | MSEP p. 116 e 137 |
| Dinâmica de grupo, exposição dialogada, atividade prática | MSEP p. 121 |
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
| E1 | T+0 a T+22 | 22 | O caminho de hoje (2); a frase com mais vermelhos (3); AT01, a fila de if (15); o problema da fila (2) | Exposição dialogada; atividade prática; avaliação diagnóstica |
| E2 | T+22 a T+42 | 20 | AT02, o mesmo pedido (14); o nome polimorfismo (2); o treino do time (4) | **Dinâmica de grupo**; exposição dialogada; demonstração |
| E3 | T+42 a T+85 | 43 | AT03, todos atacam (40, com 3 de demonstração do `virtual`); quem escolhe a resposta é o objeto (3) | Atividade prática guiada; exposição dialogada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E4 | T+85 a T+117 | 32 | AT04, a sala do barril (28); classe abstrata ou interface, com o exemplo da tomada (4) | Atividade prática guiada; demonstração |
| E5 | T+117 a T+202 | 85 | O pedido do supervisor (3); do treino para a oficina (2); apagar também é programar (2); os papéis invertem (2); AT05 (76) | **Situação-problema**; atividade prática em dupla com mediação (desafio) |
| E6 | T+202 a T+225 | 23 | A BE-NP1b (7); resumo (4); semáforo da aula e da dupla (6); próxima aula (3); sair da conta (3) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 22 + 20 + 43 + 32 + 85 + 23 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- retomada (E1): 22 min;
- dinâmica e os dois treinos (E2 a E4): 95 min;
- desafio em dupla (E5): 85 min;
- fechamento e a atividade para casa (E6): 23 min.

### E1 — A arqueira que faz magia (T+0 a T+22, 22 min)

- **Docente:**
    - mostra o caminho do dia (2 min);
    - retoma a frase do semáforo da Aula 8 com mais vermelhos e anota quem ainda tem diagrama para terminar (3 min);
    - aplica a **AT01** (15 min: papel 7, tela 4, conversa 4) e conta as mãos;
    - mostra a fila crescendo, uma para cada ação (2 min).
- **Alunos:** preveem o que cada personagem responde; executam e acham a Nina com a barreira de magia; contam em quantos métodos mexeriam com dez ações.
- **Recursos:** slides 1 a 7; caderno (AT01); `Codigo_Fonte/AT01_AFilaDeIf`; Material Teórico, seção 1.
- **Resultado esperado:** a turma diz que um tipo esquecido passou calado e que a fila se repete em cada ação.

### E2 — O mesmo pedido (T+22 a T+42, 20 min)

- **Docente:** entrega as cartas (2 min); faz os três pedidos, um por rodada (8 min); fecha com a turma (4 min); dá o nome polimorfismo (2 min); mostra o treino do time no Visual Studio (4 min).
- **Alunos:** respondem ao mesmo pedido, cada um pela sua carta; adivinham quem é quem; percebem que o pedido não mudou quando entrou um papel inventado.
- **Recursos:** slides 8 a 14; `Atividades/Cartas_AT02.pdf`; caderno (AT02); `Codigo_Fonte/Exemplo_TreinoDoTime`; Material Teórico, seção 2.
- **Resultado esperado:** a turma diz, com as próprias palavras, que quem pede não precisa saber quem vai responder.

### E3 — Todos atacam (T+42 a T+85, 43 min)

- **Docente:** conduz a **AT03** (40 min: a promessa 10, as respostas 14, o tipo novo 8, quebrar de propósito 5, demonstração do `virtual` 3); entre os passos 5 e 6, mostra que quem escolhe a resposta é o objeto (3 min).
- **Alunos:** pedem o que a base não promete e leem o erro; escrevem a promessa; usam a Lista de Erros como lista de tarefas; escrevem o ataque do arqueiro sozinhos; incluem a curandeira sem mexer no `foreach`.
- **Recursos:** slides 15 a 23; `Codigo_Fonte/AT03_TodosAtacam`; Material Teórico, seções 3 a 7.
- **Resultado esperado:** quatro personagens, quatro respostas, um `foreach` e nenhum `if`.

### Intervalo (15 min, não letivo)

O slide 24 fica na tela.

### E4 — A sala do barril (T+85 a T+117, 32 min)

- **Docente:** conduz a **AT04, Parte A**, com as placas (6 min); apresenta o contrato e acompanha a **Parte B** (22 min); compara a classe abstrata com a interface e mostra o exemplo da tomada (4 min).
- **Alunos:** decidem se é a família ou a habilidade que junta os dois; escrevem a `IAtingivel`; assinam o contrato com o barril vazio e leem o que falta; escrevem a `Porta` sozinhos.
- **Recursos:** slides 25 a 33; `Atividades/Placas_AT04.pdf`; o projeto do aluno da AT03; `Codigo_Fonte/Exemplo_NaTomada`; Material Teórico, seções 8 a 12.
- **Resultado esperado:** pessoas, barril e porta na mesma lista, cada um com o seu estrago.

### E5 — Façam a sua inspeção, em dupla (T+117 a T+202, 85 min)

- **Docente:**
    - conta o pedido do supervisor e mostra em que etapa da SA2 a turma está (3 min); liga o treino à oficina (2 min); mostra que apagar código também é programar (2 min); inverte os papéis (2 min);
    - acompanha a **AT05**, indica a AT07 a quem travar e confere V1 a V8 (76 min: preparação 6, Parte A 24, Parte B 22, Parte C 10, Parte D 14).
- **Alunos:** prometem o `Inspecionar` na `Equipamento`; fazem um relatório só e apagam as tabelas antigas; escrevem a interface `IInspecionavel` e o quadro de ferramentas; testam T1 a T4; incluem a segunda medida sem mexer no relatório; atualizam o diagrama; gravam e enviam, cada pessoa a sua parte.
- **Recursos:** slides 34 a 49; o repositório da dupla; `Codigo_Fonte/AT05_BlocosParaCopiar.txt`; `Atividades/drawio/AT05_Oficina_v4.drawio`; `Material_do_Docente/PontoDePartida_Aula8`; Material Teórico, seções 3 a 16; Guia do Visual Studio, seção 21; Guia do Git, seções 23 e 38; AT06; AT07.
- **Resultado esperado:** a INSPEÇÃO DO DIA com oito linhas, em um `foreach`. Quem parar na Parte C leva o diagrama para terminar até a Aula 10.

### E6 — Fechamento (T+202 a T+225, 23 min)

- **Docente:** entrega e explica a **BE-NP1b**, com o exemplo do Skatista, e combina o apoio a quem não tem computador (7 min); faz o resumo com a turma completando (4 min); aplica o semáforo da aula e da dupla e recolhe (6 min); apresenta a Aula 10 (3 min); lembra de sair da conta do GitHub (3 min).
- **Alunos:** escolhem o tema do elenco; completam o resumo; marcam o semáforo, individualmente; saem da conta no computador da escola.
- **Recursos:** slides 50 a 54; `Atividades/Roteiro_BE-NP1b.pdf`; `Codigo_Fonte/NP1b_CadaUmDoSeuJeito`; caderno (fechamento); Material Teórico, seção 18; Guia do Git, seção 27.
- **Resultado esperado:** cada aluno sai com o tema escolhido. A turma diz quando usa a classe base e quando usa a interface. Nenhuma conta fica aberta no laboratório.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 19 seções curtas:

1. onde paramos: a lista não sabia pedir;
2. um pedido, muitas respostas;
3. a base promete, a derivada responde;
4. quem escolhe a resposta é o objeto;
5. a lista de erros vira lista de tarefas;
6. chegou um tipo novo;
7. uma resposta para quem não tem a sua: `virtual`;
8. é da família ou só sabe fazer?
9. a interface é um contrato;
10. assinar e cumprir;
11. classe abstrata ou interface?
12. um exemplo inteiro: na tomada;
13. três sinais novos no diagrama;
14. do jogo para a oficina;
15. código limpo: qual `if` sai e qual fica;
16. erros comuns, com os testes reais;
17. indústria;
18. resumo e palavras novas;
19. verificação.

As saídas do console são as das execuções reais. As duas telas do Visual Studio são capturas reais.

**Apresentação:** `Apresentacao.pptx`, 54 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides, **depois da aula**.
- Os slides **não** trazem as respostas dos pares da AT04 nem o código pronto da AT05: isso fica nas anotações e no gabarito. Quem foi esquecido na AT01 só aparece no slide 7, depois da atividade.

**Guias das ferramentas:** os mesmos de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança. Prender uma linha com triângulo no draw.io está na seção 11 do Material Teórico da Aula 8; os sinais novos, na seção 13 do de hoje.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10; draw.io. |
| Como criar o projeto | Os dois projetos já vêm prontos: `Codigo_Fonte/Exemplo_TreinoDoTime` (E2) e `Codigo_Fonte/Exemplo_NaTomada` (E4). O docente copia as pastas para o computador do projetor e abre (Guia do Visual Studio, seção 10). Os diagramas estão nas pastas `Diagramas`. |
| Passo a passo | Tutorial do docente, seção 3, E2 ("Demonstração — O treino do time") e E4 ("Demonstração — Na tomada"). |
| Código-fonte completo | Nas pastas dos projetos: uma classe por arquivo e o `Program.cs`. |
| Explicação do código | No time, todos são jogadores: a promessa está na base. Na tomada, os aparelhos não são da mesma família: o que os junta é o contrato. |
| Resultado esperado | A turma aponta a promessa e as respostas no primeiro, e o contrato e as assinaturas no segundo. |
| Exemplos de entrada e saída | Os programas não pedem nada pelo teclado. As telas estão abaixo. |
| Possíveis erros e correção | Apague o `Treinar` do `Zagueiro`: aparece o CS0534, que diz quem está devendo. Os outros erros da aula estão no Material Teórico, seção 16, e no Gabarito, seção 9. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

O pedido, igual para todos:

```csharp
foreach (Jogador jogador in time)
{
    Console.WriteLine($"- {jogador.Nome} {jogador.Treinar()}");   // cada um do seu jeito
}
```

Execuções reais:

```text
TREINEM!
- Caio defende 20 pênaltis
- Duda cabeceia 25 bolas para longe
- Bia chuta 40 vezes a gol
- Rafa chuta 25 vezes a gol
```

```text
NA TOMADA
- Celular da Bia: faltam 45 min
- Patinete do Téo: faltam 200 min
- Controle do videogame: faltam 90 min
```

**Validação técnica:**

- 67 programas da aula foram testados com o .NET SDK 10.0.100 em 25/12/2026: os exemplos, os pontos de partida, os passos das atividades, as partes da AT05 nos dois cartões da prova (X e Y), os testes T1 a T4, as soluções, a BE-NP1b, os programas do Material Teórico e as versões com erro.
- 39 compilaram e se comportaram como previsto, inclusive o que para com a recusa, de propósito. Os outros 28 não compilam, também de propósito: são as mensagens que o aluno vai ver.
- O roteiro de Git da dupla (quatro envios de duas pessoas, com `git pull`) foi executado com o Git 2.51.2 (`_fontes/codigo_be_a009.py testar`), com **duas pastas e um repositório no próprio computador**.
- Os diagramas saem do mesmo código que foi testado (`_fontes/drawio_be_a009.py`), e as telas do material foram comparadas, linha por linha, com as execuções (`_fontes/confere_textos_be.py`).
- Os erros CS0534 e CS0535 foram vistos no Visual Studio, em 25/12/2026.
- Os gestos **Ctrl + D** e **Ctrl + I** na linha de uma caixa foram feitos no draw.io, no navegador, numa caixa de teste com o mesmo formato. Com **um** clique, eles valem para a linha; com o segundo clique, para a caixa inteira.

**Não testado:**

- a edição Community do Visual Studio (as telas são da Enterprise);
- o atalho **Ctrl + R, Ctrl + R** num método, na janela do Visual Studio. É o mesmo da Aula 8, com uma classe. **Faça uma vez antes da aula**;
- o envio **deste** projeto ao GitHub com as contas de dois alunos. O `push` e o `pull` com o GitHub de verdade foram testados com uma conta, nas Aulas 18 e 19 de Lógica;
- os tempos com uma turma real;
- a impressão e o recorte das cartas e das placas.

**Pendente (PEN-05 e PEN-10):** conferir no laboratório o Visual Studio com o .NET 10, o draw.io, o Git, o acesso ao GitHub e as contas dos alunos, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_009.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação e retomada: a fila de if (papel e Visual Studio) | 15 min |
| AT02 | Em equipe: a dinâmica "O mesmo pedido" (cartas) | 14 min |
| AT03 | Prática guiada: todos atacam, cada um do seu jeito (Visual Studio) | 40 min |
| AT04 | Prática guiada: a sala do barril (placas e Visual Studio) | 28 min |
| AT05 | **Desafio profissional da SA2, em dupla:** façam a sua inspeção (Visual Studio, draw.io, Terminal e GitHub) | 76 min |
| AT06 | Complementar, para quem terminar a AT05 antes: a playlist misturada | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com o código para completar | 76 min, no lugar do enunciado da AT05 |

**Atividade não presencial:** `Atividades/Roteiro_BE-NP1b.md` (e PDF), *Personagens: cada um do seu jeito*, 5 h, prevista no plano de ensino aprovado e na BE-SA2, seção 4. As 5 horas pertencem às 30 h não presenciais da UC e **não** entram nos 225 min desta aula. Devolutiva na Aula 11, em conversa em duplas. A plataforma e a forma oficial de registro estão pendentes (PEN-09).

Anexos:

- a pasta `Codigo_Fonte/` (2 exemplos, 3 pontos de partida, o projeto da BE-NP1b e os três blocos para copiar e colar);
- a pasta `Atividades/drawio/` (o diagrama de partida e as peças da interface);
- `Atividades/Cartas_AT02.pdf`, 1 página por grupo: sete papéis e uma carta em branco;
- `Atividades/Placas_AT04.pdf`, 1 página por dupla: É UM e SABE;
- as tabelas da AT01 à AT05 e a página de fechamento, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_009.md`. A avaliação é **formativa**, como está na linha BE-A009 do plano de ensino. O resultado de cada critério da SA2 é registrado na Aula 12.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Ler uma fila de `if` e prever a resposta | Diagnóstica, sem nota (MSEP p. 125 e 152) | Folha da AT01 e contagem das mãos | A tabela preenchida antes de executar |
| A ideia do polimorfismo (BE-CT01) | Formativa | Tabela e perguntas da AT02 | As três respostas e o "o pedido não mudou" |
| O polimorfismo e a interface, **segunda verificação** do BE-SA2-CR01 (BE-CT01) | Formativa | Lista V1 a V8, itens V1 e V3 a V5 (MSEP p. 129-133) | A inspeção polimórfica com a interface `IInspecionavel`; os testes T1 a T4 |
| O código sem fila de `if` por tipo, **primeira verificação** do BE-SA2-CR04 (BE-CT03) | Formativa | Lista V1 a V8, itens V2 e V6 | O `Program.cs` com um `foreach` só |
| O trabalho da dupla, **terceira observação** do BE-SA2-CR05 (BE-CS03) | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127), item V8 e semáforo da dupla | Os commits das duas pessoas |
| Três personagens com o tema do aluno (BE-NP1b) | Formativa, com devolutiva na Aula 11 | Lista N1 a N6 | O projeto e a meia página |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página de fechamento do caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 25/12/2026)

1. **O polimorfismo entra por um esquecimento.** A arqueira que faz magia mostra o que a fila de `if` esconde, antes de qualquer palavra nova.
2. **A ideia vem em cartas, sem computador.** O pedido é o mesmo, e cada pessoa responde pelo papel que tirou. A carta em branco mostra que um tipo novo não muda o pedido.
3. **Duas palavras de cada vez:** na AT03, promessa (`abstract`) e resposta (`override`). O contrato (`interface`) só entra na AT04, depois do intervalo.
4. **A Lista de Erros vira lista de tarefas.** O aluno escreve a promessa primeiro e vê três nomes devendo. Cada resposta apaga um erro.
5. **`virtual` é demonstração de 3 minutos,** e não atividade. A oficina usa só `abstract`, porque ninguém pode ficar sem inspeção.
6. **Uma frase decide de novo:** "é um" pede classe base; "sabe" pede interface. As placas são parecidas com as da Aula 8.
7. **O barril é o exemplo da interface,** porque a turma vê na hora que ele não é um personagem. Na oficina, o mesmo papel é do **quadro de ferramentas**.
8. **A dupla apaga as tabelas PRENSAS e TORNOS,** que ela mesma fez na Aula 8. O programa fica menor e mostra mais. As tabelas antigas não foram perda de tempo: elas criaram o problema de hoje.
9. **`CalcularSituacao` passa a se chamar `Inspecionar`,** pelo Renomear, e passa a contar a medida, e não só o resultado.
10. **A segunda medida (vibração e desgaste) entra na Parte C** para provar que o relatório não muda. As recusas dela são entregues prontas, em três blocos.
11. **O quadro de ferramentas, a vibração, o desgaste e os limites são fictícios** e foram criados para esta aula. A BE-SA2 pede a interface `IInspecionavel`, mas não traz esses valores.
12. **Os papéis invertem:** a Pessoa 1 digita as Partes A e D (38 min), e a Pessoa 2, as Partes B e C (32 min).
13. **O diagrama é atualizado, mas não é verificado como critério hoje:** a capacidade BE-CT02 não está na linha desta aula. Ele pode ser terminado até a Aula 10.
14. **A BE-NP1b usa a classe base pronta** e pede três tipos com o tema do aluno. O Skatista é o modelo.
15. **Nenhum critério da SA2 é fechado hoje,** e a inteligência emocional (BE-CS03) fica sem nível.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (cartas, placas, arquivos, teste no laboratório);
    - o passo a passo de cada atividade;
    - as demonstrações e os erros que vão aparecer;
    - o plano B sem internet, os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_009.md` — respostas de todas as atividades, com as saídas reais, os testes T1 a T4, o que esperar da BE-NP1b e as versões com erro.
- `Gabaritos/Codigo/` — as soluções da AT03, da AT04 e da AT06; o exemplo da BE-NP1b; em `Turno_X` e `Turno_Y`, a oficina da AT05 para quem veio do cartão X ou do Y, com o diagrama versão 4.
- `Gabaritos/drawio/` — os diagramas prontos da AT03, da AT04, da AT05 e da AT06.
- `PontoDePartida_Aula8/SA1_CadastroDaOficina` — a oficina como ficou na Aula 8 (cartão X), para a dupla que está sem projeto.
- `../Avaliacao/` — critérios e instrumentos da aula.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A009 do plano de ensino aprovado: BE-CT01 e BE-CT03 (PC p. 48); 4.5 e 4.6 (PC p. 50). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Situação-problema (p. 116), estratégias (p. 121), avaliação (p. 125, 127 e 129-133), estratégia desafiadora (p. 137), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 49 e 50). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: as Partes A (24 min) e B (22 min) da AT05, com mudanças em vários arquivos. A AT07 traz o código para completar, e a Parte D pode ser terminada até a Aula 10. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado; as 5 h da BE-NP1b contadas à parte. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 2 programas inteiros, 9 figuras e diagramas e 2 telas do Visual Studio. |
| Existem exemplos práticos? | Sim: personagens que atacam, a sala do barril, o treino do time, os aparelhos na tomada, a playlist e o galpão do pet shop. Todos executados. |
| Existem atividades contextualizadas? | Sim: o jogo, a playlist e a oficina da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a segunda verificação do BE-SA2-CR01, a primeira do CR04 e a observação do CR05, com a lista V1 a V8, e a lista N1 a N6 da BE-NP1b. |
| Existem instrumentos de avaliação? | Sim: folha da retomada com tabela de decisão, listas de verificação, testes, ficha de observação da dupla, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 25/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: a ideia aparece em papel antes do código; dois treinos com a mesma forma do desafio; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: os personagens e as placas da Aula 8 voltam; o `CalcularSituacao` repetido vira a pergunta do dia; a recusa da Aula 3 volta no quadro; o diagrama ganha a versão 4. |
| Está registrada no cronograma? | Sim, BE-A009 no cronograma mestre (ENC-0094, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 25/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 25/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
| v0.1 | 26/12/2026 | Correção de texto, autorizada pelo docente: a BE-CT03 é "**Aplicar** técnicas de código limpo (clean code)" (PC p. 48). Estava "Utilizar" neste plano, no caderno e no roteiro da BE-NP1b. Atividades, tempos e critérios não mudaram. |
