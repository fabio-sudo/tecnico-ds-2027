# Aula 17 — Critérios e instrumentos de avaliação

**BE-A017 · BE-SA3 (Etapa 3) · Status de produção: Aprovado (v0.1, 27/12/2026)**

Fundamentos:

- pesquisa aplicada (MSEP p. 114-115) e estratégia desafiadora (MSEP p. 137);
- exposição dialogada, atividade prática e trabalho em grupo (MSEP p. 121);
- funções da avaliação: formativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- diagnóstico e mediação na prática docente (MSEP p. 152);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA3 (`../../Situacoes_de_Aprendizagem/BE-SA3.md`, seções 14 a 18).

> A avaliação desta aula é **formativa**, com a **lista de verificação do ambiente**, como está na linha BE-A017 do plano de ensino aprovado. O resultado do BE-SA3-CR02 é registrado hoje e entra na síntese da SA3, na Aula 18. A conversão de critérios em menção ou nota depende do Regimento da unidade (PEN-04).

## 1. Onde cada critério da SA3 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 17) | Quando é registrado |
|---|---|---|---|---|
| BE-SA3-CR01 | Dicotômico | BE-CT04, BE-CT06 | Uso: os seis pedidos da AT04 no Insomnia | Aula 18 (prova prática de HTTP) |
| **BE-SA3-CR02** | Dicotômico | BE-CT05 | **AT06, individual: a lista V1 a V6** | **Hoje** |
| BE-SA3-CR03 | Dicotômico | BE-CT08 | Preparação: o "lado a lado" e o voto provisório (AT01) | Aula 18 |
| BE-SA3-CR04 | Dicotômico | BE-CT08, BE-CS04 | Preparação: a conferência das fontes (AT01) | Aula 18 |
| BE-SA3-CR05 | Gradual | BE-CS04 | Última chance de observar quem ainda não foi visto | Nível na Aula 18 |

## 2. O que é só treino

As AT01 a AT05 são **formativas**. Nada do que acontece nelas entra no BE-SA3-CR02. Uma pessoa pode precisar de ajuda na AT03 e, uma hora depois, fazer a AT06 sozinha: vale a AT06.

| Atividade | O que olhar | Capacidade |
|---|---|---|
| AT01 | Cada dado do "lado a lado" tem uma fonte na ficha | BE-CT08 |
| AT02 | O grupo diz o porquê de cada cartão | BE-CT08 |
| AT03 | O palpite escrito antes da explicação | BE-CT05 |
| AT04 | A previsão escrita antes do teste | BE-CT05, BE-CT08 |
| AT05 | As quatro perguntas respondidas antes de instalar | BE-CT05 |

## 3. A lista de verificação do ambiente (AT06 — BE-SA3-CR02)

É a evidência da aula no plano de ensino: *"Primeiro projeto web executando"*.

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT05 — Preparar o ambiente necessário ao desenvolvimento back-end para a plataforma web (PC p. 48). |
| **Critério** | BE-SA3-CR02: "O ambiente está pronto: o projeto ASP.NET Core é criado, roda e recebe um pacote sem ajuda." |
| **Como será avaliado** | **Individual**, no computador, em 32 min. Pode consultar o caderno, o próprio projeto da AT05, o Material Teórico e o Guia do Visual Studio. Sem colega e sem assistente de IA. |
| **Instrumento** | A lista V1 a V6, igual à do caderno (escala de cotejo, MSEP p. 129-133). O aluno marca primeiro. O docente confere na tela. |
| **Evidência esperada** | O projeto novo rodando, a pasta dele e a folha da AT06, recolhida. |
| **Estratégia de feedback** | Na hora da conferência: um ponto forte e uma pergunta. |
| **Recuperação** | Seção 5. |

| Item | Atende quando... | Peso na decisão |
|---|---|---|
| V1 | A pessoa mostra a versão do .NET pelo Terminal. | Ajuda na conversa |
| **V2** | O projeto ASP.NET Core foi criado do zero, hoje: "**é criado**". | **Decide** |
| **V3** | Ele roda, e o `/` responde depois de atualizar a página: "**roda**". | **Decide** |
| V4 | Dois endereços da pessoa respondem, e um devolve uma lista em JSON. | Ajuda na conversa |
| **V5** | O pacote está no `.csproj`, com a versão, e um endereço usa ele: "**recebe um pacote**". | **Decide** |
| **V6** | Ninguém disse o comando nem mostrou a linha: "**sem ajuda**". | **Decide** |

**BE-SA3-CR02 é "sim" com V2, V3, V5 e V6.** Os quatro repetem, um por um, as palavras do critério. V1 e V4 não estão no critério: mostram o caminho, mas não derrubam ninguém.

### A conferência, em 90 segundos por pessoa

1. "Atualize a página." O `/` responde? (V3)
2. "Me mostre o projeto." Dois cliques no nome: o pacote está lá? (V5) O nome é novo? (V2)
3. "Qual endereço usa o pacote?" Abra. (V5) "E qual devolve a lista?" (V4)
4. "Alguém te disse algum comando?" Compare com o que você anotou. (V6)

**Não deu tempo de ver todos?** V3 e V6 precisam da pessoa. V2, V4 e V5 estão nos arquivos: peça a pasta do projeto, sem `bin` e `obj`, na rede ou no pen drive, e confira depois. Quem ficou sem o V3 mostra no começo da Aula 18.

### O que é ajuda, e o que não é

| Não é ajuda | É ajuda: anote no V6 |
|---|---|
| "Leia a última linha da mensagem em voz alta" | "O comando é `dotnet add package`" |
| "Em que pasta está o Terminal?" | "Apague essa linha e escreva assim" |
| "O que mudou desde a última vez que funcionou?" | Um colega digitou no teclado da pessoa |
| Trocar o computador, liberar a rede, ligar o plano B | O assistente de IA escreveu a linha |

**Ajude sem demora quem precisar.** Ficar 20 minutos parado não ensina. A anotação é só para saber o que refazer.

**Casos de dúvida** (propostas da v0.1, aprovadas em 27/12/2026):

- **O NuGet caiu, e a pessoa usou a pasta `Pacotes`:** V5 atende. O caminho é outro, e o comando também é dela.
- **Copiou o `Program.cs` do próprio projeto da AT05 e adaptou:** V2 atende se o projeto é novo e os endereços são outros. É assim que se trabalha.
- **Copiou a pasta inteira da AT05 e trocou o nome:** V2 "ainda não". O critério fala em **criar**.
- **O pacote é outro, escolhido pela pessoa:** V5 atende se ela souber responder às quatro perguntas.
- **O projeto roda com HTTPS:** V3 atende.
- **Usou a adequação combinada** (alguém digita o que a pessoa dita): V6 atende. Quem decidiu foi ela.
- **A pessoa diz que teve ajuda, e você não viu:** agradeça a honestidade e combine a recuperação. É rápida.

## 4. A pesquisa de casa (AT01 — BE-NP2a)

A BE-NP2a tem 5 h e desenvolve BE-CT08 (PC p. 48) e BE-CS04 (PC p. 49). A lista é a do roteiro, entregue na Aula 14. O colega confere primeiro; o docente passa nas mesas.

| Item | A ficha... | Se falta |
|---|---|---|
| N1 | são três: ASP.NET Core e mais dois *frameworks* da lista | Fazer a que falta **antes** da Aula 18 |
| N2 | usa os mesmos critérios nas três: os quatro do caso e pelo menos um da dupla | Completar hoje, na AT01 |
| N3 | tem o endereço e o dia de cada dado | "De que página veio?" Abrir e anotar |
| N4 | veio de páginas oficiais; o que não achou está como "não informado" | "Quem **faz** esse *framework* diz isso onde?" |
| N5 | tem texto da pessoa, com números e datas iguais aos da página | "Leia e me conte sem olhar. Agora escreva isso." |
| N6 | explica o que é um *framework* e a diferença para biblioteca | Volta na AT05: "quem chama quem?" |

**Não há nota para a BE-NP2a neste material.** O registro das horas não presenciais está pendente (PEN-09). Quem não tem computador ou internet em casa precisa de um horário no laboratório ou na biblioteca: conversa **em particular**.

**A recomendação não é avaliada hoje.** O voto é provisório. Não diga qual é o melhor.

## 5. Recuperação do BE-SA3-CR02

Quem ficou com "ainda não" refaz **só o verbo que faltou**, com outro tema, como orienta a MSEP (p. 157). O exemplo foi testado em 27/12/2026.

| O que faltou | O que refazer | Tempo |
|---|---|---|
| Cria (V2) | Um projeto novo, `MinhaLojaDeJogos`, sem consultar o colega | 5 min |
| Roda (V3) | Ligar, atualizar a página, desligar, mudar a frase e ligar de novo | 5 min |
| Instala (V5) | O pacote no projeto novo, com um endereço que usa ele | 8 min |
| Sem ajuda (V6) | Os três, com você ao lado, **em silêncio** | 15 min |

Os endereços da `MinhaLojaDeJogos`:

| O endereço | A linha | O que volta |
|---|---|---|
| `/` | `() => "Bem-vindo à loja."` | O texto |
| `/jogos` | `() => jogos`, uma lista de três textos | A lista em JSON |
| `/estoque` | `() => $"Restam {4.ToWords()} cópias."` | `Restam quatro cópias.` |

**Quando?** O material não define data nem prazo (PEN-04). Combine para **antes da Aula 19**: é ali que o projeto da API da oficina começa, e quem não cria um projeto fica parado.

## 6. Autonomia: ficha de observação (BE-CS04)

**BE-CS04 — Demonstrar autonomia** (PC p. 49). O nível do BE-SA3-CR05 é dado na Aula 18, com os fatos anotados desde a Aula 13. Hoje o docente só **anota o que viu ou ouviu**, sem nível e sem adjetivo.

**Comece por quem não tem nenhum fato anotado.** É a última aula antes do nível.

| O que observar | Onde | Pessoa | Fato anotado |
|---|---|---|---|
| Abriu a página da ficha para conferir o dado | AT01 | | |
| Escreveu a previsão antes de testar | AT04 | | |
| Conferiu o nome do pacote, letra por letra, antes do Enter | AT05 | | |
| Leu a mensagem de erro inteira e achou a linha | AT05 e AT06 | | |
| Procurou no caderno ou no material antes de chamar | AT06 | | |
| Chamou o docente contando o que já tentou | O dia todo | | |

**Como anotar:** "deu 404, viu que a linha estava depois do `Run` e subiu" ajuda. "É independente" não ajuda.

**V6 e a autonomia são coisas diferentes.** Quem recebeu ajuda pode ter mostrado muita autonomia: leu, tentou três caminhos e só depois chamou. Anote.

## 7. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | V1 | V2 | V3 | V4 | V5 | V6 | BE-SA3-CR02 (sim / ainda não) | Que ajuda | Fato anotado (BE-CS04) |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |

| Aluno | BE-NP2a: itens que faltam (N1 a N6) | O que foi combinado | Usou a AT08? | Fez a AT07? |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

**Um terço ou mais da turma com "ainda não" no BE-SA3-CR02?** O problema é da aula, e não das pessoas. A Aula 19 começa com a turma criando o projeto **junto**, como na AT03.

## 8. Autoavaliação: o semáforo (E7)

Instrumento: a página "Fechamento" do caderno (MSEP p. 129). Quatro frases, 3 min, **individual**, sem nota. O docente conta os vermelhos e começa a Aula 18 pela frase que mais teve:

| Frase com mais vermelhos | A pergunta de 2 minutos na Aula 18 | O que se espera ouvir |
|---|---|---|
| 1. Criar e ligar | "Mudei a frase, e o navegador mostra a antiga. O que faltou?" | Fechar a janela preta e ligar de novo |
| 2. Endereço com lista | "`() => elenco` ou `() => "elenco"`?" | Sem aspas: com aspas, sai a palavra |
| 3. Pacote | "Onde o projeto anota o que você instalou?" | No `.csproj` |
| 4. Biblioteca e *framework* | "Quem chama o seu `MapGet`: você ou ele?" | Ele, quando chega um pedido |

A linha "hoje eu travei e resolvi com..." ajuda a ficha da autonomia. **Não é prova de nada:** é o começo de uma conversa.

## 9. Exemplos de devolutiva

| Situação | Ponto forte | Ajuste |
|---|---|---|
| V1 a V6 com "sim" | "Você começou um projeto sozinho. É assim que a API da oficina vai nascer." | "O que você conferiria antes de começar em outro computador?" |
| Instalou o pacote na pasta errada e descobriu sozinho | "Você leu a mensagem e achou a pasta." | "Como saber, antes do comando, que a pasta é a certa?" |
| O pacote está no `.csproj`, e ninguém usa | "A instalação está certa." | "Qual dos seus endereços ficaria melhor com ele?" |
| Os endereços estão depois do `app.Run()` | "As linhas estão bem escritas." | "Quem roda primeiro: o `Run` ou elas?" |
| Precisou que o docente dissesse o comando | "O resto do projeto é seu, e funciona." | "Onde, no caderno, estava esse comando? Vamos marcar a página." |
| "Django, porque é o mais famoso" | "Você já tem um voto." | "Que linha do quadro mostra isso para a **Horizonte**?" |
