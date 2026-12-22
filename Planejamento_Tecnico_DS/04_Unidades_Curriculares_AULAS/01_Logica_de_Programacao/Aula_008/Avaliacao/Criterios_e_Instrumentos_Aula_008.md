# Aula 8 — Critérios e instrumentos de avaliação

**LOG-A008 · LOG-SA2 (entrega) · Status de produção: Aguardando validação (v0.1) · Só para o docente**

Fundamentos: situação-problema (MSEP p. 116); funções da avaliação (MSEP p. 125); instrumentos: ficha de observação (MSEP p. 127), prova prática (MSEP p. 128) e autoavaliação (MSEP p. 129); critérios dicotômicos e graduais (MSEP p. 129-133); mediação (MSEP p. 152); menção (MSEP p. 153-157); feedback e recuperação (MSEP p. 157-158); critérios, instrumentos e evidências da SA2 (`../../Situacoes_de_Aprendizagem/LOG-SA2.md`, seções 14 a 16).

> Esta é a aula da **avaliação somativa da SA2**, como prevê o plano de ensino aprovado ("Somativa da SA2 (prova prática) e autoavaliação"). **A conversão dos critérios em menção ou nota depende do Regimento da unidade (PEN-04)**: este material não define nota mínima nem peso.

## 1. Onde cada critério da SA2 é avaliado

| Critério | Tipo | Capacidades | Onde é avaliado | Instrumento | Evidência |
|---|---|---|---|---|---|
| LOG-SA2-CR01 | Dicotômico | LOG-CB02, LOG-CB08 | Prova prática (AT05 ou AT07): execução da bateria | Bateria de casos (seção 2) | O programa executando os 12 casos |
| LOG-SA2-CR02 | Dicotômico | LOG-CB07 | Prova prática: leitura das condições | Lista de verificação (seção 3) | `SA2_AlertaP07\Program.cs` |
| LOG-SA2-CR03 | Dicotômico | LOG-CB04 | O fluxograma da **Aula 7**, ou o terminado hoje | Lista de verificação (seção 3) | `SA2_Fluxograma_P07.drawio` |
| LOG-SA2-CR04 | Dicotômico | LOG-CB13 | O relato da **Aula 7** (item C6), ou o feito hoje | Lista de verificação (seção 3) | Relato do defeito; programa parado no ponto de interrupção |
| LOG-SA2-CR05 | Dicotômico | LOG-CB14 | O repositório | Lista de verificação do repositório (seção 3) | `git log --oneline` |
| LOG-SA2-CR06 | Gradual | LOG-CS02 | Parte C, conversa de hoje e anotações das Aulas 5 a 7 | Ficha de observação com a rubrica (seção 4) | Folha da Parte C; anotações |

**Decisão do docente responsável (22/12/2026):** o fluxograma e o relato do defeito da Aula 7 valem como evidência, sem refazer na prova. Quem não terminou na Aula 7 termina na Parte A.

## 2. A bateria de casos do docente

Digite os valores **com vírgula**, como o aluno. O aluno não recebe esta tabela.

| Caso | Temperatura (°C) | Vibração (mm/s) | Resultado certo | O que o caso testa |
|---|---|---|---|---|
| B1 | 25,0 | 2,0 | `Faixa: NORMAL` | Caso comum |
| B2 | 69,8 | 6,8 | `Faixa: NORMAL` | Logo abaixo dos dois limites da ATENÇÃO |
| B3 | 70,0 | 2,0 | `Faixa: ATENÇÃO` | **Limite 70 °C**; só a temperatura |
| B4 | 40,0 | 7,0 | `Faixa: ATENÇÃO` | **Limite 7 mm/s**; só a vibração |
| B5 | 84,9 | 10,9 | `Faixa: ATENÇÃO` | Logo abaixo dos dois limites do CRÍTICO |
| B6 | 85,0 | 3,0 | `Faixa: CRÍTICO` | **Limite 85 °C**; só a temperatura |
| B7 | 45,0 | 11,0 | `Faixa: CRÍTICO` | **Limite 11 mm/s**; só a vibração |
| B8 | -0,5 | 4,0 | `Leitura inválida: confira o sensor.` | Temperatura abaixo da faixa do sensor |
| B9 | 151,0 | 4,0 | `Leitura inválida: confira o sensor.` | Temperatura acima da faixa |
| B10 | 60,0 | -1,0 | `Leitura inválida: confira o sensor.` | Vibração abaixo da faixa |
| B11 | 40,0 | 50,5 | `Leitura inválida: confira o sensor.` | Vibração acima da faixa |
| B12 | 0,0 | 50,0 | `Faixa: CRÍTICO` | Os extremos do sensor são **válidos** |

### O que cada erro típico faz na bateria

Todas as versões abaixo foram compiladas e executadas em 22/12/2026. Os casos que não aparecem na linha dão o resultado certo.

| Erro no programa | Casos que revelam | O que aparece |
|---|---|---|
| Só o programa da Aula 6 (CRÍTICO ou não) | B1 a B5, B8 a B11 | NÃO CRÍTICO em B1 a B5, B8 e B10; CRÍTICO em B9 e B11 |
| Três faixas, sem a recusa | B8 a B11 | NORMAL em B8 e B10; CRÍTICO em B9 e B11 |
| Recusa no fim, depois da ATENÇÃO | **só B9 e B11** | CRÍTICO |
| Recusa só da temperatura | B10 e B11 | NORMAL em B10; CRÍTICO em B11 |
| Recusa com `<=` e `>=` | **só B12** | Leitura inválida |
| ATENÇÃO antes do CRÍTICO | B6, B7 e B12 | ATENÇÃO |
| `&&` na pergunta do CRÍTICO | B6, B7 e B12 | ATENÇÃO |
| `&&` na pergunta da ATENÇÃO | B3 e B4 | NORMAL |
| `> 85` | só B6 | ATENÇÃO |
| `> 11` | só B7 | ATENÇÃO |
| `> 70` | só B3 | NORMAL |
| `> 7` | só B4 | NORMAL |

- **A ordem trocada e o `&&` no CRÍTICO dão o mesmo resultado na bateria.** Para saber qual é, leia as condições ou digite **90,0 e 12,5**: com a ordem trocada aparece ATENÇÃO; com o `&&`, CRÍTICO.
- **Vários erros aparecem em um caso só.** Por isso, aplique os 12, mesmo que os primeiros estejam certos.

### Conferidor opcional (`Conferir_SA2.ps1`)

O script aplica os 12 casos em poucos segundos e mostra o resultado na tela. Ele trabalha numa **cópia temporária** do projeto: não muda nada no repositório do aluno. Ele não decide o critério: serve para o docente ganhar tempo para a conversa. O uso está no Guia do Docente, seção 5.

## 3. Prova prática (AT05, ou AT07 com roteiro)

| Item | Descrição |
|---|---|
| **O que será avaliado** | LOG-CB02 e LOG-CB08 (classificação certa), LOG-CB07 (operador lógico), LOG-CB04 (fluxograma), LOG-CB13 (depurador), LOG-CB14 (repositório) e LOG-CS02 (pensamento analítico). A LOG-CB09 é observada na Parte B. |
| **Como será avaliado** | Individual, durante 100 min da E4. O aluno consulta o próprio repositório, o caderno, o Material Teórico, os exemplos e os guias; não consulta colegas nem pede o código a um assistente de inteligência artificial. O docente passa em cada computador: aplica a bateria, confere a lista e conversa (cerca de 4 min por aluno). |
| **Instrumento** | Prova prática com bateria de casos e lista de verificação (escala de cotejo: atende / não atende), MSEP p. 128-133. |
| **Evidência esperada** | O repositório com o commit `Versão entregue da SA2`; as folhas das Partes B e C; o relato do defeito. |
| **Estratégia de feedback** | Na hora: para cada "não atende", uma pergunta, sem dar a resposta. O aluno pode corrigir até o fim do tempo da prova, e o docente confere de novo. Coletivo na E5. Individual e escrito na Aula 9. |
| **Recuperação** | Paralela, para quem não atender algum critério: o compressor de ar (seção 6). |

### Lista de verificação

| Critério | Atende quando... | Atende | Não atende |
|---|---|---|---|
| CR01 | Os **12** casos da bateria dão o resultado certo. | | |
| CR02 | As condições do CRÍTICO e da ATENÇÃO usam `\|\|`: um sensor sozinho aciona a faixa (B3, B4, B6 e B7). | | |
| CR03 | O fluxograma tem os losangos da recusa, do CRÍTICO e da ATENÇÃO, com Sim e Não em todas as saídas, na **mesma ordem do código**. | | |
| CR04 | O relato traz a leitura que sai errada, a linha e a causa, e o docente viu o programa parado no ponto de interrupção, com a janela Locais (na Aula 7 ou hoje). | | |
| CR05 | O `git log --oneline` mostra pelo menos 4 commits, e as mensagens descrevem a mudança. | | |

**Casos de dúvida** (proposta da v0.1, para validação):

- **Textos da tela.** Diferença de maiúsculas, acento ou pontuação não faz o CR01 falhar. A **faixa** precisa estar certa.
- **Erro de limite.** Um único caso errado (por exemplo, B6 com `> 85`) já é "não atende" no CR01: o critério pede todos os casos.
- **CR01 e CR02 podem ter resultados diferentes.** Quem trocou a ordem não atende CR01, mas atende CR02 se as condições usam `||`.
- **Condições escritas de outro jeito** (por exemplo, `if` com os testes de NORMAL primeiro, usando `&&`) atendem, se os 12 casos dão certo e o aluno explica.
- **Correção depois da conferência.** Vale a versão que está no último commit, no fim do tempo da prova.
- **Programa certo, mas sem commit.** CR01 e CR02 são conferidos no programa; a falta do commit vira observação e é feita na hora. O CR05 depende só do histórico.
- **Commits a mais, ou as três faixas e a recusa num commit só:** atende CR05 com 4 ou mais commits descritivos.
- **Mensagens como "teste" ou "aaa"** não descrevem a mudança e não contam entre os 4.
- **O relato que aponta a linha 15** (o ponto de interrupção) como defeito não atende CR04: a causa está na linha 11 (Gabarito da Aula 7).

> Código de referência, saídas reais e respostas das Partes B e C: `../Material_do_Docente/Gabaritos/Gabarito_Aula_008.md`, seção 5.

## 4. Pensamento analítico: ficha de observação (CR06)

**LOG-CS02 — Demonstrar pensamento analítico** (PC p. 30). Critério gradual LOG-SA2-CR06: "Pensamento analítico: decompõe a regra em condições e justifica a ordem dos testes (rubrica de 4 níveis)."

**Evidências reunidas:** as anotações das Aulas 5, 6 e 7; a folha da Parte C; a conversa de hoje.

**A conversa** (cerca de 2 min, no computador do aluno, com o programa aberto):

1. "Com 90,0 e 12,5, quais perguntas do seu programa dariam Sim? Qual delas ele responde?"
2. "Se eu trocar de lugar o CRÍTICO e a ATENÇÃO, o que aparece? Por quê?"
3. "A fábrica criou uma faixa nova, PARADA IMEDIATA, a partir de 95 °C. Em que lugar entra a pergunta? Por quê?"

| Nível | Descrição observável |
|---|---|
| 4 — Plenamente desenvolvida | Separa a regra em todas as perguntas e comparações, sem ajuda. Justifica a posição da recusa e do CRÍTICO dizendo qual pergunta dá o primeiro Sim. Usa o mesmo raciocínio na faixa nova (pergunta 3). |
| 3 — Desenvolvida | Separa a regra nas perguntas certas. Justifica o CRÍTICO antes da ATENÇÃO com uma leitura e o resultado errado que apareceria. Precisa de uma pergunta do docente para explicar a recusa ou a faixa nova. |
| 2 — Em desenvolvimento | Diz as perguntas, mas esquece alguma comparação. Repete a ordem certa sem dizer o que aconteceria na ordem trocada ("porque é mais grave", "porque está no caderno"). |
| 1 — Não desenvolvida | Não separa a regra em perguntas nem explica a ordem, mesmo com ajuda. |

Os nomes dos níveis são os da rubrica da SA1. Se a conversa e o texto da Parte C forem diferentes, vale o que o aluno demonstrou melhor, com a anotação do que ele disse.

**Turma com mais de 25 alunos:** 100 min não bastam para 4 min com todos. Faça a conversa primeiro com quem tem poucas anotações das Aulas 5 a 7. Para os outros, use a Parte C escrita e recolha a cópia do repositório para aplicar a bateria depois da aula (Guia do Docente, seção 3, E4).

## 5. Registro da SA2

Preencha com **A** (atende) ou **N** (não atende) nos dicotômicos e com o nível (1 a 4) no CR06. Os nomes são preenchidos na escola; não há dados de alunos neste material.

| Aluno | CR01 | CR02 | CR03 | CR04 | CR05 | CR06 (nível) | Casos da bateria que falharam | AT05 ou AT07 | Precisa de recuperação? |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |

> **Menção ou nota:** a regra de conversão é a do Regimento da unidade (PEN-04, pendente de confirmação). Até lá, o registro fica só nos critérios.

## 6. Recuperação

Conforme a LOG-SA2, seção 18, e o MSEP (p. 157-158):

- **Contínua**, hoje: a correção comentada do teste de mesa em duplas (AT03).
- **Paralela**: nova regra, o compressor de ar, com os mesmos critérios.

| Critério não atendido | O que o aluno faz |
|---|---|
| CR01 ou CR02 | Partes 1 e 2 da recuperação: o programa do compressor |
| CR03 | Parte 3: o fluxograma do compressor |
| CR04 | Parte 4: o defeito da versão antiga do compressor |
| CR05 | Um commit por parte, no mesmo repositório |
| CR06 nos níveis 1 ou 2 | A pergunta da Parte 2 e nova conversa |

- **Material do aluno:** `Recuperacao_SA2_Compressor.md` e a pasta `Recuperacao_SA2/Compressor_VersaoAntiga`. Entregue só a quem precisa.
- **Solução:** `../Material_do_Docente/Gabaritos/Gabarito_Aula_008.md`, seção 8.
- **Quando:** a data e a forma seguem o Regimento da unidade e o calendário da escola (PEN-04). Este material não define data.
- **Registro:** o resultado da recuperação substitui o "não atende" do critério recuperado, com a data anotada.

## 7. Autoavaliação da SA2 (E5)

Instrumento: `../Atividades/Autoavaliacao_SA2.md` (MSEP p. 129). Cada aluno preenche no papel, em 10 min, depois da correção. Não entra no resultado da SA2. O docente compara com o registro e usa as diferenças no feedback individual da Aula 9. Exemplo: o aluno marcou "sei fazer sozinho" na ordem das perguntas, mas B6 e B7 saíram como ATENÇÃO.

## 8. Observação das atividades de ensino (AT01 a AT04)

Formativa, sem registro individual. O docente anota só **quantos**:

- alunos com os 7 casos da AT01 certos;
- equipes com pelo menos 5 das 7 rodadas da AT02;
- duplas com pelo menos 4 das 5 leituras da AT03;
- alunos que, na AT04, ainda **não têm** as três faixas no programa.

Quem não tem as três faixas na AT04 recebe a indicação da AT07 (roteiro) já no começo da prova.
