# BE-A001 — Classes e objetos: dos vetores soltos à ficha da máquina

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 25/12/2026 · **Validação:** aprovada pelo docente responsável em 25/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA1, aprovada em 24/12/2026.
> - Aulas 1 a 13 de Lógica (LOG), aprovadas, que vêm antes desta no cronograma simulado.
>
> **Formato:** o mesmo molde das aulas de Lógica, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula começa por uma história: a planilha da oficina, com uma coluna fora do lugar;
> - a ideia de classe e de objeto aparece primeiro com **cartas e fichas de papel**, e só depois no código;
> - treino com **time de futebol e personagens de videogame**; depois, o cadastro das prensas;
> - um conceito por vez: a classe, o `new`, o ponto, o vetor de fichas.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A001 |
| Número da aula | 1 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 07/05/2027 (sexta-feira) no cronograma mestre (ENC-0066). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 3,75 h das 195 h presenciais da UC |
| Tema | Classes e objetos: dos vetores soltos à ficha da máquina |
| Situação de aprendizagem | BE-SA1 — Da planilha ao objeto: o cadastro da oficina. **Aula 1 de 6 da SA**: Etapa 1, "Ler a planilha, achar o defeito e propor as classes" (BE-SA1, seção 13). |
| Pré-requisitos | Lógica, Aulas 6 a 11: `if`, contador, acumulador, `for` e vetor. Aulas 5 e 9: repositório local e commit. Aula 3: criar um projeto de console. |
| Nível de complexidade | Baixa (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; Excel; Git para Windows e Terminal do Windows (PowerShell); as cartas e as fichas da dinâmica, um conjunto para cada quatro alunos; caderno impresso. **Não precisa de internet.** A confirmação dos softwares do laboratório com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **explicar** por que os dados da mesma pessoa ou da mesma máquina precisam andar juntos;
- **diferenciar** a classe, que é o modelo, do objeto, que é a ficha preenchida;
- **escrever** uma classe com atributos de texto e de número;
- **criar** objetos com `new`, preencher e mudar os dados de um deles;
- **percorrer** um vetor de objetos com o `for`;
- **achar** o defeito de uma planilha comparando os dados com a fonte certa;
- **decidir** de quem é cada dado, dizendo por quê;
- **refazer** o cadastro da oficina com a classe `Maquina` e três objetos.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | PC p. 48 | A troca dos vetores paralelos por uma classe e um vetor de objetos, em três assuntos: jogadores, personagens e máquinas |

É a capacidade técnica da linha BE-A001 do plano de ensino aprovado. São retomadas, sem conteúdo novo, capacidades de Lógica: vetores (LOG-CB10), laços e `if` (LOG-CB08 e LOG-CB03) e versionamento (LOG-CB14), PC p. 29-30.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 4 | Programação orientada a objetos | PC p. 49 | Iniciado: por que organizar o programa em objetos |
| 4.1 | Definição | PC p. 49 | Desenvolvido: classe, objeto e atributo, com fichas de papel e com código |
| 4.3 | Classes | PC p. 49 | Iniciado: a classe só com dados. Métodos na Aula 2 |
| 4.3.4 | Atributos | PC p. 50 | Desenvolvido: atributos de texto e de número, valor inicial, atributo novo |
| 4.4 | Objetos | PC p. 50 | Desenvolvido: `new`, o ponto, vários objetos da mesma classe, vetor de objetos |

**A palavra da ementa e a palavra da linguagem.** O PC diz *atributo*. Na documentação do C#, o atributo desta aula se chama *campo* (*field*). O material usa **atributo** e explica a outra palavra uma vez (Material Teórico, seção 4).

**Fora do recorte de hoje:** métodos dentro da classe e construtor (Aula 2); propriedades e proteção dos dados (Aula 3); a classe `OrdemDeServico`, enumeração e namespace (Aula 4); diagrama de classes (Aula 5). A palavra `public` é usada e explicada em uma frase. No cronograma simulado, Lógica só chega aos métodos na LOG-A014, depois desta aula (BE-SA1, seção 17).

### Capacidades socioemocionais

**BE-CS02 — Demonstrar pensamento analítico** (PC p. 49), capacidade socioemocional da SA1.

- Critério gradual BE-SA1-CR05: "Pensamento analítico: separa o problema em partes e explica por que cada dado ficou em cada classe (rubrica de 4 níveis)."
- **Hoje: primeira observação, sem nível.** O aluno compara a planilha com as placas linha por linha e decide de quem é cada dado, com o porquê.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Cidadania e Ética | A conversa "Que dados guardar sobre uma pessoa?" (E7): guardar só o necessário, como pede a LGPD (Material Teórico, seção 14) |
| Raciocínio Lógico e Análise de Dados | Perceber que o total continua certo e mesmo assim há erro (AT02); comparar a planilha com a placa (AT05) |
| Leitura e Comunicação | Explicar uma escolha por escrito, na coluna "Por quê?" (AT05, Parte A) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: mexer em cartas pequenas | Coordenação motora ou baixa visão | Imprimir as cartas ampliadas, em A3; o aluno é o narrador, e um colega move as cartas |
| AT02: as cartas têm três cores | Daltonismo | Cada carta tem também o nome do dado escrito (nome, camisa ou gols) |
| AT02: ouvir a ordem e falar em grupo | Audição, fala ou timidez | O narrador mostra a ordem escrita no caderno; o aluno escolhe o papel que prefere |
| AT01: 12 minutos no papel | Ritmo de leitura ou cálculo | Dar mais tempo ou pedir só as perguntas 2, 3 e 6 |
| As mensagens de exceção estão em inglês | Quem não lê inglês | A tradução está no Material Teórico, seção 15 |
| Letra pequena no projetor e no Visual Studio | Baixa visão | Entregar o PDF dos slides antes; aumentar o zoom do editor (Ctrl + roda do mouse) |
| AT05: 65 minutos de trabalho individual | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo; combinar a Parte D ou a E para o início da Aula 2 |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Manter os dados de cada máquina juntos é **integridade**.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
- **Na indústria:** cadastros de máquinas, planilhas com colunas trocadas e a placa como fonte certa (Material Teórico, seção 16).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 48-51 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Situação-problema | MSEP p. 116 |
| Dinâmica de grupo, exposição dialogada, atividade prática | MSEP p. 121 |
| Funções da avaliação (diagnóstica e formativa) | MSEP p. 125 |
| Instrumentos: ficha de observação e autoavaliação | MSEP p. 127 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Diagnóstico e mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E4 e E5.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+15 | 15 | O caminho de hoje (2); o que é back-end e o mapa da UC (3); a história da oficina (4); pasta `BE\Aula01` (6) | Exposição dialogada |
| E2 | T+15 a T+35 | 20 | AT01, o elenco em três vetores: papel (12) e conferência na tela (8) | Atividade prática; **avaliação diagnóstica** |
| E3 | T+35 a T+60 | 25 | AT02, soltos ou em ficha? (18); classe, objeto e atributo (7) | **Dinâmica de grupo**; exposição dialogada |
| E4 | T+60 a T+105 | 45 | Da ficha ao código (10); AT03, a ficha do jogador (35) | Exposição dialogada; atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+105 a T+135 | 30 | AT04, os personagens do jogo (25); demonstração "Trocar de lugar" (5) | Atividade prática guiada; demonstração |
| E6 | T+135 a T+210 | 75 | A tela do supervisor, a correspondência com o treino e "de quem é este dado?" (10); AT05, o cadastro da oficina (65) | **Situação-problema**; atividade prática individual com mediação (desafio) |
| E7 | T+210 a T+225 | 15 | Que dados guardar sobre uma pessoa? (4); resumo (4); semáforo (4); próxima aula (3) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 15 + 20 + 25 + 45 + 30 + 75 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- diagnóstico e ideia de ficha, sem código novo (E2 e E3): 45 min;
- classe, objeto e vetor de objetos, nos treinos (E4 e E5): 75 min;
- desafio: o cadastro da oficina (E6): 75 min;
- abertura e fechamento (E1 e E7): 30 min.

### E1 — A nova unidade e a história da oficina (T+0 a T+15, 15 min)

- **Docente:**
    - mostra o caminho do dia (2 min);
    - pergunta por que o nível no jogo continua lá quando se troca de celular e apresenta o mapa da unidade (3 min);
    - conta a história da planilha com a coluna organizada e da PRENSA-08 a 90 °C (4 min);
    - pede a pasta `BE\Aula01` com os arquivos da aula (6 min).
- **Alunos:** respondem à pergunta; dão palpites sobre a planilha; criam a pasta e copiam os arquivos.
- **Recursos:** slides 1 a 7; `Codigo_Fonte`; `Planilha_da_Oficina.xlsx`; Material Teórico, seção 1.
- **Resultado esperado:** a turma sabe qual é o problema da oficina e tem os arquivos no lugar.

### E2 — O que ficou de Lógica (T+15 a T+35, 20 min)

- **Docente:** aplica a **AT01**, avisando que não vale nota (12 min no papel); pede a conferência na tela, conta as mãos em cada pergunta e decide o que retomar (8 min).
- **Alunos:** leem o programa sem executar, respondem às seis perguntas, executam e corrigem com outra cor.
- **Recursos:** slides 8 a 11; caderno (AT01); `Codigo_Fonte/AT01_ElencoDoTime`; Critérios, seção 2.
- **Resultado esperado:** o docente sabe o que retomar; a turma percebe que um jogador está em três lugares, ligados só pela posição.

### E3 — Soltos ou em ficha? (T+35 a T+60, 25 min)

- **Docente:** forma os grupos e entrega o envelope A; conduz a rodada A sem avisar que vai dar errado; troca pelo envelope B e repete a mesma ordem (18 min, com a conversa no grupo). Depois mostra o que aconteceu e dá nome às coisas: classe, objeto e atributo (7 min).
- **Alunos:** são os vetores: cada um cuida de um dado; preenchem a tabela; comparam as duas rodadas; completam as duas frases.
- **Recursos:** slides 12 a 18; `Atividades/Cartas_Soltos_ou_em_Ficha_AT02.pdf`; caderno (AT02); Material Teórico, seções 2 e 3.
- **Resultado esperado:** os grupos acham três linhas erradas na rodada A e nenhuma na B e dizem que a ficha em branco é o modelo.

### E4 — Da ficha ao código (T+60 a T+105, 45 min)

- **Docente:** mostra a classe, o `new`, o ponto e o lugar de cada coisa no arquivo (10 min); conduz a **AT03** escrevendo junto (35 min: passos de 8, 7, 5, 4, 4 e 7 min).
- **Alunos:** escrevem a classe `Jogador`; criam a `ana` e a `bia`; preveem se os gols da Bia mudam; veem uma ficha em branco; acrescentam um atributo.
- **Recursos:** slides 19 a 28; Visual Studio; Guia do Visual Studio, seções 2 a 5, 7, 9 e 14; Material Teórico, seções 4 a 8 e 11.
- **Resultado esperado:** duas fichas com o mesmo modelo, na tela do passo 6; a maioria prevê que os gols da Bia não mudam.

### Intervalo (15 min, não letivo)

O slide 29 fica na tela.

### E5 — Um vetor de fichas (T+105 a T+135, 30 min)

- **Docente:** conduz a **AT04** (25 min: Parte A 5, Parte B 13, Parte C 7), com o vetor de fichas explicado no começo da Parte B; faz a **demonstração** "Trocar de lugar" (5 min).
- **Alunos:** acham os três níveis trocados; escrevem a classe `Personagem`; trocam três vetores por um; contam quem pode ir à missão.
- **Recursos:** slides 30 a 35; `Codigo_Fonte/AT04_PersonagensDoJogo`; `Material_do_Docente/Demonstracao_TrocaDeLugar`; Material Teórico, seções 9 e 10.
- **Resultado esperado:** cada personagem com o próprio nível, `Prontos para a missão: 2` e nenhum vetor antigo no programa.

### E6 — O cadastro da oficina (T+135 a T+210, 75 min)

- **Docente:**
    - mostra a tela que o supervisor quer (4 min), a correspondência com o treino (2 min) e a pergunta "de quem é este dado?", com o exemplo do futebol (4 min);
    - acompanha a **AT05**, indica a AT07 a quem travar e confere V1 a V6 (65 min: Parte A 15, Parte B 10, Parte C 16, Parte D 10, Parte E 7, Parte F 7).
- **Alunos:** comparam a planilha com as placas; decidem de quem é cada dado; gravam o programa antigo no primeiro commit; escrevem a classe `Maquina`; criam as três fichas; trocam os vetores; acrescentam o ano e a contagem; gravam o segundo commit.
- **Recursos:** slides 36 a 46; `Atividades/Planilha_da_Oficina.xlsx`; `Codigo_Fonte/SA1_CadastroDaOficina`; `Codigo_Fonte/Exemplo_TimeDeFichas`; Material Teórico, seções 6 a 15; Guia do Git, seções 19 e 20; AT06; AT07.
- **Resultado esperado:** a maioria chega à tela final, com os limites 80, 95 e 70, e dois commits. Quem parar na Parte C já tem a classe e as três fichas.

### E7 — Fechamento (T+210 a T+225, 15 min)

- **Docente:** conduz a conversa sobre os dados do time da escola (4 min); faz o resumo com a turma completando (4 min); aplica o semáforo e recolhe (4 min); apresenta a Aula 2: a ficha que sabe fazer (3 min).
- **Alunos:** decidem o que entra e o que fica de fora da ficha; completam o resumo; marcam o semáforo.
- **Recursos:** slides 47 a 50; caderno (semáforo); Material Teórico, seções 14 e 17.
- **Resultado esperado:** a turma diz que só se guarda o dado de que o programa precisa; semáforo recolhido.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 18 seções curtas:

1. de Lógica para o Back-End;
2. três vetores, uma pessoa;
3. a ideia: uma ficha;
4. escrever o modelo: a classe;
5. onde a classe fica;
6. criar a ficha: `new`;
7. o ponto escolhe o campo;
8. ficha em branco e campo novo;
9. um vetor de fichas;
10. a ficha muda de lugar inteira;
11. ver a ficha por dentro, no depurador;
12. de quem é este dado?;
13. a oficina;
14. que dados guardar sobre uma pessoa?;
15. erros comuns, com os testes reais, e o lugar vazio;
16. indústria;
17. resumo e palavras novas;
18. verificação.

As saídas do console são as das execuções reais. As três telas do Visual Studio são capturas reais.

**Apresentação:** `Apresentacao.pptx`, 50 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem as respostas das atividades nem o código pronto da AT05: isso fica nas anotações e no gabarito.

**Guias das ferramentas:** os mesmos de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10; as fichas de papel da AT02. |
| Como criar o projeto | O projeto já vem pronto: `Material_do_Docente/Demonstracao_TrocaDeLugar` (E5). O docente copia a pasta para o computador do projetor e abre o projeto (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 3, E5 ("Demonstração — Trocar de lugar"). |
| Código-fonte completo | `Demonstracao_TrocaDeLugar/Program.cs` e a versão pronta, em `Gabaritos/Codigo/Demonstracao_TrocaDeLugar_pronta`. |
| Explicação do código | Para trocar duas fichas de lugar, uma fica guardada numa variável, como a ficha de papel que fica na mão. A ficha vai inteira: o nome, a camisa e os gols continuam juntos. |
| Resultado esperado | A Duda vai para a posição 0, com os gols dela. |
| Exemplos de entrada e saída | O programa não pede nada pelo teclado. As duas telas estão abaixo. |
| Possíveis erros e correção | Escrever `fila[0] = fila[1]; fila[1] = fila[0];`, sem guardar uma das fichas: a Duda aparece duas vezes (testado). Os outros erros da aula estão no Material Teórico, seção 15, e no Gabarito, seção 8. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

As três linhas da demonstração, depois do vetor `fila`:

```csharp
Jogador guardada = fila[0];
fila[0] = fila[1];
fila[1] = guardada;
```

Execução real, antes e depois:

```text
0: Ana, 7 gols
1: Duda, 9 gols
```

```text
0: Duda, 9 gols
1: Ana, 7 gols
```

**Validação técnica:**

- 54 programas da aula foram testados com o .NET SDK 10.0.100 em 25/12/2026: os exemplos, os pontos de partida, a demonstração, os passos da AT03 e da AT04, as partes da AT05, as soluções e as versões com erro, que estão no Gabarito.
- 37 compilaram com 0 erros e se comportaram como previsto: 2 deles param no meio, de propósito, para mostrar a exceção, e 1 compila com um aviso esperado (CS8618). Os outros 17 não compilam, também de propósito: são as mensagens que o aluno vai ver.
- O roteiro de Git da AT05 (repositório novo e dois commits) foi executado com o Git 2.51.2 (`_fontes/codigo_be_a001.py testar`).
- A ficha aberta na janela Locais e a exceção do lugar vazio foram vistas no depurador do Visual Studio, em 24/12/2026.
- A planilha foi aberta no Excel e exportada para as imagens do material.

**Não testado:** a edição Community do Visual Studio (as telas são da Enterprise); a impressão e o recorte das cartas.

**Pendente (PEN-05):** conferir no laboratório o Excel, o Visual Studio com o .NET 10 e o Git, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_001.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação e diagnóstico: o elenco em três vetores (papel e Visual Studio) | 20 min |
| AT02 | Em equipe: a dinâmica "Soltos ou em ficha?" (cartas) | 18 min |
| AT03 | Prática guiada: a ficha do jogador (Visual Studio) | 35 min |
| AT04 | Prática guiada: os personagens do jogo (Visual Studio) | 25 min |
| AT05 | **Desafio profissional da SA1:** o cadastro da oficina (Excel, Visual Studio e Terminal) | 65 min |
| AT06 | Complementar, para quem terminar a AT05 antes: duas variáveis, uma ficha só | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com as telas esperadas | 65 min, no lugar do enunciado da AT05 |

Anexos:

- a pasta `Codigo_Fonte/` (6 exemplos e 4 pontos de partida);
- `Atividades/Planilha_da_Oficina.xlsx`, com as abas Maquinas e Ordens;
- `Atividades/Cartas_Soltos_ou_em_Ficha_AT02.pdf`, 2 páginas: o envelope A e o envelope B;
- as tabelas da AT01 à AT05, o registro de decisões e a página do semáforo, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_001.md`. A avaliação é **diagnóstica (retomada de Lógica) e formativa**, como está na linha BE-A001 do plano de ensino. O resultado de cada critério da SA1 é registrado na Aula 6.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| O que a turma traz de Lógica | **Diagnóstica**, sem nota (MSEP p. 125 e 152) | Folha da AT01 e contagem das mãos | As respostas escritas antes de executar |
| Classe, atributos e objetos (BE-CT01), preparação do BE-SA1-CR01 | Formativa | Lista V1 a V6 (MSEP p. 129-133), itens V2 a V5 | A tela, o código e a explicação do aluno |
| Os dados andam juntos (BE-CT01) | Formativa | Tabela da AT02 | A comparação das duas rodadas |
| Pensamento analítico (BE-CS02), BE-SA1-CR05 | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127); item V1 | A tabela "De quem é este dado?", com o porquê |
| Versionamento (retomada de Lógica) | Formativa | Lista V1 a V6, item V6 | `git log --oneline` com dois commits; `git status` |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página do semáforo no caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 25/12/2026)

1. **A classe fica no fim do `Program.cs`.** O aluno vê o modelo e o programa no mesmo arquivo. A separação em arquivos chega na Aula 4, com os namespaces.
2. **Atributos públicos, sem propriedades.** É de propósito: na Aula 3, um dado absurdo entra na ficha e mostra por que é preciso proteger.
3. **O texto começa com `""`.** Evita o aviso CS8618 e a palavra `null` no primeiro dia. O `null` só aparece no "lugar vazio", como consulta.
4. **A palavra "ficha" é usada ao lado de "objeto"** durante a aula inteira. As palavras técnicas aparecem depois da dinâmica.
5. **O programa antigo é gravado no primeiro commit**, mesmo com os limites errados, para o aluno comparar o antes e o depois.
6. **O repositório é local.** O GitHub só é ensinado na Aula 15 de Lógica, que vem depois desta no cronograma simulado.
7. **A placa da máquina é a fonte certa** dos limites. A planilha fica como está: o combinado é avisar o supervisor, e não corrigir o arquivo dele.
8. **A aba Ordens é só analisada hoje.** A classe `OrdemDeServico` é da Aula 4.
9. **A demonstração "Trocar de lugar" é só do docente.** A ordenação de objetos não faz parte do recorte da SA1.
10. **Nenhum critério da SA1 é fechado hoje** e BE-CS02 fica sem nível.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (cartas, planilha, arquivos);
    - o passo a passo de cada atividade;
    - a demonstração ao vivo e os erros que vão aparecer;
    - os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_001.md` — respostas de todas as atividades, com as saídas reais e as versões com erro testadas.
- `Gabaritos/Codigo/` — as soluções da AT03 à AT06 (`SA1_CadastroDaOficina_aula01` é a da AT05) e a demonstração pronta.
- `Demonstracao_TrocaDeLugar` — o projeto da demonstração da E5.
- `../Avaliacao/` — critérios e instrumentos da aula (diagnóstico, lista V1 a V6, observação do pensamento analítico, registro).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A001 do plano de ensino aprovado: BE-CT01 (PC p. 48) e BE-CS02 (PC p. 49); 4, 4.1 e 4.3 (PC p. 49); 4.3.4 e 4.4 (PC p. 50). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Situação-problema (p. 116), estratégias (p. 121), avaliação (p. 125, 127 e 129-133), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 49-50). |
| O tempo das atividades é realista? | Em princípio sim. Risco: a Parte C da AT05, com 16 min para a classe e três fichas. A AT07 traz o começo pronto, e a Parte D pode ser terminada no início da Aula 2. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 6 programas de exemplo, 6 figuras e 3 telas do Visual Studio. |
| Existem exemplos práticos? | Sim: time de futebol, personagens de videogame e músicas. Todos executados. |
| Existem atividades contextualizadas? | Sim: elenco do time, missão do jogo e a oficina da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a preparação do BE-SA1-CR01, com a lista V1 a V6, e a primeira observação do CR05. |
| Existem instrumentos de avaliação? | Sim: folha do diagnóstico com tabela de decisão, lista de verificação, ficha de observação, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 24/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: a ideia aparece em papel antes do código; dois treinos com a mesma forma do desafio; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: o vetor, o `for`, o contador, a tabela alinhada e o commit de Lógica voltam no desafio. |
| Está registrada no cronograma? | Sim, BE-A001 no cronograma mestre (ENC-0066, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 25/12/2026 | Primeira versão completa, enviada para validação. Feita no molde das aulas de Lógica, por orientação do docente. |
| v0.1 | 25/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
