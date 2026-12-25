# BE-A002 — Métodos e construtor: o objeto que sabe fazer

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 25/12/2026 · **Validação:** aprovada pelo docente responsável em 25/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA1, aprovada em 24/12/2026.
> - BE-A001 v0.1, aprovada em 25/12/2026.
> - Aulas 1 a 14 de Lógica (LOG), aprovadas, que vêm antes desta no cronograma simulado.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula começa por uma história: o status escrito sem acento, que zerou a contagem;
> - o método aparece primeiro com **fichas de papel que respondem quando são chamadas**, e só depois no código;
> - treino com **time de futebol e personagens de videogame**; depois, as prensas;
> - um conceito por vez: o método que faz, o que responde, o que recebe e, por último, o construtor.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A002 |
| Número da aula | 2 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 14/05/2027 (sexta-feira) no cronograma mestre (ENC-0071). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 7,5 h das 195 h presenciais da UC |
| Tema | Métodos e construtor: o objeto que sabe fazer |
| Situação de aprendizagem | BE-SA1 — Da planilha ao objeto: o cadastro da oficina. **Aula 2 de 6 da SA**: Etapa 2, "Dar comportamento e proteção à máquina" (BE-SA1, seção 13). Hoje, o comportamento; na Aula 3, a proteção. |
| Pré-requisitos | Back-End, Aula 1: classe, atributos, `new` e vetor de objetos. Lógica, Aula 14: método, parâmetro, `return`, `void` e as três regras de código limpo. Aulas 5 e 9: commit. |
| Nível de complexidade | Baixa (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; Git para Windows e Terminal do Windows (PowerShell); as fichas e as chamadas da dinâmica, um conjunto para cada quatro alunos; caderno impresso. **Não precisa de internet.** A confirmação dos softwares do laboratório com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **dizer** quem trabalha numa chamada como `bia.MarcarGol();`;
- **diferenciar** o método que faz do método que responde;
- **escrever** métodos dentro da classe, usando os dados do próprio objeto;
- **escrever** um construtor, para o objeto nascer com todos os dados;
- **decidir** se um valor deve ser guardado ou calculado, dizendo por quê;
- **testar** uma regra no limite: um antes, o próprio limite e um depois;
- **melhorar** o cadastro da oficina com um construtor e quatro métodos na classe `Maquina`.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | PC p. 48 | O objeto reúne dados e ações: métodos e construtor em jogadores, personagens e máquinas |
| BE-CT03 | Aplicar técnicas de código limpo | PC p. 48 | Método com verbo no nome e uma tarefa só; formato e regra num lugar só; a tela igual antes e depois da melhoria |

São as capacidades da linha BE-A002 do plano de ensino aprovado. São retomadas, sem conteúdo novo, capacidades de Lógica: métodos e código limpo (LOG-A014) e versionamento (LOG-A005 e LOG-A009).

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 4.3 | Classes | PC p. 49 | Aprofundado: a classe com dados e ações, e o construtor |
| 4.3.5 | Métodos | PC p. 50 | Desenvolvido: `void`, com retorno, com parâmetro; o método que usa os dados do objeto |
| 4.4 | Objetos | PC p. 50 | Aprofundado: criar com o construtor; cada objeto executa o método com os próprios dados |

**O construtor na ementa.** O PC não traz a palavra *construtor*. Ele entra em 4.3 (Classes) e 4.4 (Objetos), porque é a parte da classe que cria o objeto, e está no título da linha BE-A002 do plano aprovado.

**Fora do recorte de hoje:** `private`, propriedades e validação (Aula 3); um arquivo por classe, enumeração e namespace (Aula 4); diagrama de classes (Aula 5). Mais de um construtor e métodos com o mesmo nome não fazem parte da SA1. A palavra `this` aparece só no depurador, para o aluno ler.

### Capacidades socioemocionais

O plano de ensino aprovado não traz capacidade socioemocional na linha BE-A002. O pensamento analítico (BE-CS02), da SA1, continua sendo observado ao longo da SA; hoje não há instrumento próprio.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Relações Socioprofissionais | A conversa "Quem faz o quê na oficina?" (E7): o programa registra e avisa; decidir e consertar é responsabilidade de pessoas |
| Raciocínio Lógico e Análise de Dados | Testar a fronteira com 79, 80 e 81 (AT05); perceber que a contagem continua 1, mas a máquina é outra |
| Leitura e Comunicação | Ler a mensagem do erro e achar a palavra que diz o que faltou (AT04, Parte B) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: ler as chamadas em voz alta e falar em grupo | Audição, fala ou timidez | O aluno aponta a própria ficha e escreve a resposta; um colega lê as chamadas |
| AT02: escrever em quadrinhos pequenos | Coordenação motora ou baixa visão | Imprimir as fichas em A3 |
| AT01: 9 minutos no papel | Ritmo de leitura | Dar mais tempo ou pedir só as perguntas 1, 3 e 6 |
| A diferença entre `Nome` e `nome` | Baixa visão ou dislexia | Aumentar o zoom do editor (Ctrl + roda do mouse); aceitar parâmetros com outro nome, como `nomeNovo` |
| A mensagem da demonstração está em inglês | Quem não lê inglês | O docente lê e traduz: "tentativa de dividir por zero" |
| Letra pequena no projetor | Baixa visão | Entregar o PDF dos slides antes |
| AT05: 64 minutos de trabalho individual | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo; combinar a Parte D para o início da Aula 3 |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Não deixar a máquina nascer sem dados é **robustez** e **integridade**.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
- **Na indústria:** equipamentos que registram as próprias leituras e respondem se estão dentro do limite (Material Teórico, seção 16).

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
| E1 | T+0 a T+12 | 12 | O caminho de hoje e a frase do semáforo (2); quem muda o status? (4); pasta `BE\Aula02` (6) | Exposição dialogada |
| E2 | T+12 a T+35 | 23 | AT01, o método longe da ficha (15); o ajuste da Aula 1 (8) | Atividade prática; avaliação diagnóstica |
| E3 | T+35 a T+60 | 25 | AT02, a ficha que responde (15); atributo e método, faz ou responde (10) | **Dinâmica de grupo**; exposição dialogada |
| E4 | T+60 a T+100 | 40 | O método dentro da classe (10); AT03, a ficha que sabe fazer (30) | Exposição dialogada; atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+100 a T+140 | 40 | O construtor (7); AT04, a batalha do castelo (28); demonstração "Quem está trabalhando?" (5) | Exposição dialogada; atividade prática guiada; demonstração |
| E6 | T+140 a T+210 | 70 | A tela do supervisor, guardar ou calcular e a correspondência com o treino (6); AT05, a máquina que sabe fazer (64) | **Situação-problema**; atividade prática individual com mediação (desafio) |
| E7 | T+210 a T+225 | 15 | Quem faz o quê na oficina? (4); resumo (4); semáforo (4); próxima aula (3) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 12 + 23 + 25 + 40 + 40 + 70 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- retomada, ajuste e dinâmica, sem código novo (E2 e E3): 48 min;
- métodos e construtor, nos treinos (E4 e E5): 80 min;
- desafio: a máquina que sabe fazer (E6): 70 min;
- abertura e fechamento (E1 e E7): 27 min.

### E1 — Quem muda o status? (T+0 a T+12, 12 min)

- **Docente:**
    - mostra o caminho do dia e retoma a frase do semáforo da Aula 1 com mais vermelhos (2 min);
    - conta a história do status escrito sem acento, que zerou a contagem, e pergunta quem deveria mudar o status (4 min);
    - pede a pasta `BE\Aula02` com os arquivos da aula (6 min).
- **Alunos:** dão palpites sobre quem deveria mudar o status; criam a pasta e copiam os arquivos.
- **Recursos:** slides 1 a 5; `Codigo_Fonte`.
- **Resultado esperado:** a turma percebe que qualquer linha do programa muda o status, e os arquivos estão no lugar.

### E2 — O que ficou da Aula 1 (T+12 a T+35, 23 min)

- **Docente:** aplica a **AT01** (9 min no papel e 6 na tela), conta as mãos e decide o que retomar; acompanha o ajuste individual da Aula 1 (8 min) e entrega o ponto de partida a quem precisa.
- **Alunos:** leem o programa sem executar, respondem, executam e corrigem com outra cor; fazem o ajuste pedido no próprio cadastro.
- **Recursos:** slides 6 a 10; caderno (AT01); `Codigo_Fonte/AT01_MetodoLongeDaFicha`; `Material_do_Docente/PontoDePartida_Aula1`; Critérios, seção 2; Material Teórico, seção 1.
- **Resultado esperado:** a turma diz que o método de fora não sabe de quem é o gol; todos têm o cadastro da Aula 1 executando.

### E3 — A ficha que responde (T+35 a T+60, 25 min)

- **Docente:** forma os grupos, demonstra a primeira chamada e acompanha as mesas sem avisar quais chamadas não funcionam (15 min). Depois dá nome às coisas: atributo e método (4 min); `void` e `return` (6 min).
- **Alunos:** cada um é um objeto e só se mexe quando ouve o próprio nome; preenchem a tabela; completam as duas frases.
- **Recursos:** slides 11 a 15; `Atividades/Cartas_A_Ficha_que_Responde_AT02.pdf`; caderno (AT02); Material Teórico, seções 2, 4 e 5.
- **Resultado esperado:** os grupos acham as chamadas 6, 8 e 10 e dizem o que falta em cada uma.

### E4 — O método dentro da classe (T+60 a T+100, 40 min)

- **Docente:** mostra as partes do método e quem trabalha na chamada (10 min); conduz a **AT03** escrevendo junto (30 min: passos de 7, 5, 8, 6 e 4 min).
- **Alunos:** escrevem `MarcarGol`, `Apresentar` e `TrocarCamisa`; preveem os gols antes de executar; mudam o formato num lugar só.
- **Recursos:** slides 16 a 24; `Codigo_Fonte/AT03_FichaQueSabeFazer`; Material Teórico, seções 3 a 6 e 14.
- **Resultado esperado:** três métodos na classe `Jogador`, na tela do passo 5; a maioria prevê 9 e 4.

### Intervalo (15 min, não letivo)

O slide 25 fica na tela.

### E5 — A ficha nasce completa (T+100 a T+140, 40 min)

- **Docente:** responde à pergunta que ficou da Aula 1 com o construtor (7 min); conduz a **AT04** (28 min: Parte A 5, Parte B 12, Parte C 11); faz a **demonstração** "Quem está trabalhando?" (5 min).
- **Alunos:** acham a linha que falta no Kai; escrevem o construtor; provocam o erro do dado que falta e leem a mensagem; escrevem `ReceberDano` e `CalcularSituacao`.
- **Recursos:** slides 26 a 34; `Codigo_Fonte/AT04_BatalhaDoCastelo`; `Material_do_Docente/Demonstracao_QuemTrabalha`; Material Teórico, seções 7 a 10 e 13.
- **Resultado esperado:** nenhum personagem nasce sem vida, e a tela da Parte C mostra Lia 50, Theo 0 e Kai 100.

### E6 — A máquina que sabe fazer (T+140 a T+210, 70 min)

- **Docente:**
    - mostra a tela que o supervisor quer (1 min), a pergunta "guardar ou calcular?", com a mochila (4 min), e a correspondência com o treino (1 min);
    - acompanha a **AT05**, indica a AT07 a quem travar e confere V1 a V6 (64 min: Parte A 8, Parte B 16, Parte C 17, Parte D 13, Parte E 10).
- **Alunos:** traduzem os pedidos do supervisor em métodos; escrevem o construtor sem mudar a tela; registram leituras; calculam a situação e testam a fronteira; escrevem os dois métodos do status; gravam dois commits.
- **Recursos:** slides 35 a 46; o projeto `BE\SA1_CadastroDaOficina` do aluno; `Codigo_Fonte/Exemplo_TimeQueSabeFazer`; Material Teórico, seções 5 a 12 e 15; Guia do Git, seção 20; AT06; AT07.
- **Resultado esperado:** a maioria chega à tela final, sem nenhum `.Status =` fora da classe, com dois commits. Quem parar na Parte C já tem o construtor, um método que faz e um que responde.

### E7 — Fechamento (T+210 a T+225, 15 min)

- **Docente:** conduz a conversa sobre quem faz o quê na oficina (4 min); faz o resumo com a turma completando (4 min); aplica o semáforo e recolhe (4 min); apresenta a Aula 3: a ficha que se protege (3 min).
- **Alunos:** separam o que é do programa e o que é de uma pessoa; completam o resumo; marcam o semáforo.
- **Recursos:** slides 47 a 50; caderno (semáforo); Material Teórico, seções 16 e 17.
- **Resultado esperado:** a turma diz que o programa informa e a pessoa decide; semáforo recolhido.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 18 seções curtas:

1. onde paramos: o método longe da ficha;
2. a ficha ganha uma segunda parte;
3. escrever um método dentro da classe;
4. quem está antes do ponto trabalha;
5. faz ou responde?;
6. o que entra pelos parênteses;
7. a ficha que nasce em branco;
8. escrever o construtor;
9. faltou um dado?;
10. a regra mora na ficha;
11. guardar ou calcular?;
12. a oficina;
13. ver quem está trabalhando, no depurador;
14. código limpo na classe;
15. erros comuns, com os testes reais;
16. indústria;
17. resumo e palavras novas;
18. verificação.

As saídas do console são as das execuções reais. As duas telas do Visual Studio são capturas reais.

**Apresentação:** `Apresentacao.pptx`, 50 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem as respostas das atividades nem o código pronto da AT05: isso fica nas anotações e no gabarito.

**Guias das ferramentas:** os mesmos de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10. |
| Como criar o projeto | O projeto já vem pronto: `Material_do_Docente/Demonstracao_QuemTrabalha` (E5). O docente copia a pasta para o computador do projetor e abre o projeto (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 3, E5 ("Demonstração — Quem está trabalhando?"). |
| Código-fonte completo | `Demonstracao_QuemTrabalha/Program.cs` e a versão pronta, em `Gabaritos/Codigo/Demonstracao_QuemTrabalha_pronta`. |
| Explicação do código | Três jogadoras calculam a média de pontos por jogo. O método divide `Pontos` por `Jogos` sem dizer de quem são. O programa para na vez da Eva, que tem 0 jogos, e o depurador mostra a ficha dela em `this`. |
| Resultado esperado | A turma vê, na janela **Locais**, que `this` é a ficha que estava antes do ponto. |
| Exemplos de entrada e saída | O programa não pede nada pelo teclado. As duas telas estão abaixo. |
| Possíveis erros e correção | Executar com **Ctrl + F5**: o programa fecha sem abrir a janela Locais. Usar **F5**. Os outros erros da aula estão no Material Teórico, seção 15, e no Gabarito, seção 8. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

A linha que para o programa, dentro do método `CalcularMedia`:

```csharp
return Pontos / Jogos;
```

Execução real, antes e depois da correção:

```text
Ana: 20 pontos por jogo
Bia: 15 pontos por jogo
Unhandled exception. System.DivideByZeroException: Attempted to divide by zero.
```

```text
Ana: 20 pontos por jogo
Bia: 15 pontos por jogo
Eva: 0 pontos por jogo
```

**Validação técnica:**

- 64 programas da aula foram testados com o .NET SDK 10.0.100 em 25/12/2026: os exemplos, os pontos de partida, a demonstração, os passos da AT03, as partes da AT04 e da AT05, as soluções e as versões com erro, que estão no Gabarito.
- 44 compilaram com 0 erros e se comportaram como previsto: 1 para no meio, de propósito, e 5 mostram um aviso esperado. Os outros 20 não compilam, também de propósito: são as mensagens que o aluno vai ver.
- O roteiro de Git da AT05 (os dois commits de hoje, depois dos dois da Aula 1) foi executado com o Git 2.51.2 (`_fontes/codigo_be_a002.py testar`).
- As telas do material foram comparadas, linha por linha, com as execuções (`_fontes/confere_textos_be.py`).
- A ficha `this` na janela Locais e o erro do dado que falta foram vistos no Visual Studio, em 25/12/2026.

**Não testado:** a edição Community do Visual Studio (as telas são da Enterprise); a tecla F11 na demonstração, que segue a documentação da Microsoft; a impressão e o recorte das cartas.

**Pendente (PEN-05):** conferir no laboratório o Visual Studio com o .NET 10 e o Git, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_002.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação e retomada: o método longe da ficha (papel e Visual Studio) | 15 min |
| AT02 | Em equipe: a dinâmica "A ficha que responde" (fichas e chamadas) | 15 min |
| AT03 | Prática guiada: a ficha que sabe fazer (Visual Studio) | 30 min |
| AT04 | Prática guiada: a batalha do castelo (Visual Studio) | 28 min |
| AT05 | **Desafio profissional da SA1:** a máquina que sabe fazer (Visual Studio e Terminal) | 64 min |
| AT06 | Complementar, para quem terminar a AT05 antes: a máquina que ninguém mediu | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com as telas esperadas | 64 min, no lugar do enunciado da AT05 |

Anexos:

- a pasta `Codigo_Fonte/` (5 exemplos e 4 pontos de partida);
- `Atividades/Cartas_A_Ficha_que_Responde_AT02.pdf`, 2 páginas: as fichas e as chamadas;
- as tabelas da AT01 à AT05, o registro de decisões e a página do semáforo, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_002.md`. A avaliação é **formativa, por observação**, como está na linha BE-A002 do plano de ensino. O resultado de cada critério da SA1 é registrado na Aula 6.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| O que ficou da Aula 1 e dos métodos de Lógica | Diagnóstica, sem nota (MSEP p. 125 e 152) | Folha da AT01 e contagem das mãos | As respostas escritas antes de executar |
| Métodos, construtor e objetos (BE-CT01), avanço do BE-SA1-CR01 | Formativa | Lista V1 a V6 (MSEP p. 129-133), itens V1 a V5 | A tabela, a tela, o código e a explicação do aluno |
| Quem trabalha em cada chamada (BE-CT01) | Formativa | Tabela da AT02 | As três chamadas que não funcionam |
| Código limpo (BE-CT03), BE-SA1-CR04 | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127) | Nomes com verbo, métodos curtos, a tela igual depois da melhoria |
| Versionamento (retomada de Lógica) | Formativa | Lista V1 a V6, item V6 | `git log --oneline` com os dois commits de hoje; `git status` |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página do semáforo no caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 25/12/2026)

1. **Os métodos vêm antes do construtor.** O aluno já conhece métodos de Lógica. O construtor chega depois, para resolver um problema que ele viu: o personagem sem vida.
2. **"Faz ou responde" no lugar de "com e sem retorno".** As palavras `void` e `return` aparecem ao lado, desde a dinâmica.
3. **O método que responde não mostra na tela.** Quem mostra é o programa. Prepara a API, em que a resposta vai para outro lugar.
4. **`CalcularSituacao` começa com verbo**, como a turma aprendeu em Lógica. A resposta é um texto. Para a pergunta "sim ou não", o `bool` fica como ideia de quem propuser.
5. **A situação é calculada; o status é guardado.** A situação sai de uma conta. O status é a decisão de uma pessoa.
6. **O status não entra pelo construtor.** Toda máquina nova começa operando. Assim, só os métodos mudam o status.
7. **Os dados continuam públicos.** É de propósito: na Aula 3, um limite de −300 °C entra na ficha e mostra por que é preciso proteger.
8. **`this` só aparece no depurador**, para ler. Os parâmetros começam com minúscula, e não é preciso escrever `this.`.
9. **Os campos de texto continuam com `= ""`.** Com o construtor, não faz falta, mas o aluno não precisa mexer no que já funciona.
10. **O repositório continua local.** O GitHub chega na Aula 15 de Lógica, que vem depois desta no cronograma simulado.
11. **Oito minutos para o ajuste da Aula 1**, prometidos na aula anterior. Quem não terminou usa o ponto de partida.
12. **Nenhum critério da SA1 é fechado hoje** e BE-CT03 fica sem nível.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (fichas, chamadas, arquivos);
    - o passo a passo de cada atividade;
    - a demonstração ao vivo e os erros que vão aparecer;
    - os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_002.md` — respostas de todas as atividades, com as saídas reais e as versões com erro testadas.
- `Gabaritos/Codigo/` — as soluções da AT03 à AT06 (`SA1_CadastroDaOficina_aula02` é a da AT05) e a demonstração pronta.
- `Demonstracao_QuemTrabalha` — o projeto da demonstração da E5.
- `PontoDePartida_Aula1/SA1_CadastroDaOficina` — o cadastro como ficou na Aula 1, para quem está sem o projeto.
- `../Avaliacao/` — critérios e instrumentos da aula (retomada, lista V1 a V6, observação do código limpo, registro).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A002 do plano de ensino aprovado: BE-CT01 e BE-CT03 (PC p. 48); 4.3 (PC p. 49); 4.3.5 e 4.4 (PC p. 50). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Situação-problema (p. 116), estratégias (p. 121), avaliação (p. 125, 127 e 129-133), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 49-50). |
| O tempo das atividades é realista? | Em princípio sim. Risco: as Partes B e C da AT05, com 33 min para o construtor, dois métodos e a tabela. A AT07 traz o começo pronto, e a Parte D pode ser terminada no início da Aula 3. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 5 programas de exemplo, 7 figuras e 2 telas do Visual Studio. |
| Existem exemplos práticos? | Sim: time de futebol, personagens de videogame, mochila e cofrinho. Todos executados. |
| Existem atividades contextualizadas? | Sim: o time, a batalha do castelo e a oficina da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: o avanço do BE-SA1-CR01, com a lista V1 a V6, e a primeira observação do CR04. |
| Existem instrumentos de avaliação? | Sim: folha da retomada com tabela de decisão, lista de verificação, ficha de observação, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 25/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: a ideia aparece em papel antes do código; dois treinos com a mesma forma do desafio; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: responde a duas perguntas que ficaram da Aula 1 e continua o mesmo projeto; usa os métodos e as regras de código limpo da Aula 14 de Lógica. |
| Está registrada no cronograma? | Sim, BE-A002 no cronograma mestre (ENC-0071, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 25/12/2026 | Primeira versão completa, enviada para validação. Feita no molde das aulas aprovadas, por orientação do docente. |
| v0.1 | 25/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
