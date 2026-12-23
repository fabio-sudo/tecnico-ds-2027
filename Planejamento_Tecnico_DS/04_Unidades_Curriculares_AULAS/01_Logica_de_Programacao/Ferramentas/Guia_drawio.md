# Guia do draw.io — passo a passo

**Lógica de Programação e Algoritmos (LOG) · Técnico em Desenvolvimento de Sistemas · SENAI**

> O **draw.io** (também chamado **diagrams.net**) é uma ferramenta gratuita para desenhar diagramas. Nesta unidade curricular você vai usá-lo para desenhar seus algoritmos. Na Aula 1, você monta um **diagrama de passos**, com caixas e setas. A partir da Aula 2, o mesmo desenho vira um **fluxograma**, com os símbolos oficiais.

**Onde usar:** no navegador, em <https://app.diagrams.net>. Não precisa criar conta para desenhar e salvar no computador. Também existe uma versão para instalar no computador (<https://www.drawio.com>).

**Sobre as imagens:** as telas foram capturadas em 17/12/2026 (seções 1 a 10) e 18/12/2026 (seção 11), com a interface do draw.io em português. O draw.io é atualizado com frequência. Se a sua tela estiver um pouco diferente, procure os mesmos nomes de botões e menus. Os números em laranja nas imagens foram colocados por nós para indicar onde clicar.

---

## 1. Conhecendo a tela

Abra <https://app.diagrams.net>. Se aparecer uma janela perguntando onde salvar os diagramas, escolha **Dispositivo**. Se aparecer o aviso "Você está usando a nova interface", feche-o no **X**.

![Tela inicial do draw.io com as cinco áreas numeradas](img/drawio_01_tela_inicial.png)

| Nº | Área | Para que serve |
|---|---|---|
| 1 | Menu **Arquivo** | Salvar, abrir e exportar o seu diagrama. |
| 2 | Painel **Formas** | As peças do desenho: caixas, círculos, setas. |
| 3 | **Área de desenho** | Onde você monta o diagrama. |
| 4 | Painel de **formatação** | Muda cor, texto e estilo do que estiver selecionado. |
| 5 | **Zoom** | Aproxima ou afasta o desenho. |

---

## 2. Inserir uma caixa

No painel **Formas**, na seção **Geral**, clique no **retângulo de cantos arredondados** (1). A caixa aparece no meio da área de desenho (2), já selecionada.

![Clique no retângulo arredondado e a caixa aparece na área de desenho](img/drawio_02_inserir_caixa.png)

---

## 3. Escrever o passo dentro da caixa

Dê **dois cliques** na caixa e digite o passo. Exemplo: *Pegar a escova*. Para terminar, clique numa parte vazia da área de desenho.

![Texto sendo digitado dentro da caixa](img/drawio_03_escrever_passo.png)

> **Dica:** escreva cada passo começando com um verbo: *Pegar*, *Colocar*, *Ler*, *Calcular*, *Mostrar*.

---

## 4. Criar o próximo passo, já ligado com seta

Este é o jeito mais rápido de montar uma sequência.

**4.1** Clique uma vez na caixa para selecioná-la. Aparecem pequenas setas em volta dela. Clique na seta **para baixo** (1).

![Caixa selecionada com a seta para baixo destacada](img/drawio_04_seta_proximo_passo.png)

**4.2** Abre o quadro **O que vem a seguir**. Escolha **Etapa** (1).

![Quadro O que vem a seguir com a opção Etapa destacada](img/drawio_05_escolher_etapa.png)

**4.3** Uma nova caixa aparece embaixo, já ligada por uma seta. Digite o texto do novo passo. Exemplo: *Colocar pasta na escova*.

![Duas caixas ligadas por uma seta](img/drawio_06_dois_passos_ligados.png)

Repita o 4.1 a 4.3 para cada novo passo.

---

## 5. Ligar caixas que já existem

Nas atividades AT03 e AT07, as caixas já estão prontas, mas soltas. Você só precisa organizar e ligar.

1. **Arraste** cada caixa para a posição certa, de cima para baixo.
2. Clique na caixa de onde a seta deve sair. Por exemplo, **Início**.
3. Segure o botão do mouse sobre a **seta para baixo** dessa caixa (1) e **arraste** até a caixa de destino (2). Solte o botão em cima dela.

![Seta sendo arrastada de Início até a caixa Ferver 500 ml de água](img/drawio_11_ligar_caixas_arrastando.png)

A seta fica presa nas duas caixas. Se você mover uma caixa depois, a seta acompanha.

![Início ligado à caixa Ferver 500 ml de água](img/drawio_12_caixas_ligadas.png)

> Se a seta ficar solta, clique nela e arraste a ponta até a caixa certa.

---

## 6. Mover, apagar e desfazer

| Quero... | Como fazer |
|---|---|
| Mover uma caixa | Clique na caixa e arraste. |
| Apagar uma caixa ou seta | Clique nela e aperte **Delete**. |
| Desfazer o último passo | **Ctrl + Z** |
| Refazer | **Ctrl + Y** |
| Aproximar ou afastar | Botões **+** e **−** do zoom, ou **Ctrl** + rodinha do mouse |

---

## 7. Salvar o seu arquivo

Abra o menu **Arquivo**. Os três comandos que você mais vai usar estão destacados: **Abrir de** (1), **Salvar como...** (2) e **Exportar...** (3).

![Menu Arquivo com Abrir de, Salvar como e Exportar destacados](img/drawio_07_menu_arquivo.png)

Clique em **Salvar como...**:

1. Em **Nome do arquivo**, escreva o nome. Exemplo: `AT03_fazer_cafe.drawio` (1).
2. Em **Onde**, escolha **Dispositivo** (2).
3. Clique em **Salvar** (3) e escolha a sua pasta do dia, por exemplo `LOG\Aula01`.

![Janela Salvar como com nome, Dispositivo e Salvar destacados](img/drawio_08_salvar_como.png)

> Mantenha o formato **.drawio**: é o arquivo que você consegue abrir e continuar editando. Na Aula 2, você vai abrir o seu algoritmo da Aula 1.

---

## 8. Abrir um arquivo pronto

O docente vai entregar arquivos `.drawio` prontos, como exemplos e como início das atividades. Para abrir: **Arquivo > Abrir de** (1) **> Dispositivo...** (2). Depois, escolha o arquivo na pasta.

![Menu Abrir de com a opção Dispositivo destacada](img/drawio_10_abrir_de.png)

---

## 9. Exportar como imagem (PNG)

Para colocar o diagrama num documento ou numa apresentação: **Arquivo > Exportar...**. Escolha **PNG** (1) e clique em **Exportar PNG** (2).

![Janela Exportar com PNG e Exportar PNG destacados](img/drawio_09_exportar.png)

> A imagem PNG **não** serve para editar depois. Guarde sempre também o arquivo `.drawio`.

---

## 10. Problemas comuns

| Problema | O que fazer |
|---|---|
| Apaguei uma caixa sem querer | **Ctrl + Z** |
| Não sei onde o arquivo foi salvo | Use sempre **Salvar como... > Dispositivo** e escolha a pasta. Se você usou **Baixar**, o arquivo foi para a pasta **Downloads** do computador. |
| A seta não está presa na caixa | Clique na seta e arraste a ponta até a caixa. |
| O texto não cabe na caixa | Clique na caixa e arraste a bolinha azul de um dos cantos para aumentá-la. |
| A tela está diferente das imagens | O draw.io muda de vez em quando. Procure os mesmos nomes: **Arquivo**, **Formas**, **Salvar como**. |

---

## 11. Símbolos do fluxograma (a partir da Aula 2)

No fluxograma, cada tipo de passo tem o seu símbolo. Os três que você vai usar estão no painel **Formas**, na seção **Geral**:

![Os três símbolos no painel Formas: oval, paralelogramo e retângulo](img/drawio_13_simbolos_no_painel.png)

| Nº | Símbolo | Use para |
|---|---|---|
| 1 | **Oval** (elipse) | Início e Fim |
| 2 | **Paralelogramo** | Entrada ou saída: ler um número, mostrar um resultado |
| 3 | **Retângulo** | Processo: fazer uma conta |

Clique no símbolo (1). Ele aparece na área de desenho. Dê dois cliques e escreva o passo (2):

![Paralelogramo inserido com o texto Ler os gols marcados](img/drawio_14_paralelogramo_inserido.png)

### Copiar um símbolo pronto

Os arquivos da Aula 2 trazem uma **legenda** com os símbolos já no estilo certo. Para usar: clique no símbolo da legenda (1), aperte **Ctrl + C** e depois **Ctrl + V**. A cópia (2) aparece ao lado, selecionada; arraste para onde quiser e troque o texto.

![Símbolo copiado da legenda com Ctrl+C e Ctrl+V](img/drawio_15_copiar_da_legenda.png)

> Para trocar o símbolo de um passo que já existe: insira o símbolo novo, escreva o texto, apague o antigo (**Delete**) e ligue as setas de novo (seção 5).

## 12. Decisão: o losango e as saídas Sim e Não (a partir da Aula 6)

Quando o algoritmo precisa **escolher** um caminho, o fluxograma usa o **losango**. Dentro dele vai uma pergunta de sim ou não, terminada com `?`. Do losango saem **duas** setas, sempre com rótulo: **Sim** e **Não**.

> **Sobre as telas desta seção:** capturadas em 22/12/2026. O draw.io mudou um pouco desde as telas das seções 1 a 11. O painel **Formas** ganhou a seção **Recentes**, os títulos das seções não estão mais em letras maiúsculas e o botão do fim do painel agora se chama **Mais formas** (antes, **Bibliotecas**). Os símbolos e os passos são os mesmos.

### Inserir o losango e escrever a pergunta

No painel **Formas**, seção **Geral**, clique no losango (1). Ele aparece na área de desenho, selecionado. Aperte **F2** (ou dê dois cliques nele) e escreva a pergunta (2). Clique fora para terminar.

![O losango inserido, com a pergunta gols ≥ 3?](img/drawio_16_losango_inserido.png)

Se a pergunta quebrar em muitas linhas, aumente o losango: com ele selecionado, arraste um dos cantos da seleção para fora.

> Nos arquivos da Aula 6, o losango já está na legenda, com a cor certa. Copie com **Ctrl + C** e **Ctrl + V**, como na seção 11.

### Escrever Sim ou Não na seta

Ligue o losango ao próximo símbolo, como na seção 5. Depois, dê dois cliques **em cima da seta** e escreva **Sim** (1). Clique fora para terminar: o texto fica no meio da seta.

![A seta que sai do losango com o rótulo Sim](img/drawio_17_seta_com_sim.png)

### As duas saídas e o ponto de encontro

Todo losango tem **duas** setas de saída: a do **Sim** (1) e a do **Não** (2). Cada uma leva ao passo do seu caminho. Depois, os dois caminhos se juntam no mesmo passo seguinte (3); no exemplo, o **Fim**.

![O exemplo Passa de fase, com as saídas Sim e Não e o ponto de encontro](img/drawio_18_saidas_e_juncao.png)

Confira sempre:

- a pergunta termina com `?` e tem a mesma condição do `if` do programa;
- as duas setas que saem do losango têm rótulo;
- os dois caminhos chegam ao mesmo passo seguinte, como no código depois do `if/else`.

Para saber mais: tutorial oficial *Basic flowchart* (em inglês), com o losango de decisão: <https://www.drawio.com/docs/getting-started/basic-flowchart/>. Acesso em: 22 dez. 2026.

---

## 13. Losangos em cascata: a decisão encadeada (a partir da Aula 7)

Quando a regra tem **três situações ou mais**, o fluxograma usa um losango para cada pergunta, um embaixo do outro: é a **cascata**. A seta **Não** de um losango leva ao losango seguinte. A seta **Sim** leva ao passo daquela situação. O último **Não** leva ao passo do `else`.

> **Sobre as telas desta seção:** capturadas em 22/12/2026, no mesmo draw.io da seção 12. O exemplo é a barra de energia: na Aula 6 ela tinha um losango; na Aula 7 ganha o FIM DE JOGO.

### O ponto de partida: um losango

A barra da Aula 6 pergunta só "energia ≤ 25?". A pergunta nova, "energia ≤ 0?", é a **mais grave**: ela entra **antes**, entre a leitura e o losango que já existe (1).

![A barra de energia com um losango; o lugar da pergunta nova](img/drawio_19_um_losango.png)

### Colocar o losango novo na frente

1. **Abra espaço.** Selecione tudo o que fica abaixo da leitura: clique numa área vazia e arraste um retângulo em volta dos símbolos. Depois, arraste a seleção para baixo (seção 6).
2. **Insira o losango** (copie um com **Ctrl + C** e **Ctrl + V**, ou use o painel **Formas**, seção 12) e escreva a pergunta nova, com **F2**.
3. **Religue a entrada.** Clique na seta que sai da leitura e arraste a ponta dela do losango antigo para o losango novo (seção 5).
4. **Ligue a seta Não** do losango novo ao losango antigo e escreva **Não** nela (seção 12).
5. **Ligue a seta Sim** do losango novo ao paralelogramo da situação nova e escreva **Sim**. Ligue esse paralelogramo ao **Fim**.

O resultado tem o losango novo (1), o passo da situação nova (2) e todos os caminhos chegando ao Fim (3):

![A barra de energia completa: dois losangos em cascata](img/drawio_20_losangos_em_cascata.png)

### Na SA2: a prensa P-07

O fluxograma da Aula 6 tem um losango (CRÍTICO) e duas mensagens. Na Aula 7 ele fica com **três** losangos, na ordem do código:

1. o losango da **recusa** entra na frente, como na barra de energia, com a seta Sim para `Leitura inválida: confira o sensor.`;
2. o losango do **CRÍTICO**, que já existe, fica na seta Não da recusa;
3. a mensagem NÃO CRÍTICO dá lugar ao losango da **ATENÇÃO**, na seta Não do CRÍTICO. Ele tem a seta Sim para `Faixa: ATENÇÃO` e a seta Não para `Faixa: NORMAL`.

Salve com o **mesmo nome**, na **mesma pasta** (seção 7): o Git mostra o arquivo como `modified` (Guia do Git, seção 18).

Confira sempre:

- os losangos estão **na mesma ordem** das perguntas do código;
- cada losango, a partir do segundo, fica na seta **Não** do anterior;
- todas as setas que saem dos losangos têm rótulo **Sim** ou **Não**;
- todos os caminhos chegam ao **Fim**.

---

## 14. A seta que volta: a repetição (a partir da Aula 9)

A repetição usa o **mesmo losango** da decisão (seção 12). O que muda é uma seta: do último passo do lado do **Sim** sai uma seta que **volta para a pergunta**.

> **Sobre as telas desta seção:** capturadas em 22/12/2026, no mesmo draw.io das seções anteriores. O exemplo é a partida que continua enquanto houver vidas.

### O que falta ligar

No fluxograma abaixo, só falta a seta que volta. Ela sai do **último passo** da repetição (1) e chega na **pergunta** (2).

![O fluxograma das vidas sem a seta que volta](img/drawio_21_caixas_para_ligar.png)

### Desenhar a seta

1. Passe o mouse sobre a caixa do último passo, **sem clicar**. Aparecem cruzes azuis na borda dela.
2. Leve o mouse até a cruz do lado **direito** (1). Um círculo verde marca o ponto. Segure o botão do mouse e **arraste** até a ponta de **cima** do losango (2). Solte quando o círculo verde aparecer lá.

![A seta sendo arrastada do último passo até a pergunta](img/drawio_22_ligando_a_seta_que_volta.png)

A seta já está ligada nas duas pontas, mas nasce **reta**, atravessando as caixas. Falta arrumar o caminho.

### Fazer a seta dar a volta

1. Com a seta selecionada, olhe o painel **Conector**, à direita. Clique em **Reto** (1) e escolha o segundo desenho, a linha com cantos retos (2). O nome dela é **Ortogonal**: ele aparece quando o mouse para em cima do desenho.

![O menu do tipo de linha, com a opção Ortogonal](img/drawio_23_menu_ortogonal.png)

2. A linha ganha cantos, mas ainda passa entre as caixas. Clique no **ponto azul do meio do trecho em pé** (1) e arraste para a **direita**, até passar das caixas (2).

![O ponto azul do trecho em pé e o lugar para onde arrastar](img/drawio_24_arrastar_o_trecho.png)

O resultado: a seta que volta (1) dá a volta por fora e chega em cima da pergunta. O **Sim** (2) entra na repetição, e o **Não** (3) sai dela.

![O fluxograma pronto, com a seta que volta](img/drawio_25_seta_que_volta.png)

> **A seta ficou reta e você está sem tempo?** O fluxograma continua certo: o que vale é de onde ela sai e aonde chega. A volta por fora só deixa o desenho mais fácil de ler.

### `if` ou repetição?

| Para onde vai a seta do último passo do Sim? | O que é |
|---|---|
| Para o ponto de encontro ou para o Fim | Uma decisão (`if`) |
| De volta para a pergunta | Uma repetição (`while`) |

Confira sempre:

- a seta que volta sai do **último** passo da repetição, e não do primeiro;
- ela chega **na pergunta** (ou na linha logo acima dela), e não no Início nem no passo que guarda o primeiro valor;
- o losango tem as duas saídas, com **Sim** e **Não**;
- o caminho do **Não** chega ao **Fim**: é por ele que o programa para.

| Problema | O que fazer |
|---|---|
| A seta não gruda na caixa | Solte só quando o círculo verde aparecer. Se ficou solta, clique nela e arraste a ponta até a caixa. |
| O painel Conector não aparece | Clique na seta para selecioná-la. Se o lado direito estiver vazio, abra o painel pelo botão no alto da tela, ao lado da busca. |
| Arrastei e a caixa se moveu | O arraste começou no meio da caixa. Desfaça com **Ctrl + Z** e comece na cruz da borda. |
| A linha criou uma quebra errada | Desfaça com **Ctrl + Z** e arraste de novo, pelo ponto do meio do trecho em pé. |

---

## Para saber mais

- Documentação oficial do draw.io (em inglês): <https://www.drawio.com/doc/>. Acesso em: 17 dez. 2026.
- Tutorial oficial *Draw a basic flow chart in draw.io* (em inglês), útil a partir da Aula 2: <https://www.drawio.com/doc/getting-started-basic-flow-chart>. Acesso em: 17 dez. 2026.
