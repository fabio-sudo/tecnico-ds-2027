# Aula 7 — Critérios e instrumentos de avaliação

**LOG-A007 · LOG-SA2 (etapas 4 a 6) · Status de produção: Aguardando validação (v0.1, 22/12/2026)**

Fundamentos:

- funções da avaliação (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- mediação (MSEP p. 152);
- feedback e recuperação (MSEP p. 157-158);
- critérios, instrumentos, evidências e recuperação da SA2 (`../../Situacoes_de_Aprendizagem/LOG-SA2.md`, seções 14 a 16 e 18).

> Esta aula tem avaliação **formativa**. O plano de ensino aprovado traz, na linha LOG-A007, a evidência "Teste de mesa e relato do defeito" e a avaliação "Formativa". Nenhum critério da SA2 recebe registro de "atende" ou "não atende" hoje. O resultado da SA2 é registrado na Aula 8. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA2 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 7) | Avaliação |
|---|---|---|---|---|
| LOG-SA2-CR01 | Dicotômico | LOG-CB02, LOG-CB08 | AT05, Partes A e B: as três faixas nos valores-limite 70 °C, 85 °C, 7 mm/s e 11 mm/s (T1 a T7) | Aula 8 (bateria de casos do docente) |
| LOG-SA2-CR02 | Dicotômico | LOG-CB07 | AT05, Parte A: o `\|\|` nas faixas e na recusa | Aula 8 |
| LOG-SA2-CR03 | Dicotômico | LOG-CB04 | AT05, Parte C: o fluxograma com os três losangos na ordem do código | Aula 8 |
| LOG-SA2-CR04 | Dicotômico | LOG-CB13 | AT05, Parte D: o ponto de interrupção, a janela Locais e o relato do defeito (linha, causa, correção) | Aula 8, com o relato de hoje e a observação do item C6 |
| LOG-SA2-CR05 | Dicotômico | LOG-CB14 | AT05: o repositório chega a 8 commits | Aula 8: "pelo menos quatro commits cujas mensagens descrevem a mudança feita" |
| LOG-SA2-CR06 | Gradual | LOG-CS02 | AT03, AT04 e AT05: terceira observação, sem nível | Aula 8 (rubrica de 4 níveis) |

**O que fica pronto hoje.** Ao final da Aula 7, as etapas 4, 5 e 6 da SA2 estão feitas (LOG-SA2, seção 13). Na Aula 8, o docente aplica a bateria de casos de teste (LOG-SA2, seção 12) ao programa de cada aluno e faz o registro de CR01 a CR06. Por isso, hoje se confere o que cada aluno **já tem** de cada critério, para que ele complete o que falta antes da entrega.

**O que é recolhido.** No fim da E7, o docente recolhe a folha da Parte B (teste de mesa) e o relato do defeito (Parte D). As duas são evidências da SA2 (LOG-SA2, seção 16: "Tabela do teste de mesa" e "Registro do defeito (linha, causa, correção)"). Elas voltam ao aluno na Aula 8. Proposta da v0.1, para validação.

## 2. Lista C1 a C7 da AT05 (formativa)

| Item | Descrição |
|---|---|
| **O que será avaliado** | A preparação de LOG-SA2-CR01 (LOG-CB08, LOG-CB09), CR02 (LOG-CB07), CR03 (LOG-CB04), CR04 (LOG-CB13) e CR05 (LOG-CB14), e a tabela do teste de mesa (LOG-CB09). |
| **Como será avaliado** | Durante a E6, quando o aluno chama, o docente confere no computador do aluno (cerca de 2 min por aluno). Na E7, a correção coletiva da Parte B e a conferência do `git log --oneline` de quem ainda não foi visto. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133, sem registro de resultado na SA2. |
| **Evidência esperada** | A folha da Parte B; o relato da Parte D; o programa executando T2, T7, T8 e T9; o programa antigo parado no ponto de interrupção, com a janela Locais; o `SA2_Fluxograma_P07.drawio` aberto; as saídas do `git log --oneline` e do `git status`. |
| **Estratégia de feedback** | Na hora, uma pergunta por item que falta, sem dar a resposta. Exemplos: "Com 72,0 e 11,0, qual é a primeira pergunta que dá Sim?"; "Qual variável da janela Locais não combina com a regra?". Coletivo na E7. |
| **Recuperação** | A AT07 (roteiro com telas) para quem travou. A correção comentada do teste de mesa em duplas (LOG-SA2, seção 18) no início da Aula 8, para quem tiver menos de 8 linhas certas na Parte B. |

**Procedimento de conferência.** No computador do aluno:

1. **Folha da Parte B.** Confira se a coluna "Faixa à mão" está preenchida **e** se a coluna "Faixa na execução" foi feita depois (pergunte ao aluno). Confira os `—` depois do primeiro Sim (C4).
2. **Visual Studio**, projeto `SA2_AlertaP07`. Execute, digitando com vírgula (C1 e C2):
    - T2 (70,0 e 3,0): `Faixa: ATENÇÃO`;
    - T7 (72,0 e 11,0): `Faixa: CRÍTICO`;
    - T8 (-300 e 4,0): `Leitura inválida: confira o sensor.`;
    - T9 (150,0 e 50,0): `Faixa: CRÍTICO`.
3. **Código.** Leia o `Program.cs`: a recusa é a primeira pergunta; as faixas usam `||` e `>=` (C2 e C3).
4. **Versão antiga.** Peça ao aluno que mostre o programa parado na linha 15 com T7, a janela Locais e o relato preenchido (C6).
5. **draw.io.** Abra `SA2_Fluxograma_P07.drawio`. Confira os três losangos e as setas (C5).
6. **Terminal**, na pasta da solução:
    - `git log --oneline`: conte 8 commits e leia as 3 mensagens novas (C5 e C7);
    - `git status`: deve mostrar `working tree clean` (C7). A pasta da versão antiga **não** deve aparecer.

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| C1 | O programa dá a faixa certa em T1 a T7, inclusive nos limites 70,0 °C (T2), 85,0 °C (T4), 7,0 mm/s (T5) e 11,0 mm/s (T7). | | |
| C2 | A recusa é a **primeira** pergunta: T8 e T10 dão `Leitura inválida`, e T9 (150,0 e 50,0, os limites do sensor) dá CRÍTICO. | | |
| C3 | As condições do CRÍTICO e da ATENÇÃO usam `\|\|` e `>=`; a do CRÍTICO vem antes da ATENÇÃO. | | |
| C4 | A tabela da Parte B tem as 10 linhas; a faixa à mão foi escrita antes da execução; as perguntas que não são feitas estão com `—`; a coluna "Confere?" está preenchida. | | |
| C5 | O fluxograma tem os três losangos (recusa, CRÍTICO, ATENÇÃO) na ordem do código, cada um na seta Não do anterior, com Sim e Não rotulados; ele entrou num commit próprio. | | |
| C6 | O relato traz a leitura (T7), a linha do defeito (11), a causa (`>` em vez de `>=`: 11,0 não é "maior que 11") e a correção; o aluno mostrou o ponto de interrupção e a janela Locais. | | |
| C7 | O `git log --oneline` mostra 8 commits com mensagens que descrevem a mudança, e o `git status` mostra `working tree clean`. | | |

**Casos de dúvida** (proposta da v0.1, para validação):

- **Mensagens de commit diferentes das sugeridas** atendem C7 se descrevem a mudança. Mesmo critério das Aulas 5 e 6.
- **As três faixas e a recusa num commit só:** C7 "ainda não" (7 commits). O histórico ainda cumpre o CR05 na Aula 8. Mas a SA2 pede "um commit por etapa" (LOG-SA2, seção 10). Converse com o aluno e não desfaça o commit.
- **Recusa com `<=` e `>=`** (`temperatura <= 0 || temperatura >= 150`): C2 "ainda não". T9 (150,0 e 50,0) dá `Leitura inválida` (teste real). Pergunte: "150 °C o sensor mede?". Não aponte a linha.
- **Recusa no fim** (antes do `else`): C2 "ainda não". 500 °C dá CRÍTICO (teste real), mas T8 (-300) ainda dá inválida, e isso esconde o erro. Peça ao aluno que execute 500 e 4,0.
- **ATENÇÃO antes do CRÍTICO:** C3 "ainda não". T4 e T7 dão ATENÇÃO (teste real com a leitura 8: 90,0 e 12,5 deu `Faixa: ATENÇÃO`). É "o erro mais comum" (LOG-SA2, seção 17).
- **Tabela da Parte B preenchida depois de executar** (as duas colunas iguais, sem nenhum erro, escritas juntas): C4 "ainda não" para a coluna à mão. Peça ao aluno que faça T6 e T10 à mão na sua frente.
- **O aluno corrigiu a versão antiga e fez commit dela no repositório da SA1:** C7 "ainda não" (o histórico tem uma pasta que não é do trabalho). Faça a correção **com** o aluno, com `git log` e `git show --stat` para ver o que entrou. Não use comandos que apagam commits: na Aula 8, o docente decide com o aluno o que fazer.
- **O relato aponta a linha 15** (o `if`) como o defeito: C6 "ainda não". Pergunte: "Na janela Locais, qual variável deveria ser `true`? Em que linha ela recebe o valor?".
- **Programa certo, mas o aluno digitou `72.0` com ponto:** não conta contra C1; o erro foi de digitação (Material Teórico da Aula 6, seção 10). Mostre a diferença executando com vírgula.

## 3. AT01 — O jogo "qual caminho?" (gameficação)

A AT01 usa a gameficação: jogos com regras e pontuação, com objetivos definidos a partir das capacidades a desenvolver (MSEP p. 123).

| Item | Descrição |
|---|---|
| **O que será avaliado** | LOG-CB08: dizer qual caminho uma decisão encadeada executa, inclusive nos valores-limite e com as perguntas na ordem trocada. |
| **Como será avaliado** | Em equipe, por rodadas. A cada rodada, o docente pede a uma equipe que diga, em ordem, quais perguntas o programa fez. |
| **Instrumento** | O placar do quadro e a tabela de respostas da equipe (caderno, AT01). O placar é **só do jogo**: não vira nota nem menção. |
| **Evidência esperada** | Os dedos levantados em cada rodada; as respostas e as explicações da equipe. |
| **Estratégia de feedback** | Imediato, depois de cada rodada: o docente mostra o caminho do programa, pergunta por pergunta (a resposta está nas notas do slide). |
| **Recuperação** | Contínua: as rodadas com mais erros são retomadas na AT02, quando o aluno escreve o `else if` e testa os valores-limite. |

O docente anota só **quais rodadas** tiveram mais equipes erradas. Rodadas 6 e 8 (os limites 20 e 6 da bateria) e 9 e 10 (a ordem trocada) indicam o que retomar na E3.

## 4. Pensamento analítico (LOG-CS02): terceira observação

**LOG-CS02 — Demonstrar pensamento analítico** (PC p. 30). Critério gradual LOG-SA2-CR06: "Pensamento analítico: decompõe a regra em condições e justifica a ordem dos testes (rubrica de 4 níveis)."

Como nas Aulas 5 e 6, o docente só **anota o que observa**, sem atribuir nível. O nível é atribuído na Aula 8 (decisão aprovada com a Aula 5, em 22/12/2026). Hoje aparece, pela primeira vez, a **ordem dos testes** entre CRÍTICO e ATENÇÃO.

| O que observar | Onde | Anotação (aluno ou dupla) |
|---|---|---|
| Justifica a ordem dos testes (recusa, CRÍTICO, ATENÇÃO) com uma leitura | AT05, Parte B, pergunta | |
| Usa o teste de mesa para explicar um resultado, linha por linha, sem tentar ao acaso | AT03 e AT05, Parte B | |
| Compara a janela Locais com a regra para achar a variável errada, antes de mudar o código | AT04 (dupla) e AT05, Parte D | |

## 5. Autoavaliação: o semáforo da aula (E7)

Instrumento: a página "Semáforo da aula" do caderno de atividades (MSEP p. 129).

- Cada aluno marca, em 3 min, verde, amarelo ou vermelho para cinco frases.
- O semáforo não entra no resultado da SA2.
- O docente recolhe e conta os vermelhos de cada frase. A Aula 8 começa pela frase com mais vermelhos.

## 6. Devolutiva da Aula 6 (E1)

Na Aula 6, foram combinados três retornos para o início da Aula 7 (Critérios da Aula 6, seções 2 e 5):

- **Semáforo da Aula 6:**
    - o docente começa pela frase com mais vermelhos;
    - se ela for a frase 2 (`&&` ou `||`), ele mostra de novo a tabela-verdade da P-07 (1 min).
- **Repositórios da SA2:**
    - o docente confere a lista S1 a S6 de quem faltou ou não terminou a AT05 da Aula 6;
    - quem estiver sem os 5 commits faz a AT07 da Aula 6 no começo da E6, antes da Parte A da AT05 de hoje (com a ajuda de um colega que já terminou a AT04).
- **O que ficou faltando no programa:**
    - o docente executa no projetor o programa da Aula 6 com a leitura 6 (60,0 e 7,0) e com -300: as duas dão NÃO CRÍTICO;
    - essas duas leituras abrem a aula: a primeira pede a faixa ATENÇÃO (o `else if`), a segunda pede a recusa.

## 7. Observação das atividades de ensino (AT02, AT03, AT04, AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- chegaram ao passo 3 da AT02 com os 8 casos certos;
- fizeram o teste de mesa da AT03 com o caminho certo (linhas 5, 6, 7, 9, 11 e 22);
- pararam o programa no ponto de interrupção e preencheram a tabela da seta amarela da AT04;
- fizeram a AT06.

Se menos da metade da turma fizer a AT03 com o caminho certo, o docente faz o teste de mesa no quadro no início da E5, antes do depurador: o depurador da AT04 confere a mesma tabela.

## 8. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | AT05: C1 a C7 (quantos "sim") | Repositório com 8 commits? | Recolhidos: Parte B e relato? | Usou a AT07? | Anotação LOG-CS02 |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |
