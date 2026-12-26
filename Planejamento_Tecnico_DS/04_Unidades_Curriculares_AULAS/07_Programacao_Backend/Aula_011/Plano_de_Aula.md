# BE-A011 — A oficina não esquece: salvar e carregar em JSON

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 26/12/2026 · **Validação:** aprovada pelo docente responsável em 26/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA2, aprovada em 24/12/2026.
> - BE-A001 a BE-A009 v0.1, aprovadas em 25/12/2026, e BE-A010 v0.1, aprovada em 26/12/2026.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula começa pela **devolutiva da BE-NP1b**: cada um lê o projeto de outra pessoa e conta o que entendeu;
> - o JSON aparece primeiro no papel, com **seis arquivos para fiscalizar**; depois, num jogo que precisa lembrar a fase de cada um;
> - o arquivo é **estragado de propósito** no jogo, antes de chegar à oficina;
> - uma regra para o dia todo: **volta do arquivo o que o construtor recebe**.
>
> Empresa, pessoas, times, jogadores e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A011 |
| Número da aula | 11 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 24/06/2027 (quinta-feira) no cronograma mestre (ENC-0099). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). No mesmo cronograma, a Aula 12, da entrega, é no **dia seguinte**, 25/06/2027. |
| Modalidade | Presencial. A devolutiva da atividade não presencial BE-NP1b é nesta aula. |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 41,25 h das 195 h presenciais da UC |
| Tema | JSON: salvar e carregar os objetos |
| Situação de aprendizagem | BE-SA2 — Uma oficina, muitos equipamentos. **Aula 5 de 6 da SA** (Aula 11 da UC): Etapa 5, a das ordens guardadas em arquivo (BE-SA2, seção 13). **Em dupla.** |
| Pré-requisitos | A oficina da Aula 10, no repositório da dupla, com as dez ordens. Back-End: construtor (Aula 3), regra que recusa com exceção (Aula 4), classe abstrata (Aula 9), `Select` e `Where` (Aula 10). O `try` e o `catch` só foram **lidos**, na Aula 3. De Lógica: ler um arquivo de texto (Aula 13). |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; Git para Windows e Terminal do Windows (PowerShell); GitHub, no navegador; caderno impresso. **Nada novo para instalar:** o `System.Text.Json` vem com o .NET. **A AT05 usa internet** para o `git pull` e o `git push`, e há um plano B. A confirmação dos softwares e do acesso com a TI está pendente (PEN-05), e a das contas do GitHub também (PEN-10). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **ler** o projeto de outra pessoa e dizer o que é comum e o que é próprio de cada tipo;
- **reconhecer** as partes de um JSON e **apontar** a regra quebrada num arquivo com defeito;
- **gravar** uma lista de objetos num arquivo e **carregar** de volta;
- **explicar** por que um dado não voltou do arquivo, olhando o construtor;
- **tratar** o arquivo com erro com `try` e `catch`, sem perder os dados;
- **transformar** um objeto com regras numa ficha só com dados, e a ficha no objeto;
- **entregar**, em dupla, uma oficina que guarda e recupera as ordens.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | PC p. 48 | Os objetos vão para o arquivo e voltam pelo construtor e pelos próprios métodos, com as regras valendo; a classe abstrata não pode ser criada na leitura, e por isso existe a ficha |
| BE-CT03 | Aplicar técnicas de código limpo (clean code) | PC p. 48 | Uma classe só cuida do arquivo; 55 linhas de cadastro saem do `Program.cs`; o erro vira uma frase que ajuda |

São as capacidades da linha BE-A011 do plano de ensino aprovado.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 2.3 | Padrão JSON | PC p. 48 | Desenvolvido |
| 2.3.1 | Sintaxe básica | PC p. 48 | Desenvolvido: cinco regras e o jogo do fiscal (AT02) |
| 2.3.2 | Tipos de dados | PC p. 48 | Desenvolvido: a tabela do JSON e do C\#; número com ponto, texto entre aspas, `true` e `false` |
| 2.3.3 | Formatação | PC p. 48 | Desenvolvido: um dado por linha, o `enum` pelo nome e os acentos |
| 2.3.4 | Coleção de objetos JSON | PC p. 48 | Desenvolvido: a lista de jogos, a de ordens e uma lista dentro de cada ordem |
| 8.6 | Manipulação de dados utilizando JSON | PC p. 50 | Desenvolvido **em arquivo**: ler, corrigir e gravar. O JSON que viaja pela rede é da SA3 (consultar uma API) e da SA4 (criar uma) |

**Fora do recorte de hoje:** banco de dados e JSON na API (SA3 e SA4); a atualização do diagrama com as duas classes novas, que é da entrega (Aula 12); Newtonsoft.Json, CSV e duas pessoas gravando ao mesmo tempo, que só aparecem se alguém perguntar (Gabarito, seção 8).

### Capacidades socioemocionais

O plano de ensino aprovado não traz capacidade socioemocional na linha BE-A011. A capacidade da SA2 é **BE-CS03 — Demonstrar inteligência emocional** (PC p. 49). Há uma **quinta observação, sem nível**, com a mesma ficha: é a última antes da Aula 12, em que o nível é registrado. O fato novo de hoje é a reação ao erro: as ordens somem na frente da dupla.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Leitura e Comunicação | Ler um código alheio e contar o que entendeu (AT01); escrever uma mensagem de erro que ajude quem lê (AT04 e AT05) |
| Raciocínio Lógico e Análise de Dados | Achar a regra quebrada (AT02); descobrir por que as moedas não voltam (AT04) |
| Relações no trabalho | A devolutiva fala do código, e não da pessoa (AT01) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT01: mostrar o próprio projeto a um colega | Ansiedade ou exposição | Escolher com quem trocar; fazer a leitura com o docente; usar o projeto pronto |
| AT01: ler o projeto numa tela alheia | Baixa visão | Aumentar a fonte antes da troca (**Ctrl** e a roda do mouse) |
| AT02: achar uma vírgula no papel | Baixa visão ou dislexia | Imprimir ampliado, com mais espaço entre as linhas; ou abrir os arquivos no computador desde o começo |
| AT02: trabalhar em 8 minutos | Tempo de resposta | Fiscalizar três arquivos (B, D e E) no lugar de seis |
| AT02: o risquinho verde do Visual Studio | Daltonismo | Ler o aviso com o mouse em cima ou na **Lista de Erros** |
| AT05: trabalhar em dupla | Dificuldade de interação | Manter o arranjo combinado na Aula 7 |
| Letra pequena no projetor | Baixa visão | Entregar o caderno ampliado e, depois da AT02, o PDF dos slides |
| AT05: 80 minutos de trabalho | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo; parar na Parte B já cumpre o principal |
| Jogo do fechamento: polegar para cima ou para baixo | Mobilidade das mãos | Dizer "passa" ou "não passa" em voz alta |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - O arquivo com erro não derruba o programa: isso é **robustez**. A cópia guardada antes de gravar por cima protege a **integridade**. O arquivo aberto, que qualquer pessoa muda, abre a conversa sobre **segurança**.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - **Boas práticas:** uma classe para cuidar do arquivo. **Depuração:** ler a exceção até a linha do defeito. **Versionamento:** os dados também vão no commit, e mudam a cada execução.
- **Na indústria:** configuração de máquina, leituras de sensores e troca de dados entre sistemas (Material Teórico, seções 13 e 16).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 48, 49, 50 e 51 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Situação-problema e estratégia desafiadora | MSEP p. 116 e 137 |
| Exposição dialogada, atividade prática | MSEP p. 121 |
| Gameficação | MSEP p. 123 |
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
| E1 | T+0 a T+25 | 25 | O caminho de hoje (2); a frase com mais vermelhos (3); AT01, ler o projeto de outra pessoa (18); o programa esquece (2) | Exposição dialogada; atividade em dupla; devolutiva |
| E2 | T+25 a T+52 | 27 | O que é um JSON (7); AT02, o fiscal de JSON (18); onde a gente tropeçou (2) | Exposição dialogada; **gameficação** |
| E3 | T+52 a T+85 | 33 | AT03, o jogo que lembra (30); dois programas, um arquivo (3) | Atividade prática guiada; demonstração |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E4 | T+85 a T+115 | 30 | AT04, o save estragado (28); a regra do dia (2) | Atividade prática guiada; exposição dialogada |
| E5 | T+115 a T+203 | 88 | O pedido (2); do treino para a oficina (2); a ordem vira ficha (2); quem cuida do arquivo e quem digita (2); AT05 (80) | **Situação-problema**; atividade prática em dupla com mediação (desafio) |
| E6 | T+203 a T+225 | 22 | Passa ou não passa? (5); resumo (4); semáforo da aula e da dupla (6); próxima aula (4); sair da conta (3) | Gameficação; exposição dialogada; autoavaliação |

**Conferência do tempo:** 25 + 27 + 33 + 30 + 88 + 22 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- retomada e devolutiva (E1): 25 min;
- o jogo e os dois treinos (E2 a E4): 90 min;
- desafio em dupla (E5): 88 min;
- fechamento (E6): 22 min.

### E1 — Ler o projeto de outra pessoa (T+0 a T+25, 25 min)

- **Docente:**
    - mostra o caminho do dia (2 min) e retoma a frase do semáforo da Aula 10 com mais vermelhos (3 min);
    - forma duplas diferentes das da SA2 e conduz a **AT01** (18 min: trocar de lugar 2, ler 7, conversar 6, marcar a própria lista 3);
    - circula com a lista da turma e olha N4 e N5 em cada projeto;
    - mostra o que acontece com os dados quando o programa fecha (2 min).
- **Alunos:** leem um projeto alheio sem ajuda de quem fez; contam o que entenderam; marcam N1 a N6 no próprio projeto e escolhem uma data para o que falta.
- **Recursos:** slides 1 a 7; caderno (AT01); os projetos da BE-NP1b; `Codigo_Fonte/AT01_ProjetoParaLer`; Material Teórico, seção 1.
- **Resultado esperado:** cada aluno recebe uma devolutiva sobre o próprio código e sabe o que falta.

### E2 — O fiscal de JSON (T+25 a T+52, 27 min)

- **Docente:** mostra as partes de um JSON, as cinco regras e os tipos (7 min); conduz a **AT02** (18 min: papel 8, programa fiscal 4, conserto 6); fecha com o arquivo que mais enganou (2 min).
- **Alunos:** fiscalizam seis arquivos no papel; conferem com o programa; consertam os quatro que não passam, com a ajuda do Visual Studio.
- **Recursos:** slides 8 a 14; caderno (AT02); `Codigo_Fonte/AT02_FiscalDeJson`; Material Teórico, seções 2 e 3.
- **Resultado esperado:** a turma diz a regra quebrada, e não só "está errado", e olha também a linha de cima.

A gameficação usa elementos de jogo com um objetivo de aprendizagem claro (MSEP p. 123). Aqui o objetivo é um só: reconhecer as regras do JSON. Os pontos não viram nota.

### E3 — O jogo que lembra (T+52 a T+85, 33 min)

- **Docente:** conduz a **AT03** (30 min: ver o problema 4, gravar 8, um dado por linha 4, carregar 10, mexer no arquivo 4); mostra o arquivo que outro programa gravou (3 min).
- **Alunos:** veem o jogo esquecer; gravam; encontram o arquivo no Gerenciador de Soluções; carregam; veem a fase subir; mudam o arquivo à mão.
- **Recursos:** slides 15 a 22; `Codigo_Fonte/AT03_JogoSalvo` e `Codigo_Fonte/Exemplo_LeiturasDaPrensa`; Material Teórico, seções 4 a 7, 13 e 14.
- **Resultado esperado:** a fase da Bia sobe a cada abertura, e o aluno aponta de onde veio o número.

### Intervalo (15 min, não letivo)

O slide 23 fica na tela.

### E4 — O save estragado (T+85 a T+115, 30 min)

- **Docente:** conduz a **AT04** (28 min: Parte A, estragar, 6; Parte B, tratar, 12; Parte C, as moedas, 10); escreve no quadro a regra que a turma disser (2 min).
- **Alunos:** leem a exceção até a linha do defeito; escrevem o `try` e o `catch`; percebem que o próprio programa apagou os dados e guardam uma cópia; descobrem que o construtor não recebia as moedas.
- **Recursos:** slides 24 a 31; o projeto do aluno da AT03, com a pasta `exemplos`; Material Teórico, seções 8 e 9.
- **Resultado esperado:** o programa avisa a linha, guarda a cópia e as moedas voltam.

### E5 — A oficina não esquece, em dupla (T+115 a T+203, 88 min)

- **Docente:**
    - conta o pedido e mostra em que etapa da SA2 a turma está (2 min); liga o treino à oficina (2 min); mostra a ordem que vira ficha (2 min); apresenta a classe que cuida do arquivo e quem digita o quê (2 min);
    - acompanha a **AT05**, indica a AT07 a quem travar e confere V1 a V8 (80 min: preparação 6, Parte A 20, Parte B 22, Parte C 16, Parte D 16).
- **Alunos:** gravam as dez ordens; carregam do arquivo e apagam o cadastro do `Program.cs`; concluem uma ordem no fim do turno e a encontram concluída ao abrir de novo; tratam o arquivo com erro; gravam e enviam, cada pessoa a sua parte.
- **Recursos:** slides 32 a 47; o repositório da dupla; `Codigo_Fonte/AT05_Arquivos`; `Material_do_Docente/PontoDePartida_Aula10`; Material Teórico, seções 8 a 12; Guia do Git, seções 23 e 38; AT06; AT07.
- **Resultado esperado:** o sistema que guarda e recupera as ordens. Quem parar na Parte B já tem o essencial para a entrega.

### E6 — Fechamento (T+203 a T+225, 22 min)

- **Docente:** faz o jogo "Passa ou não passa?" (5 min); faz o resumo com a turma completando (4 min); aplica o semáforo da aula e da dupla e recolhe (6 min); apresenta a entrega da Aula 12 (4 min); confere os commits e lembra de sair da conta do GitHub (3 min).
- **Alunos:** dizem se o JSON passa e que regra foi quebrada; completam o resumo; marcam o semáforo, individualmente; saem da conta no computador da escola.
- **Recursos:** slides 48 a 52; caderno (fechamento); Material Teórico, seção 17; Guia do Git, seção 27.
- **Resultado esperado:** a turma sabe o que falta para a entrega. Nenhuma conta fica aberta no laboratório.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 18 seções curtas:

1. o programa esquece;
2. JSON: a ficha que pessoas e programas leem;
3. cinco regras;
4. onde o arquivo mora;
5. gravar: dois passos;
6. um dado por linha;
7. carregar: o caminho de volta;
8. volta do arquivo o que o construtor recebe;
9. o arquivo com erro;
10. da ordem para a ficha;
11. uma classe para cuidar do arquivo;
12. três ajustes no formato;
13. dois programas, um arquivo;
14. um arquivo que não é seu;
15. erros comuns, com os testes reais;
16. indústria;
17. resumo e palavras novas;
18. verificação.

As saídas do console são as das execuções reais. As três telas do Visual Studio são capturas reais.

**Apresentação:** `Apresentacao.pptx`, 52 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides, **depois da aula**.
- Os slides **não** trazem as respostas da AT02 nem o código pronto da AT05: isso fica nas anotações e no gabarito.

**Guias das ferramentas:** os mesmos de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10. |
| Como criar o projeto | O projeto já vem pronto: `Codigo_Fonte/Exemplo_LeiturasDaPrensa` (E3). O docente copia a pasta para o computador do projetor e abre (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 3, E3 ("Fechamento: dois programas, um arquivo"). |
| Código-fonte completo | Na pasta do projeto: a classe `Leitura`, o `Program.cs` e o arquivo `leituras.json`. |
| Explicação do código | O `leituras.json` faz o papel do arquivo que um sensor gravou. O programa carrega, pergunta com o `Where` da Aula 10 e grava a resposta no `resumo.json`. |
| Resultado esperado | A turma vê que o JSON é a língua comum entre dois programas que não se conhecem. |
| Exemplos de entrada e saída | O programa não pede nada pelo teclado. A tela está abaixo. |
| Possíveis erros e correção | Troque um ponto por vírgula no `leituras.json`: aparece a `JsonException`, com a linha. Os outros erros da aula estão no Material Teórico, seção 15, e no Gabarito, seção 8. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

Execução real:

```text
Leituras: 6
09:00  83 °C, acima de 80
11:00  86 °C, acima de 80
```

**Validação técnica:**

- 45 programas da aula foram testados com o .NET SDK 10.0.100 em 26/12/2026: os exemplos, os pontos de partida, os passos das atividades, as partes da AT05 nos dois cartões da prova (X e Y), os testes T1 a T4, as soluções, os programas do Material Teórico e as versões com erro.
- 38 compilaram e se comportaram como previsto, inclusive os que param com o arquivo estragado, de propósito. Os outros 7 não compilam, também de propósito: são as mensagens que o aluno vai ver.
- Os programas que leem arquivo foram executados várias vezes em seguida, para ver o que a execução anterior deixou no arquivo. As telas das Partes A e B da AT05 foram comparadas linha por linha: são iguais.
- O roteiro de Git da dupla (quatro envios de duas pessoas, com `git pull`, e o `git pull` recusado) foi executado com o Git 2.51.2 (`_fontes/codigo_be_a011.py testar`), com **duas pastas e um repositório no próprio computador**.
- As telas do material foram comparadas, linha por linha, com as execuções (`_fontes/confere_textos_be.py`).
- O arquivo no Gerenciador de Soluções, o risquinho da vírgula esquecida e a `JsonException` foram vistos no Visual Studio, em 26/12/2026.

**Não testado:**

- a edição Community do Visual Studio (as telas são da Enterprise);
- o aviso do Visual Studio quando o programa muda um arquivo que está aberto no editor. **Faça uma vez antes da aula**;
- o envio **deste** projeto ao GitHub com as contas de dois alunos. O `push` e o `pull` com o GitHub de verdade foram testados com uma conta, nas Aulas 18 e 19 de Lógica;
- os tempos com uma turma real.

**Pendente (PEN-05 e PEN-10):** conferir no laboratório o Visual Studio com o .NET 10, o Git, o acesso ao GitHub e as contas dos alunos, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_011.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Devolutiva da BE-NP1b, em dupla: ler o projeto de outra pessoa (Visual Studio e papel) | 18 min |
| AT02 | Em dupla: o jogo do fiscal de JSON (papel e Visual Studio) | 18 min |
| AT03 | Prática guiada: o jogo que lembra (Visual Studio) | 30 min |
| AT04 | Prática guiada: o save estragado (Visual Studio) | 28 min |
| AT05 | **Desafio profissional da SA2, em dupla:** a oficina não esquece (Visual Studio, Terminal e GitHub) | 80 min |
| AT06 | Complementar, para quem terminar a AT05 antes: a tabela que veio de outro programa | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com o código para completar | 80 min, no lugar do enunciado da AT05 |

**Atividade não presencial:** nenhuma nova. A BE-NP1b termina hoje, com a devolutiva na AT01.

Anexos:

- a pasta `Codigo_Fonte/` (1 exemplo, 4 pontos de partida e a pasta `AT05_Arquivos`, com as duas classes da oficina);
- as tabelas da AT01 à AT05 e a página de fechamento, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_011.md`. A avaliação é **formativa**, como está na linha BE-A011 do plano de ensino. O resultado de cada critério da SA2 é registrado na Aula 12.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| O próprio projeto de herança e polimorfismo (BE-CT01) | Formativa, devolutiva da BE-NP1b | Lista N1 a N6 e a leitura do colega (AT01) | O projeto, a explicação e a lista marcada pelo autor |
| A sintaxe do JSON | Formativa | Tabela da AT02 | A linha e a regra quebrada em cada arquivo |
| As ordens que voltam iguais e o arquivo com erro, **primeira verificação** do BE-SA2-CR02 (BE-CT01) | Formativa | Lista V1 a V8, itens V1 a V6 (MSEP p. 129-133) | O sistema que guarda e recupera as ordens |
| O código sem repetição, **terceira verificação** do BE-SA2-CR04 (BE-CT03) | Formativa | Lista V1 a V8, itens V2 e V7 | O `Program.cs` com 54 linhas a menos; uma classe para o arquivo |
| O trabalho da dupla, **quinta observação** do BE-SA2-CR05 (BE-CS03) | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127), item V8 e semáforo da dupla | A reação ao erro; os commits das duas pessoas |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página de fechamento do caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 26/12/2026)

1. **A devolutiva da BE-NP1b é a retomada da aula.** Quem lê conta o que entendeu; quem fez só escuta. A dupla é diferente da dupla da SA2.
2. **As regras do JSON entram com seis arquivos no papel,** e dois deles estão certos. Achar defeito onde não tem também ensina.
3. **O treino é um jogo salvo.** Todo mundo já perdeu um progresso por não salvar.
4. **O arquivo fica na pasta do projeto,** com o caminho `../../../` já pronto. Assim, o aluno vê o arquivo no Visual Studio, e ele vai no commit.
5. **O `try` e o `catch` são escritos hoje pela primeira vez,** pelo aluno. Antes, eles só foram lidos (Aula 3).
6. **O programa que não cai apaga os dados, de propósito.** A turma descobre sozinha que esconder o erro é pior e cria a cópia.
7. **Uma regra para o dia todo:** volta do arquivo o que o construtor recebe. O `init` e os atributos do `System.Text.Json` ficam de fora.
8. **A oficina grava uma ficha,** e não a ordem inteira. O motivo é real e foi testado: o programa não consegue criar um `Equipamento`, que é abstrato.
9. **A volta usa os métodos da própria ordem** (`Incluir`, `Iniciar` e `Concluir`), que já vêm prontos no `RefazerOrdem`. As regras da Aula 4 continuam valendo.
10. **Metade da `ArquivoDeOrdens` vem pronta:** o caminho, o formato e as duas transformações. A dupla escreve o `Gravar` e o `Carregar`.
11. **O formato já vem com o `enum` pelo nome e com os acentos.** A explicação está no Material Teórico, seção 12.
12. **A pergunta do fim do turno é uma só:** que ordem foi concluída? Um menu ficaria grande demais para hoje.
13. **Os papéis invertem:** a Pessoa 1 digita as Partes A e C (36 min), e a Pessoa 2, as Partes B e D (38 min).
14. **O diagrama não muda hoje.** As classes `ArquivoDeOrdens` e `OrdemGravada` entram nele na entrega.
15. **Nenhum critério da SA2 é fechado hoje,** e a inteligência emocional (BE-CS03) fica sem nível.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (duplas, arquivos, teste no laboratório);
    - o passo a passo de cada atividade;
    - a demonstração e os erros que vão aparecer;
    - o plano B sem internet, os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_011.md` — respostas de todas as atividades, com as saídas reais dos cartões X e Y, os testes T1 a T4 e as versões com erro.
- `Gabaritos/Codigo/` — as soluções da AT02, da AT03, da AT04 e da AT06; em `Turno_X` e `Turno_Y`, a oficina da AT05 para quem veio do cartão X ou do Y.
- `PontoDePartida_Aula10/SA1_CadastroDaOficina` — a oficina como ficou na Aula 10 (cartão X), para a dupla que está sem projeto.
- `../Avaliacao/` — critérios e instrumentos da aula.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A011 do plano de ensino aprovado: BE-CT01 e BE-CT03 (PC p. 48); 2.3 a 2.3.4 (PC p. 48) e 8.6 (PC p. 50). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Situação-problema (p. 116), estratégias (p. 121), gameficação (p. 123), avaliação (p. 125, 127 e 129-133), estratégia desafiadora (p. 137), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 48 e 50). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: a Parte B da AT04 (12 min) e as Partes A e B da AT05 (20 e 22 min). A AT07 traz o código para completar, e as Partes C e D podem ser terminadas depois. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 3 programas inteiros, 7 figuras e 3 telas do Visual Studio. |
| Existem exemplos práticos? | Sim: o jogo salvo, as leituras da prensa, a tabela do campeonato, a mochila e a cozinha da AT01. Todos executados. |
| Existem atividades contextualizadas? | Sim: o jogo salvo, o campeonato e a oficina da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 26/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a primeira verificação do BE-SA2-CR02, a terceira do CR04 e a observação do CR05, com a lista V1 a V8. |
| Existem instrumentos de avaliação? | Sim: lista N1 a N6 com a leitura do colega, tabela do fiscal, lista de verificação, ficha de observação da dupla, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 26/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: as regras aparecem no papel antes do código; dois treinos com a mesma forma do desafio; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: o construtor da Aula 3, a regra que recusa da Aula 4, a classe abstrata da Aula 9 e o `Select` da Aula 10 resolvem o problema de hoje; a pergunta que fechou a Aula 10 ("onde foram parar as ordens?") abre a aula. |
| Está registrada no cronograma? | Sim, BE-A011 no cronograma mestre (ENC-0099, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 26/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 26/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
