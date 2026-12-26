# Aula 12 — Critérios e instrumentos de avaliação

**BE-A012 · BE-SA2 (Etapa 6) · Status de produção: Aguardando validação (v0.1, 26/12/2026)**

Fundamentos:

- situação-problema (MSEP p. 116) e estratégia desafiadora (MSEP p. 137);
- gameficação (MSEP p. 123);
- funções da avaliação: diagnóstica, formativa e somativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127), prova prática (MSEP p. 128) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- diagnóstico e mediação na prática docente (MSEP p. 152);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA2 (`../../Situacoes_de_Aprendizagem/BE-SA2.md`, seções 14 a 18).

> A avaliação desta aula é **somativa da SA2 e recuperação das SAs 1 e 2**, como está na linha BE-A012 do plano de ensino aprovado. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).** Este material não define nota mínima, peso nem data de recuperação.

## 1. Os critérios da SA2 e onde cada um aparece

| Critério | Tipo | Capacidade | Texto oficial | O que é da dupla | O que é de cada pessoa |
|---|---|---|---|---|---|
| BE-SA2-CR01 | Dicotômico | BE-CT01 | "Herança, interface e polimorfismo são usados onde o problema pede: incluir o equipamento surpresa não exige mudar as classes que já existiam." | A classe nova, a tela e o `git status --short` | Parte D, questão 1, e a pergunta do docente |
| BE-SA2-CR02 | Dicotômico | BE-CT01 | "As ordens gravadas em JSON voltam iguais quando o programa é aberto de novo, e o arquivo com erro não derruba o programa." | A ordem 111 e os testes T2 e T3 | Parte D, questão 2, e a pergunta do docente |
| BE-SA2-CR03 | Dicotômico | BE-CT02 | "O diagrama diferencia herança, agregação e composição e corresponde ao código." | O diagrama versão 5 | Parte D, questão 3 |
| BE-SA2-CR04 | Gradual | BE-CT03 | "Código limpo: sem repetição, sem sequência de if por tipo e com nomes que explicam (rubrica de 4 níveis)." | O código entregue | A autoavaliação ("a linha que prova") e a conversa |
| BE-SA2-CR05 | Gradual | BE-CS03 | "Inteligência emocional: ouve, divide as tarefas e resolve as divergências da dupla com respeito (rubrica de 4 níveis)." | Os commits das duas pessoas | As fichas das Aulas 7 a 11, a observação de hoje, a apresentação e a avaliação por pares |

**A regra da dupla.** O produto é um só, mas o resultado é **de cada pessoa**. Nos três dicotômicos, a pessoa atende quando o **produto está certo** *e* ela **explica** com as próprias palavras, na Parte D ou na conversa. Se o produto está certo e a explicação não aparece, o critério fica aberto **só para ela**.

## 2. O começo da aula (E1, 3 min)

Conte os vermelhos das frases 1 a 3 do semáforo da Aula 11 e comece pela frase que mais teve. Uma pergunta e uma resposta curta bastam:

| Frase com mais vermelhos | A pergunta de 2 minutos |
|---|---|
| 1. Achar a regra quebrada num JSON | "`{ "Fase": 3 "Zerado": false }`. O que falta?" |
| 2. Gravar e carregar | "Quais são as duas viagens que estavam no quadro?" |
| 3. O que volta do arquivo | "As moedas não voltaram. Quem não sabia delas?" |

**V1 a V8 da Aula 11** de quem não foi visto: confira nos 5 minutos em que as duplas abrem o projeto. **Quem não tem a Parte D** faz o `try` e o `catch` no lugar do jogo.

## 3. A prova prática (AT02, ou AT02 com a AT07)

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT01 (herança, polimorfismo e JSON), BE-CT02 (diagrama), BE-CT03 (código limpo) e BE-CS03 (inteligência emocional). |
| **Como será avaliado** | Em dupla, durante 47 min, e individual, por escrito, durante 8 min. Consultam o próprio projeto, os cadernos, os materiais teóricos, os exemplos e os guias. Não consultam outra dupla nem assistente de inteligência artificial. O docente passa em cada dupla cerca de 3 min e pergunta a cada pessoa sobre a parte que a **outra** digitou. |
| **Instrumento** | Prova prática com o equipamento surpresa e lista de verificação (MSEP p. 128-133); duas rubricas de 4 níveis. |
| **Evidência esperada** | O repositório com os três commits de hoje, das duas pessoas; o `ordens.json` com a ordem 111; o diagrama versão 5; as folhas da prova. |
| **Estratégia de feedback** | Na hora: diga só **o que apareceu**, sem dizer a causa. A dupla pode corrigir até o fim. Coletivo na E6. Individual e escrito, por critério, na Aula 13. |
| **Recuperação** | Contínua: a correção até o fim da prova. Paralela: hoje, na E5, e depois, com o clube do bairro (seção 7). |

### Lista de verificação

| Critério | Atende quando... | Atende | Não atende |
|---|---|---|---|
| CR01 | A classe nova herda de `Equipamento` e tem o seu `Inspecionar`. As linhas dos dois equipamentos estão certas na tela, com o primeiro `Dentro do limite`. Limite ou medida fora da faixa é recusado. **Nenhuma classe que já existia mudou:** só há um arquivo novo e o `Program.cs`. **E** a pessoa explica por que o `foreach` não precisou mudar. | | |
| CR02 | A ordem 111 aparece e, concluída, continua concluída ao abrir de novo. Sem a vírgula, o programa avisa, guarda a cópia e não para. **E** a pessoa conta o caminho: grava no fim, carrega no começo. | | |
| CR03 | O diagrama versão 5 tem a classe nova, a `OrdemGravada` e a `ArquivoDeOrdens`, com as mesmas linhas do código. Os três tipos de ligação estão no lugar certo. **E** a pessoa dá um exemplo de cada e diz o que olhou no código. | | |

O CR04 e o CR05 usam as rubricas das seções 4 e 5.

### O que cada defeito mostra

Testado em 26/12/2026 com versões erradas de propósito:

| Defeito | O que aparece | Critério |
|---|---|---|
| `>=` no lugar de `>` | O primeiro equipamento `ACIMA DO LIMITE` | CR01 |
| O construtor guarda sem perguntar | Limite 0 aceito, sem mensagem | CR01 |
| Herdou de `Prensa` | "Limite inválido na PONTE-01: 5000 °C. Use de 1 a 150." | CR01 |
| Um `if` por tipo na inspeção | A tela sai **certa**. Só a leitura do código mostra | CR01 e CR04 |
| Mudou o `Equipamento.cs` para o tipo novo caber | A tela sai **certa**. O `git status --short` mostra ` M Maquinas/Equipamento.cs` | CR01 |
| Esqueceu o `Add` | O programa para, na ordem 111 | CR01 |
| O `catch` está vazio | O programa não para, não avisa e **perde** as ordens | CR02 |
| Sem `try` | O arquivo com erro derruba o programa | CR02 |
| O `Gravar` sem o `formato` | Na segunda vez, o arquivo não é entendido | CR02 |

**Casos de dúvida** (propostas da v0.1, aguardando validação):

- **Mudaram uma classe antiga só para arrumar um nome ou apagar uma linha:** CR01 atende. O critério fala do que o equipamento novo **exigiu**. Pergunte: "se eu desfizer essa mudança, a ponte continua funcionando?".
- **Usaram `virtual` ou acrescentaram algo na base que serve a todos:** pergunte por quê. Se a prensa e o torno também passaram a usar, é uma decisão de projeto. Se só o tipo novo usa, o lugar era a classe nova: CR01 "não atende" até mudar.
- **Escreveram "herda de Equipamento" na Parte D, sem falar da resposta própria:** pergunte de novo, falando. A conversa vale tanto quanto a folha.
- **Só uma pessoa explica:** o critério fecha para ela. A outra vai para a parte marcada do roteiro, com o produto já certo: basta a conversa.
- **O valor do cartão foi copiado errado** (3200 virou 3000): peça para reler o cartão. Não é critério.
- **A mensagem do `throw` é diferente:** atende. O que conta é recusar.
- **A ordem 111 tem outro texto no serviço ou um erro de português:** atende.
- **O total de minutos é diferente do gabarito:** outras ordens foram concluídas antes. Confira pela diferença: 120 (X) ou 90 (Y).
- **No T3, a dupla apagou outra vírgula:** vale, se o programa avisou e guardou a cópia.
- **O diagrama ainda não tinha alguma linha da Aula 9:** CR03 pede que ele **corresponda ao código**. Mostre qual caixa está diferente e deixe corrigir.
- **Falta a linha «usa»:** atende. O texto do critério fala de herança, agregação e composição.
- **Colaram as peças, mas uma ligação está solta ou ao contrário:** o losango no lado errado muda o sentido: "não atende" até corrigir. Se só a ponta está solta, sem encostar, atende. Escreva na devolutiva.
- **A dupla usou o ponto de partida do docente:** os critérios dependem mais da explicação. No CR02, peça para a pessoa apontar o trecho que grava e o que carrega.
- **O programa está certo, mas não foi enviado:** nenhum dos três primeiros critérios fala do envio. O commit é feito na hora. Sem commits das duas pessoas, olhe o CR05 com mais atenção, e não com castigo: às vezes, é só o `user.name`.
- **A Parte D está em branco:** pergunte falando, na E5. Em branco não é "não atende": é "ainda não sei".

### O conferidor opcional (`Conferir_SA2.ps1`)

Em cerca de 4 segundos, o script executa o programa quatro vezes, testa a classe nova com seis valores, compara cada linha e cada ligação do código com o draw.io, mostra que arquivos mudaram e aponta `if` por tipo, `catch` vazio e nome curto. Trabalha numa **cópia temporária**. **Ele não decide o critério:** não ouve a explicação. O uso está no Guia do Docente, seção 5.

## 4. Código limpo: a rubrica (CR04)

**BE-CT03 — Aplicar técnicas de código limpo (clean code)** (PC p. 48).

| Nível | O que se vê no código |
|---|---|
| 4 — Plenamente desenvolvida | Os três sinais valem no projeto inteiro, e a pessoa **explica por que** uma parte ficou assim. |
| 3 — Desenvolvida | Os três sinais valem, com um ou dois deslizes pequenos: um nome vago, um número solto. Outra pessoa lê e entende. |
| 2 — Em desenvolvimento | Um dos três sinais falta no projeto, ou os deslizes são muitos. Quem lê precisa perguntar. |
| 1 — Não desenvolvida | Faltam dois ou três sinais. Só quem escreveu entende. |

Os três sinais, do texto do critério:

1. **Sem repetição:** a mesma conta, tabela ou regra não aparece em dois lugares.
2. **Sem sequência de `if` por tipo:** ninguém pergunta "é prensa?" para decidir o que fazer.
3. **Nomes que explicam:** a classe, o dado, o método e o número da regra (com `const`).

#### Como dar o nível em um minuto

1. **A classe nova:** leia só os nomes. Dá para entender o que ela mede?
2. **O `Program.cs`:** **Ctrl + F** e `foreach`. Há dois que montam a mesma tabela?
3. **A palavra `Torno`:** **Ctrl + Shift + F**. Ela aparece na própria classe e onde os tornos são criados. Apareceu dentro de um `if`? É o segundo sinal.
4. **A pergunta que separa o 4 do 3:** "a oficina comprou mais um tipo de máquina. Em quantos lugares vocês mexem? E por que isso ficou assim?".

#### O que não conta como deslize

- O `Program.cs` comprido: ele cria os objetos e mostra as tabelas.
- A mesma forma de recusa (`if` com `throw`) em `Prensa`, `Torno` e na classe nova: as regras são diferentes.
- O `if` do `Inspecionar`: é uma regra da medida, e não do tipo.
- O código que veio pronto na `ArquivoDeOrdens`.

O nível é do código **entregue**, e as duas pessoas costumam ter o mesmo. A explicação pode separar: quem explica o porquê chega ao 4.

## 5. Inteligência emocional: a rubrica (CR05)

**BE-CS03 — Demonstrar inteligência emocional** (PC p. 49), capacidade socioemocional da SA2.

| Nível | Descrição observável |
|---|---|
| 4 — Plenamente desenvolvida | Ouve, divide e discorda com respeito **sem ninguém pedir**, e ajuda a outra pessoa a fazer o mesmo: chama quem está calado, propõe um jeito de decidir, reconhece o próprio erro. |
| 3 — Desenvolvida | Ouve até o fim, cumpre a sua parte e dá uma razão quando discorda. Pode precisar de um lembrete. |
| 2 — Em desenvolvimento | Faz com ajuda: divide ou ouve só quando o docente pede. Na divergência, insiste sem dar razão ou desiste calado. |
| 1 — Não desenvolvida | Faz tudo sozinho ou não participa, interrompe ou trata com desrespeito, mesmo depois da conversa. |

**De onde vem o nível:** junte as fontes, nesta ordem de força.

| Fonte | O que ela mostra |
|---|---|
| As fichas das Aulas 7 a 11 | Seis semanas de fatos. **Pesam mais** do que uma tarde |
| A prova de hoje, 0 a 12 min | Quem lê o cartão, quem fala, como escolhem o nome da classe |
| A terceira fala da apresentação | Como contam a divergência: "a gente resolveu" ou "eu deixei para lá" |
| Os commits | Duas pessoas digitando. Um número igual não prova divisão, e um diferente não prova o contrário |
| A autoavaliação e a avaliação por pares | O que o docente não viu. **Nunca decide sozinha** |

**Cuidados:**

- **Ser quieto não é nível 2.** Quem fala pouco e confere cada linha está ouvindo e dividindo.
- **Falar bem não é nível 4.** A apresentação é uma pista, e não uma prova de oratória.
- **O nível é de cada pessoa.** A mesma dupla pode ter 4 e 2.
- **Adequação:** para quem tem dificuldade de interação, combine **antes** o que será observado, com a equipe pedagógica (PEN-07).
- **Relato de desrespeito:** não é assunto de nota. Converse em particular e, se for o caso, siga as regras da escola.
- **Sem fatos anotados,** não invente um nível. Observe a pessoa na E5 e registre depois.

## 6. Dupla incompleta, faltas e ponto de partida

| Situação | Como avaliar |
|---|---|
| A outra pessoa faltou hoje | Quem veio faz as Partes A, B e D, e a C até onde der. O critério usa o que ficou pronto e a explicação. O CR05 usa as fichas |
| Quem faltou | Faz a prova em outra data, com o **outro** cartão. A data segue o Regimento e o calendário (PEN-04) |
| Trio | A terceira pessoa digita a Parte C. As três respondem à Parte D |
| A dupla se desfez durante a SA2 | Cada pessoa apresenta o projeto em que trabalhou. O CR05 olha também como a separação foi tratada |
| Usou o `PontoDePartida_Aula11` | Anote no registro. A explicação decide o CR02 e o CR03 |

## 7. Recuperação

A BE-SA2, seção 18, prevê: "Paralela: na aula 12, recuperação dos critérios em aberto das SAs 1 e 2, com roteiro individual (MSEP p. 157)". O tema da SA2 é o **clube do bairro**. O da SA1 é a **loja de jogos**, já aprovada na Aula 6.

| Critério aberto | O que o aluno faz | O que ele recebe |
|---|---|---|
| **SA1**, CR01 a CR05 | Partes 1 a 5 da loja de jogos | `../../Aula_006/Avaliacao/Recuperacao_SA1_Loja_de_Jogos.pdf` e a pasta `Recuperacao_SA1` |
| SA2, CR01 | Clube, Parte 1: trocar a pergunta do tipo por classes | `Clube_ComIf` |
| SA2, CR02 | Clube, Parte 2: gravar, carregar e tratar o erro | `Clube_Reservas` |
| SA2, CR03 | Clube, Parte 3: completar o diagrama | `Clube_ParaDesenhar` e `Clube_Diagrama_inicio.drawio` |
| SA2, CR04 nos níveis 1 ou 2 | Clube, Parte 4: arrumar um código | `Clube_CodigoSujo` |
| SA2, CR05 nos níveis 1 ou 2 | Clube, Parte 5: um caso, um combinado e uma atividade em dupla observada | Só a folha |

- **A ordem:** primeiro a SA1. As classes dela são a base da herança.
- **O instrumento:** `Roteiro_Individual_de_Recuperacao.md` (e PDF), preenchido pelo docente. Entregue em mãos.
- **O critério é o mesmo;** só o tema muda. O resultado da recuperação substitui o "não atende", com a data anotada.
- **O que não couber hoje** fica escrito no "Combinado". As datas seguem o Regimento e o calendário da escola (PEN-04).
- **O CR05 não se recupera em um dia.** O caso escrito é o começo. O nível novo vem da próxima atividade em dupla, na SA3, com fatos.
- **Solução:** `../Material_do_Docente/Gabaritos/Gabarito_Aula_012.md`, seção 6; a da loja, no Gabarito da Aula 6, seção 9.

## 8. Registro da SA2

Preencha **por pessoa**: **A** (atende), **N** (não atende) ou em branco (ainda não sei) nos três primeiros; o nível (1 a 4) nos dois últimos. Não há dados de alunos neste material.

| Aluno | Dupla | Cartão (X ou Y) | CR01 | CR02 | CR03 | CR04 (nível) | CR05 (nível) | Fato que sustenta o CR05 | Recuperação |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |

**Recuperação feita hoje:**

| Aluno | SA e critério | Parte feita | A explicação, nas palavras dele | Agora atende? | O que ficou combinado |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |

> **Menção ou nota:** a regra de conversão é a do Regimento da unidade (PEN-04, pendente de confirmação). Até lá, o registro fica só nos critérios.

## 9. AT01 — Quantos arquivos mudam? (gameficação)

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT01: prever o que uma novidade muda num projeto com herança. |
| **Como será avaliado** | Em dupla, no papel, em 7 min. |
| **Instrumento** | A tabela da AT01. **Os pontos são só do jogo** (MSEP p. 123). |
| **Evidência esperada** | O nome dos arquivos em cada linha. |
| **Estratégia de feedback** | Imediato, com a demonstração e o `git status --short`. |
| **Recuperação** | A demonstração: é o mesmo gesto da prova. |

Anote só **quantas duplas** acertaram a linha 4. Se forem menos da metade, refaça a pergunta depois da demonstração: "e se chegar uma sereia?".

## 10. AT03 — Dois minutos de oficina (seminário curto)

| Item | Descrição |
|---|---|
| **O que será avaliado** | Evidência do BE-SA2-CR05: como a dupla divide a fala e conta uma divergência. |
| **Como será avaliado** | 2 min por dupla, com três cartões: mostre, prove, conte. |
| **Instrumento** | Ficha de observação (MSEP p. 127), abaixo. **Sem nota para a apresentação.** |
| **Evidência esperada** | As duas pessoas falam. O registro da apresentação é a ficha preenchida. |
| **Estratégia de feedback** | Os colegas anotam um fato bom de três duplas. As folhas voltam para as duplas no fim. |
| **Recuperação** | Não há. Quem não apresentou conta a divergência ao docente, em particular. |

| Dupla | As duas falaram? | Mostrou e provou? | A divergência, em poucas palavras | Como resolveram |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

## 11. Autoavaliação e avaliação por pares (E5)

Instrumento: `../Atividades/Autoavaliacao_SA2.md` (MSEP p. 129). Individual, no papel, 10 min. Não entra no resultado.

- **Só o docente lê.** O que uma pessoa escreveu sobre a outra não é mostrado nem citado.
- **Compare três pontos:** a questão 8 com o CR03; o nível marcado em código limpo com o CR04; as questões 9 a 12 com o que a outra pessoa escreveu nas questões 13 a 15.
- **As duas folhas se contradizem?** É uma conversa a fazer, e não uma conta.
- **Marcou "Sim" na última pergunta?** Procure a pessoa antes de registrar o CR05.

## 12. O que observar nas outras atividades

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- recuperaram um critério hoje e explicaram o que mudou (AT04);
- publicaram o README com o diagrama aparecendo (AT05);
- fizeram o painel com o `PorTecnico` (AT06).
