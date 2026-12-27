# Guia do docente — tutorial para aplicar a Aula 15 (BE-A015) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_015.md`;
> - critérios, fichas e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_015.md`;
> - guia do Visual Studio, o mesmo de Lógica: seção 10;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (55 slides).
>
> **Sobre as telas.** São capturas reais, feitas em 27/12/2026 com o Insomnia 13.5.0, **sem conta**, no tema claro, e com o Microsoft Edge. O Insomnia só existe em inglês e se atualiza sozinho: um botão pode mudar de lugar. As linhas da janela do portal aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

**Uma frase para repetir o dia todo:** "**o primeiro número do código diz de quem é a vez**".

**Hoje ninguém digita C\#** (só a AT07, para quem terminar antes). O portal vem pronto. A turma provoca respostas e lê o que volta.

**Ninguém decora código.** A aula tem muitos itens da ementa. A turma aprende uma regra e monta um **quadro de consulta**, que cresce a cada atividade:

| Depois da... | A pessoa preenche | O que ela sabe fazer |
|---|---|---|
| AT02, o jogo | Parte 1: as cinco famílias | Dizer de quem é a vez, com qualquer código |
| AT03, no Insomnia | Parte 2: onze códigos que ela provocou | Dizer o que fazer em cada caso |
| AT04, as etiquetas | Parte 3: seis cabeçalhos | Dizer para que serve cada etiqueta |
| AT05, os arquivos | Parte 4: cinco tipos de mídia | Dizer por que um arquivo aparece estranho |
| **AT06** | **Termina e usa**, sozinha | Resolver um código que não está no quadro |
| A final do jogo | Consulta o quadro | Decidir em 30 segundos |

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-6 | Dúvida da Aula 14; **Atividade 1** — De quem é a vez? | Uma resposta diz quem precisa agir | Papel | Uma pessoa e uma ação por frase |
| E2 | 30 | 7-12 | **Atividade 2** — Jogo dos códigos, primeiro tempo | As cinco famílias | Kit de cartas | Descobrir a regra pela conversa |
| E3 | 50 | 13-22 | Demonstração; **Atividade 3** — Provocar cada família | Ler o código e o corpo; erro 4 × erro 5 | **Insomnia**; F12 do navegador | O palpite **antes** do envio |
| — | 15 | 23 | Intervalo | — | — | — |
| E4 | 45 | 24-30 | Demonstração; **Atividade 4** — Mude uma etiqueta | Cabeçalhos; Accept × Content-Type | **Insomnia** | Mudar **uma** etiqueta por vez |
| E5 | 35 | 31-36 | Demonstração; **Atividade 5** — Que tipo é este arquivo? | Tipos de mídia | F12 do navegador | Seis tipos e a explicação do escudo |
| E6 | 15 | 37-38 | **Atividade 6** — Meu quadro de consulta | Resumir e usar a regra | Papel | O 422 resolvido sem procurar |
| E7 | 20 | 39-50 | **Atividade 2**, a final | Aplicar tudo, em situações do dia a dia | O quadro | Família, quem age e o que faz |
| E8 | 15 | 51-55 | Relatar um erro; a pesquisa em casa; fechamento | Dizer "mandei isto e voltou aquilo" | Papel | Semáforo e "como eu resolvi quando travei" |

Soma: 15 + 30 + 50 + 45 + 35 + 15 + 20 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

---

## 2. O assunto em uma página, para entrar em aula com segurança

**As cinco famílias.**

<img src="../img/cinco_familias.png" alt="As cinco famílias: 1 continua, 2 deu certo, 3 está em outro lugar, 4 o pedido tem um problema, 5 o servidor tem um problema" width="480">

A regra é da própria norma do HTTP (RFC 9110, seção 15): o primeiro algarismo define a classe, e um programa que não conhece um código deve tratá-lo como o "x00" daquela classe. É por isso que a regra funciona com códigos novos.

**Os três pares que mais confundem:**

| O par | A diferença, em uma frase |
|---|---|
| **401 e 403** | No 401, o servidor não sabe quem é você. No 403, ele sabe, e você não pode |
| **4XX e 5XX** | No 4, mude o pedido. No 5, mandar outro pedido não resolve: o conserto é do lado de lá |
| **Accept e Content-Type** | Accept é o que eu **quero receber**. Content-Type é o que **está dentro** deste pacote |

**"Erro do cliente" não é "erro da pessoa".** Cliente é o programa que pediu. Um link quebrado num site dá 404 para quem clicou, e a culpa é de quem escreveu o link.

**O 500 do portal é de propósito.** Pedir a média de gols de um time sem jogadores divide por zero. A resposta diz só "o servidor teve um problema". A janela preta mostra o erro, o arquivo e a linha. **São dois recados para duas pessoas**: é a ideia de segurança do dia.

**As perguntas que costumam aparecer, e até onde ir hoje:**

| Se perguntarem... | Responda em uma frase | Quando volta |
|---|---|---|
| "Tem que decorar?" | "Não. Quem programa consulta. Você precisa da regra e do seu quadro." | — |
| "Quem escolhe o código?" | "Quem programa o servidor. Existem sistemas que respondem 200 com um erro escrito dentro: é um mau costume." | Aula 20 em diante |
| "O formulário de um site faz isso?" | "Faz: ele manda um `POST`, e o navegador escreve o Content-Type." | — |
| "Por que o Edge diz *Mozilla*?" | "Costume antigo: cada navegador copiou a etiqueta dos anteriores, para não ser barrado." | — |
| "Dá para mentir no `User-Agent`?" | "Dá. É só um texto. Por isso ele não serve para proteger nada." | Aulas 48 e 49 |
| "Como o servidor sabe quem é o dono do crachá?" | "Aqui, é um texto fixo no código, de mentira. O jeito certo vem depois." | Aulas 48 e 49 |
| "O que é cookie?" | "Outra etiqueta. O navegador guarda e devolve em cada pedido." | — |
| "E o XML que aparece na lista do Insomnia?" | "É outro formato para os mesmos dados. É a próxima aula." | Aula 16 |

---

## 3. Antes da aula

### Alguns dias antes

- [ ] Olhar o registro da Aula 14 (Critérios da Aula 14, seções 2, 3, 6 e 7) e decidir:

| O que olhar | O que muda na E1 |
|---|---|
| Semáforo: a frase com mais vermelhos | É a pergunta de 2 minutos. O slide 3 tem as quatro: use **só uma** |
| AT06 da Aula 14: a coluna em que mais gente parou | Um terço ou mais? Troque o slide 3 por um pedido novo da seção 3 daqueles Critérios (5 min) e pule os itens 2 e 3 da AT01 |
| `Pedidos.http` das duplas | Escreva **um comentário curto por arquivo** e entregue com o caderno. Quem ficou sem enviar (item C5) faz o `git push` enquanto o Insomnia abre |

- [ ] A troca de arquivos entre duplas da Aula 14 ficou para hoje? Ela cabe no começo da E3, no lugar de 5 minutos da conferência.

### Um dia antes, num computador do laboratório (PEN-05)

**1. O Insomnia abre sem conta?** É a conferência mais importante.

- [ ] Abrir o Insomnia e seguir o passo 1 da seção 4. Se ele abrir direto numa área com o nome de alguém, há uma **conta conectada**: peça à TI para preparar as máquinas sem conta.
- [ ] Não está instalado? Peça à TI. O site oficial é `insomnia.rest`. Não foi possível? **Use o plano B** (seção 7): a aula inteira cabe no **Postman**, da Aula 14, ou no arquivo de pedidos.
- [ ] A tela de entrada diz que usar o programa é **aceitar os termos de uso e a política de privacidade** da Kong, a empresa que faz o Insomnia. Leia antes e veja com a escola se isso precisa de algum cuidado com a turma.

**2. O portal liga?**

- [ ] Copiar `Codigo_Fonte/AT03_PortalDoCampeonato` para `BE\Aula15`, abrir o `.csproj` e executar com **Ctrl + F5**. A janela preta mostra `Endereço: http://localhost:5080`, e o portal abre no navegador.
- [ ] Apareceu "Já existe um servidor ligado neste endereço"? É a API da Aula 14, que usa a mesma porta. Feche a outra janela preta.

**3. O navegador mostra o que precisa?**

- [ ] Abrir o F12, na aba **Rede**, e só depois `localhost:5080/ranking`: aparece uma linha com **301** e outra com **200**.
- [ ] Abrir `localhost:5080/ao-vivo`: aparece a linha `canal`, com **101**, e um lance novo a cada três segundos.
- [ ] Abrir os seis arquivos de `localhost:5080/arquivos`. O vídeo toca **sem som**: é assim mesmo.
- [ ] Ensaiar as três demonstrações com o relógio (10, 8 e 7 min).

### Para imprimir

| O que | Quantos | Observação |
|---|---|---|
| Caderno, páginas 1 e 2 | 1 por aluno | A página 2 tem os endereços do portal |
| Caderno, página 3 | 1 por aluno | AT01 |
| Caderno, páginas 4 e 5 | 1 por grupo | AT02: o primeiro tempo e o placar da final |
| Caderno, páginas 6 a 14 | 1 por dupla | AT03, AT04 e AT05 |
| Caderno, página 15 | 1 por aluno | AT06: você recolhe |
| Caderno, página 16 | Algumas | AT07, para quem terminar antes |
| Caderno, página 17 | Algumas | AT08, apoio: entregue **junto** com as páginas 6 e 7, que têm as telas |
| Caderno, página 18 | 1 por aluno | Fechamento: você recolhe |
| `Quadro_de_Consulta_AT06.pdf` | **1 por aluno** | De preferência em papel mais grosso: ele vai durar o semestre |
| `Kit_do_Jogo_dos_Codigos_AT02.pdf` | 1 por grupo, 3 folhas | As cartas podem ser reaproveitadas. As placas são escritas |
| Critérios, seções 2 a 6 | 1, para você | Lista, ficha da autonomia e registro |

<img src="img/kit_cartas.png" alt="Uma folha de cartas do jogo: a situação, o que o servidor responde e o código no canto" width="280">

- [ ] Preparar para a turma um `.zip` com `AT03_PortalDoCampeonato`. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas** estão só lá. Entregue o `Apresentacao.pdf` **depois da aula**.

### No dia, antes de os alunos chegarem (10 min)

- [ ] Ligar o portal no computador do projetor. Abrir o Insomnia e o navegador. Letra grande: **Ctrl** e a roda do mouse, no navegador e na janela preta; **Ctrl** e **+**, no Insomnia.
- [ ] Deixar o Insomnia no tema claro, que aparece melhor no projetor: engrenagem (*Preferences*), **Themes**, **One Light**.
- [ ] Escrever no quadro **"o primeiro número diz de quem é a vez"**. Cubra com uma folha: a frase só aparece no fim da E2.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial, fazer as AT03 a AT05 e ensaiar | 1 h 45 | 30 min |
| Conferir o laboratório (Insomnia, portal, F12) | 20 min | 10 min |
| Ler os arquivos de pedidos da Aula 14 e comentar | cerca de 2 min por dupla | o mesmo |
| Imprimir e recortar as cartas | 30 min | 10 min |
| Depois da aula: a AT06 e o registro | cerca de 2 min por aluno | o mesmo |

---

## 4. As ferramentas, passo a passo

Faça estes dez passos uma vez antes da aula. São os das AT03, AT04 e AT05. Ligue o portal primeiro.

### No Insomnia

**1. Entrar sem conta.** Na primeira tela, *Continue* (1). Na segunda, ignore os botões de conta. Embaixo, clique em *Use local Scratch Pad* (2). Se aparecer um balão, *Got It*. Se aparecer um convite, *Not right now*.

<img src="../Atividades/img/tela_01_sem_conta.png" alt="As duas telas de abertura do Insomnia: 1, Continue; 2, Use local Scratch Pad" width="460">

O *Scratch Pad* guarda os pedidos **só neste computador**. No laboratório, a próxima turma pode ver o que ficou lá: por isso o crachá da aula é de mentira.

**2. Um pedido novo.** **+ Create** (1), *HTTP Request* (2).

<img src="../Atividades/img/tela_02_criar.png" alt="O botão Create aberto, com a opção HTTP Request" width="360">

**3. Enviar e ler.** À **esquerda** fica o que vai; à **direita**, o que voltou. Método (1), endereço (2), **Send** (3). Voltam o código (4), o corpo (5) e as etiquetas (6).

<img src="../Atividades/img/tela_03_pedido_e_resposta.png" alt="O Insomnia com seis marcas: método, endereço, Send, código, corpo e aba Headers da resposta" width="560">

- **A cor também conta:** verde para 2, amarelo para 4, vermelho para 5. Peça sempre o **número**: quem não distingue as cores também precisa saber.
- **A lista da esquerda ocupa muito espaço?** O botão no canto de baixo, à esquerda, esconde.

**4. Um pedido com corpo.** Aba **Body** (1), clique em *No Body* (2), escolha **JSON** (3). O Insomnia escreve o `Content-Type` sozinho e fecha a chave e as aspas. Quem digita a `}` por hábito fica com duas.

<img src="../Atividades/img/tela_05_corpo.png" alt="A aba Body aberta com a lista de formatos e JSON marcado" width="340">

**5. O pedido 2, sem o nome.** O 400 vem com a explicação:

<img src="img/tela_18_sem_nome_400.png" alt="POST sem o nome: 400 Bad Request e, no corpo, Falta o nome. Sem nome, não há ficha." width="520">

**6. O pedido 8, a média do Amarelo.** O 500 não conta a causa. A janela preta conta:

<img src="img/tela_03_media_500.png" alt="GET na média do Amarelo: 500 e a mensagem de que o servidor teve um problema" width="520">

```text
 14 13:42:23  GET /api/media?time=Amarelo         500     ERRO NOSSO: DivideByZeroException em Cadastro.cs, linha 69
```

**7. O 301 no Insomnia.** Ele segue o caminho sozinho e mostra só o 200 final. Para ver o 301, aba **Console**, à direita. Na aula, a turma faz esse pedido no navegador.

<img src="img/tela_05_console_301.png" alt="A aba Console: a resposta 301 Moved Permanently e a etiqueta Location com /artilharia" width="520">

**8. Uma etiqueta.** Do lado **esquerdo**, aba **Headers** (1). Escreva o nome (2) e o valor (3), na mesma linha. A caixinha (4) liga e desliga.

<img src="../Atividades/img/tela_04_escrever_etiqueta.png" alt="A aba Headers do pedido com Accept-Language es e a caixinha ligada" width="380">

> **Três armadilhas que apareceram no teste:**
>
> - **Há duas abas Headers.** A da esquerda é do pedido; a da direita, da resposta. Escrever só dá na da esquerda.
> - **O `Content-Type` fica.** Quem fez um `POST` e troca o método para `GET` continua mandando a etiqueta do corpo. Antes do espelho: **Body**, *No Body*.
> - **A etiqueta esquecida ligada.** Depois do item 2, a lista de fichas continua voltando como planilha.

**9. A etiqueta errada.** Em **Body**, *Plain Text*. O corpo é o mesmo, a resposta é 415:

<img src="img/tela_10_texto_415.png" alt="POST com o corpo em Plain Text: 415 e a explicação para conferir o Content-Type" width="520">

### No navegador

**10. O F12.** A turma já usou a aba **Rede** na Aula 13. Hoje ela procura três coisas:

| O endereço | O que procurar | Onde |
|---|---|---|
| `/ranking` | 301 e, logo abaixo, 200 | Coluna **Status** |
| `/ao-vivo` | 101, na linha `canal` | Coluna **Status** |
| `/arquivos` | O `Content-Type` de cada arquivo | Clique na linha, aba **Cabeçalhos**, *Cabeçalhos da resposta* |

<img src="img/tela_12_ranking_301.png" alt="O F12 no endereço ranking: a linha ranking com 301 e a linha artilharia com 200" width="520">

<img src="img/tela_13_ao_vivo_101.png" alt="O F12 no ao vivo: a linha canal com o código 101" width="520">

O escudo com a etiqueta trocada aparece assim. O arquivo está perfeito:

<img src="img/tela_14_escudo_trocado.png" alt="O navegador mostrando símbolos no lugar do escudo, e o Content-Type text/plain no F12" width="520">

- O vídeo aparece duas vezes, com **200** e **206**: o navegador busca em pedaços.
- A planilha é **baixada** para a pasta Downloads. Peça para apagarem no fim.

**Quando o portal está desligado**, o Insomnia escreve *Error* e *Couldn't connect to server*. Não há código, porque ninguém respondeu:

<img src="img/tela_11_desligado.png" alt="Insomnia com Error no lugar do código e a mensagem Couldn't connect to server" width="480">

---

## 5. Passo a passo da aula

### E1 — De quem é a vez? (15 min · slides 1 a 6)

1. **O caminho de hoje (1 min · slides 1 e 2).** Leia a pergunta da capa. **Não responda.** Avise que, na final do jogo, a única consulta é o quadro que cada pessoa vai montar.
2. **Uma pergunta que ficou (2 min · slide 3).** Diga a **cor** da frase que teve mais vermelhos na Aula 14. Devolva os `Pedidos.http` comentados.

#### Atividade 1 — De quem é a vez? (AT01 · 12 min · slides 4 a 6)

| | |
|---|---|
| **O que vai ser ensinado** | Uma resposta diz quem precisa agir; relembrar os sete códigos da Aula 14 |
| **Ferramenta** | Papel, com o computador fechado |
| **O que esperar do aluno** | Uma pessoa e uma ação por frase; a suspeita de que o primeiro número importa |

- **8 min em silêncio.** As cinco frases do balcão são as cinco famílias, na ordem. **Não conte.**
- **4 min de conferência (slide 6).** "Quando não deu certo, quem consertou?" Quase sempre a resposta é "eu". Guarde essa frase.
- Alguém vai dizer: "começa com 4 é erro". Responda: "Será? E o 5? E o 1? O jogo vai dizer".

### E2 — Jogo dos códigos (30 min · slides 7 a 12)

#### Atividade 2 — Primeiro tempo (AT02 · 30 min)

| | |
|---|---|
| **O que vai ser ensinado** | As cinco famílias e o que fazer com um código novo |
| **Ferramenta** | `Kit_do_Jogo_dos_Codigos_AT02`, tesoura e lápis |
| **O que esperar do aluno** | Cartas separadas **pela conversa**, e não pelo número; a regra dita com palavras do grupo |

1. **Preparar (5 min · slides 7 e 8).** Grupos de três ou quatro. Placas na mesa, cartas embaralhadas. Mostre uma carta e tape o número com o dedo.
2. **Separar (12 min · slide 9).** "Quem precisa agir agora?" Circule e **ouça**. Não corrija nada.

| Você ouve | Diga |
|---|---|
| "O 503 é de quem pediu: ele tem de voltar" | "Voltar resolve a lotação? Quem resolve?" |
| "Esse aqui começa com 4, então..." | "Tape o número. O que a frase diz?" |
| "O 304 deu certo, não é?" | "Onde está o que ele quer?" Deixe onde o grupo decidir |
| "Isso já aconteceu comigo!" | "Conta." É o melhor momento da atividade |

3. **Descobrir (5 min · slides 10 e 11).** Agora olham os números. Uma carta que destoa muda de lugar **por conta do grupo**. Peça a regra a dois grupos antes de mostrar o slide 11. **Entregue o Quadro de Consulta** e descubra a frase do quadro.
4. **Testar (8 min, com o quadro · slide 12).** Cinco códigos que ninguém viu. O grupo mostra com os dedos. É aqui que a regra vale mais do que a memória.
5. **Entregue agora** o `Material_Teorico.pdf`: antes, ele daria as respostas.

### E3 — Provocar cada família (50 min · slides 13 a 22)

#### O docente demonstra — O portal e o Insomnia (10 min · slides 13 a 16)

1. **O portal (2 min · slide 13).** **Ctrl + F5.** "Achem na janela um código de cada família." Aponte a última linha, a do erro, e diga: "guardem essa".
2. **Sem conta (2 min · slide 14).** Aponte o texto *Use local Scratch Pad*.
3. **Esquerda e direita (3 min · slide 15).** `GET` em `localhost:5080/api/jogadores`. Compare com o Postman: "o que mudou de lugar?". O pedido é o mesmo.
4. **Um corpo (3 min · slide 16).** Mostre com o **Rui** (Roxo, Ala, 0), e não com a Gabi. Não mostre o *Plain Text*: é o item 4 da AT04. No fim, desligue e ligue o portal: o Rui some.

#### Atividade 3 — Provocar cada família (AT03 · 30 min + 10 · slides 17 a 22)

| | |
|---|---|
| **O que vai ser ensinado** | Errar de propósito para conhecer; ler o código **e** o corpo; erro 4 × erro 5 |
| **Ferramenta** | `AT03_PortalDoCampeonato`, Insomnia e o navegador com o F12 |
| **O que esperar do aluno** | O palpite antes de cada envio; dez códigos; a janela preta consultada no pedido 8 |

| Quando | O que olhar |
|---|---|
| 0 a 5 min | Todas as duplas com a janela preta e o Insomnia **sem conta**? |
| 5 a 15 min | Pedidos 1 a 5. Os palpites estão escritos? Quem usa o mouse já trocou? |
| 15 a 22 min | Pedidos 6 a 8. **No 8, passe em todas:** "o que vocês fizeram de errado?". Nada. "Então quem age?" |
| 22 a 30 min | Pedidos 9 e 10, no navegador. O F12 está aberto **antes** do endereço? |

**Quem precisar de apoio** recebe a AT08: os mesmos dez pedidos, com respostas para escolher.

**Conferência (10 min · slides 20 a 22).**

1. **Seis erros, seis motivos (3 min).** "Mandar igual adianta?" Três duplas dizem o que mudariam.
2. **Dois recados (4 min).** Leia o que o cliente recebeu e o que a janela preta mostrou. "Por que a resposta não conta a linha do erro?" Quem pediu não precisa, e o detalhe ajuda quem quer atacar.
3. **Parte 2 do quadro (3 min).** A linha do 404 é o modelo: significado simples e uma **ação**. O que faltar, a pessoa termina na AT06.

**Intervalo (slide 23).** Portal e Insomnia podem ficar abertos.

### E4 — As etiquetas do pacote (45 min · slides 24 a 30)

#### O docente demonstra — A etiqueta (8 min · slides 24 e 25)

1. **O pacote (3 min · slide 24).** "O entregador precisa abrir a caixa?" Mostre as três partes: a primeira linha, as etiquetas, o corpo. O nome oficial é **cabeçalho**. O método viaja na primeira linha; o F12 chama de *Método de solicitação*.
2. **Escrever uma (5 min · slide 25).** `GET` em `/api/aviso`: português. Ponha `Accept-Language: es`: espanhol. Desligue a caixinha: português. **Não mostre o `en`**: é da turma.

#### Atividade 4 — Mude uma etiqueta (AT04 · 27 min + 10 · slides 26 a 30)

| | |
|---|---|
| **O que vai ser ensinado** | Ler as etiquetas do próprio pedido; mudar uma e ver o efeito; Accept × Content-Type |
| **Ferramenta** | Insomnia: **Headers** e **Body**; o navegador, no espelho |
| **O que esperar do aluno** | "Sem ela" e "com ela" anotados; uma mudança por vez |

1. **Parte A, o espelho (9 min · slide 27).** O portal devolve as etiquetas que recebeu. "Quem escreveu isso?" O **programa**. É também uma conversa de privacidade: todo site recebe o navegador, o sistema e o idioma de quem visita.
2. **Parte B, três etiquetas (11 min · slide 28).** É um experimento: muda uma coisa, observa, desfaz. "Mudaram duas? Voltem uma."

| O que aparece | A pergunta |
|---|---|
| 401 "Não conheço este crachá" | "Leiam letra por letra. Tem `Bearer`? Tem espaço?" |
| O aviso continua em português | "A caixinha está ligada? A etiqueta está na aba Headers da esquerda?" |
| A lista virou planilha e não volta | "Que etiqueta ficou ligada?" |

3. **A etiqueta errada (7 min · slide 29).** A ficha está perfeita, e volta 415. "O que mudou: a ficha ou a etiqueta?" Quem tropeçou nisso na Aula 14 agora sabe o nome.
4. **Conferência (10 min · slide 30).** A tabela de ligar, uma pessoa por linha. Depois, a parte 3 do quadro.

**O crachá.** Diga em voz alta: "*Bearer* quer dizer 'quem traz isto'. Quem achar o crachá entra. Por isso ele não vai para o chat nem para o Git".

### E5 — Que tipo é este arquivo? (35 min · slides 31 a 36)

#### O docente demonstra — O tipo (7 min · slides 31 e 32)

1. **Família, barra, formato (3 min).** "Uma música em MP3 seria de que família?" De *audio*, que não está na figura. Há mais famílias, e a regra é a mesma.
2. **No F12 (4 min).** Faça com o `regulamento.txt`. São quatro cliques. Mostre a diferença entre *Cabeçalhos da resposta* e *Cabeçalhos da solicitação*.

#### Atividade 5 — Que tipo é este arquivo? (AT05 · 20 min + 8 · slides 33 a 36)

| | |
|---|---|
| **O que vai ser ensinado** | Achar o tipo na etiqueta; o navegador acredita nela, e não no nome do arquivo |
| **Ferramenta** | `localhost:5080/arquivos` e o F12 |
| **O que esperar do aluno** | Seis tipos anotados e uma explicação para o escudo trocado |

- **O momento da atividade é o `escudo-trocado.png`.** A turma diz "está estragado". Peça para comparar os dois `Content-Type` antes de responder.
- **Da planilha, copiem só até `vnd`.** O nome inteiro tem mais de 60 letras.
- **Conferência (8 min · slide 35):** "em quem o navegador acreditou?". Depois, a parte 4 do quadro: um exemplo de cada família.

**Quem terminou antes** faz a AT07 (slide 36): achar a linha que dá 500 e consertar com um `if`. É preciso fechar a janela preta e executar de novo.

**A ficha da autonomia.** É a **terceira** observação. Comece por quem ainda não foi visto nas Aulas 13 e 14.

### E6 — Meu quadro de consulta (15 min · slides 37 e 38)

#### Atividade 6 — Meu quadro de consulta (AT06 · 7 + 5 + 3 min)

É a **evidência** da aula no plano de ensino: *código, significado e quem precisa agir*.

| | |
|---|---|
| **O que vai ser ensinado** | Resumir com as próprias palavras; usar a regra num código que não está no quadro |
| **Ferramenta** | Papel: o quadro e as folhas do dia |
| **O que esperar do aluno** | Quatro partes completas; o 422 resolvido pela família |

- **7 min para terminar o quadro.** Pode olhar as folhas e o Material Teórico. Significado copiado, palavra por palavra? "Me conta com um exemplo de jogo."
- **5 min em silêncio** para usar. Não ajude. Quem procura o 422 na parte 2 ainda não usa a regra: anote.
- **3 min de conferência.** Quem escreve com dificuldade explica **falando**.
- **Recolha a folha da AT06.** O quadro fica com a pessoa.

### E7 — A final (20 min · slides 39 a 50)

1. **As regras (2 min · slide 39).** Os mesmos grupos. Trinta segundos por situação. Ao sinal, uma pessoa mostra a família com os dedos de uma mão, ou escreve o número num papel. **Troque a pessoa a cada rodada.**
2. **Dez rodadas (15 min · slides 40 a 49).** Um minuto e meio cada. As respostas estão nas anotações do slide.
    - **1 ponto** para cada grupo que acertou a família.
    - **Mais 1** se o grupo **sorteado** disser quem age e o que faz primeiro.
3. **O código que não existe (3 min · slide 50).** 471. Faça mesmo sem empate: é a regra do dia, inteira.

**O jogo treina e não vira nota.** Se um grupo disparar na frente, dobre os pontos das duas últimas rodadas. Se alguém errar, pergunte "o que a frase diz?", e não "quem errou?".

### E8 — Fechamento (15 min · slides 51 a 55)

1. **Relatar um erro (3 min · slide 51).** "Não funcionou" não ajuda ninguém. "Mandei `POST` em `/api/jogadores`, e voltou 415" se resolve em um minuto.
2. **A pesquisa em casa (5 min · slide 52).** Quem já começou conta um dado e onde achou. Resolva **no máximo duas** dúvidas em voz alta. Quem não começou escreve o dia e o lugar. **Não diga qual framework você prefere.**
3. **Onde estamos (1 min · slide 53).**
4. **Antes de sair (5 min · slide 54).** Semáforo, individual. Recolha a **AT06** e o **fechamento**. Olhe os quadros ou peça uma foto. A `tabela.xlsx` sai da pasta Downloads. Janelas fechadas.
5. **Na próxima aula (1 min · slide 55).** "E se o outro sistema só entender um terceiro formato?" Não responda.

---

## 6. Registro depois da aula

- **Quadro e AT06:** marque Q1 a Q4 e as quatro situações no registro (Critérios, seção 6). A coluna que interessa é a do **422**.
- **Ficha da autonomia:** guarde. É a terceira observação. Quem ainda não foi visto é o primeiro da Aula 16: o nível sai na Aula 18.
- **Fechamento:** conte os vermelhos por frase. A Aula 16 começa pela que mais teve.
- **BE-NP2a:** anote quem travou e em quê. Quem ainda não começou precisa de uma conversa **antes** da Aula 16.
- **Tempos reais:** anote quanto durou separar as cartas, os dez pedidos da AT03 e a Parte B da AT04. São os que mais podem variar.
- **O que não funcionou no laboratório:** registre e avise a TI. O Insomnia ou o Postman voltam na Aula 16 e na SA4.

---

## 7. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O Insomnia abre com o nome de outra pessoa | Há uma conta conectada no computador | Não use. Outro computador, ou o plano B. Avise a TI |
| Só aparecem botões de conta | O *Use local Scratch Pad* fica embaixo deles | Rolar ou aumentar a janela |
| Aparece um balão com *Got It* ou uma caixa com um convite | Dicas da ferramenta | *Got It*; *Not right now* |
| Abre um balão *Response History* depois do Send | Dica da ferramenta | *Don't show again* |
| *Couldn't connect to server* | A janela preta foi fechada | **Ctrl + F5** de novo. As fichas voltam ao começo |
| "Já existe um servidor ligado neste endereço" | A API da Aula 14 ou outra cópia do portal está ligada | Fechar a outra janela preta |
| 415 em todo `POST` | Em Body está *Plain Text* | Trocar por **JSON** |
| 400 "tem um erro perto da linha..." | Vírgula, aspas curvas ou uma `}` a mais | Apagar e digitar de novo |
| O `/ranking` mostra 200, e não 301 | Foi feito no Insomnia, ou o F12 abriu depois | Navegador, F12 aberto antes, endereço de novo |
| O F12 não mostra a linha `canal` | O F12 abriu depois da página | **F5** |
| O F12 está em inglês | Idioma do navegador | Rede é *Network*; Cabeçalhos é *Headers* |
| O PDF baixa em vez de abrir | Configuração do navegador | Anotar o tipo mesmo assim: ele é o mesmo |
| A dupla mudou o `Cadastro.cs` e nada mudou | A janela preta antiga continua aberta | Fechar e executar de novo |
| O projeto abre com muitos erros | Ele foi aberto de dentro do `.zip` | Extrair a pasta para `BE\Aula15` |

**Plano B, sem o Insomnia: o Postman.** É a melhor troca, porque a turma já conhece. As atividades são as mesmas. No Postman, a etiqueta também se escreve na aba **Headers**, e o corpo errado é *raw* com *Text*.

**Plano B, sem o Insomnia e sem o Postman: o arquivo de pedidos.** Copie `Plano_B/Pedidos_da_Aula_015.http` para a pasta do projeto, abra pelo Visual Studio e clique em *Enviar solicitação* em cima de cada pedido. Este arquivo não tem respostas: pode ser entregue à turma. Os 13 pedidos foram conferidos por programa em 27/12/2026; o clique no Visual Studio **não** foi testado. As etiquetas aparecem escritas, uma por linha, logo abaixo do endereço.

**Plano B, sem projeto nos computadores.** O jogo, o quadro e a final são em papel e não mudam. A AT03 e a AT04 são feitas no projetor: a turma escreve o palpite, uma dupla por vez envia. **Sem internet:** nada muda. O portal e o Insomnia sem conta funcionam no próprio computador.
