# Guia do Visual Studio — passo a passo

**Lógica de Programação e Algoritmos (LOG) · Técnico em Desenvolvimento de Sistemas · SENAI**

> O **Visual Studio** é um **ambiente integrado de desenvolvimento** (IDE, na sigla em inglês). Num só programa você escreve o código, encontra os erros e executa o programa. A partir da Aula 3 você vai usá-lo para escrever seus programas em **C#**. A linguagem C# roda sobre o **.NET**, a plataforma gratuita da Microsoft que compila e executa os programas.

**Onde usar:** nos computadores do laboratório. A escola usa o **Visual Studio Community**, a edição gratuita. Para instalar em casa: <https://visualstudio.microsoft.com/pt-br/vs/community/>.

**Sobre as imagens:** as telas foram capturadas em 18/12/2026, no Visual Studio 2026 (versão 18) em português, com o tema escuro e o .NET 10. A edição usada na captura foi a **Enterprise**; no laboratório você vai usar a **Community**. Os menus e janelas deste guia são os mesmos do tutorial oficial da Microsoft para a Community, mas pode haver pequenas diferenças de cor e de posição. Se a sua tela estiver diferente, procure os mesmos nomes. Nas imagens, cobrimos as iniciais da conta e os caminhos de pastas do computador da captura. Os números em laranja foram colocados por nós para indicar onde clicar.

---

## 1. Antes de começar: instalação e configuração

No laboratório, o Visual Studio e o .NET já estão instalados. Esta seção é para quem quiser instalar em casa.

1. Baixe o **Visual Studio Community** no endereço acima e abra o instalador.
2. No **Visual Studio Installer**, marque a carga de trabalho de **desenvolvimento da área de trabalho do .NET** (é o nome usado no tutorial oficial da Microsoft, citado no final deste guia). É ela que traz o modelo **Aplicativo do Console** e o .NET.
3. Clique em **Instalar** e espere terminar.

Para conferir se o .NET está instalado, abra o **Terminal** do Windows e digite `dotnet --version`. Aparece o número da versão. No computador da captura apareceu `10.0.100`.

---

## 2. Abrir o Visual Studio e começar um projeto

Ao abrir o Visual Studio, aparece a janela **O que você deseja fazer?**. Clique em **Criar um projeto** (1).

![Janela inicial com Criar um projeto destacado](img/vs_00_janela_inicial_recorte.png)

Se o Visual Studio já estiver aberto, use o menu: **Arquivo** (1) **> Novo** (2) **> Projeto/Solução...** (3).

![Menu Arquivo, Novo, Projeto/Solução](img/vs_01_menu_novo_projeto_recorte.png)

---

## 3. Escolher o modelo do projeto

Na janela **Criar um novo projeto**:

1. No filtro de tipo de projeto, escolha **Console** (1).
2. Clique em **Aplicativo do Console** com a etiqueta **C#** (2). Atenção: existem outros com o mesmo nome, para Visual Basic e F#, e o **Aplicativo do Console (.NET Framework)**. Use o de **C#** sem "(.NET Framework)".
3. Clique em **Próximo**, no canto inferior direito da janela.

![Filtro Console e o modelo Aplicativo do Console em C#](img/vs_02_criar_projeto_console_recorte.png)

---

## 4. Dar nome e escolher a pasta

Na janela **Configurar seu novo projeto**:

1. Em **Nome do projeto** (1), escreva o nome pedido na atividade. Exemplo: `BoasVindas`. Use letras e números, sem espaços.
2. Em **Local** (2), clique no botão **...** ao lado e escolha a sua pasta do dia, por exemplo `LOG\Aula03`.
3. Clique em **Próximo**.

![Nome do projeto e Local destacados](img/vs_03_configurar_projeto_recorte.png)

> A frase **Projeto será criado em...**, embaixo, mostra a pasta onde o projeto vai ficar. Confira antes de seguir.

---

## 5. Informações adicionais

1. Em **Estrutura** (1), deixe **.NET 10.0 (Suporte de Longo Prazo)**.
2. Deixe **desmarcada** a opção **Não use instruções de nível superior** (2). Assim o programa começa curto, só com as linhas que mostram mensagens.
3. Clique em **Criar**, no canto inferior direito.

![Estrutura .NET 10.0 e a opção de instruções de nível superior](img/vs_04_informacoes_adicionais_recorte.png)

---

## 6. Conhecendo a tela

O projeto abre com o arquivo **Program.cs** no editor. O modelo já vem com uma linha que mostra `Hello, World!` ("Olá, mundo!").

![Tela do Visual Studio com as cinco áreas numeradas](img/vs_05_editor_hello_world.png)

| Nº | Área | Para que serve |
|---|---|---|
| 1 | **Editor de código** | Onde você escreve o programa. Cada linha tem um número à esquerda. |
| 2 | **Gerenciador de Soluções** | Mostra o projeto e os arquivos. Dois cliques em **Program.cs** abrem o arquivo no editor. |
| 3 | Botão **Executar** (seta verde com o nome do projeto) | Compila e executa o programa. O atalho é **F5**. |
| 4 | **Indicador de problemas** | Mostra se há erros. "Não foi encontrado nenhum problema" quer dizer que o código está sem erros. |
| 5 | Janelas **Saída** e **Lista de Erros** | Mensagens do Visual Studio. As abas ficam embaixo: **Lista de Erros** e **Saída**. |

> Se o Program.cs não aparecer no editor, dê dois cliques nele no **Gerenciador de Soluções** (2).

---

## 7. Executar o programa

Clique no botão **Executar** (seta verde). Abre a janela **Console de Depuração**:

- (1) as linhas que o programa escreveu;
- (2) a frase **Pressione qualquer tecla para fechar esta janela...**. Feche o console (tecla qualquer ou o **X**) para voltar ao Visual Studio.

![Console de depuração mostrando Hello, World!](img/vs_06_execucao_hello_recorte.png)

> As linhas do meio (o caminho do programa e "encerrado com o código 0") são do Visual Studio, não do seu programa. Código **0** quer dizer que o programa terminou sem problemas.

---

## 8. Alterar a mensagem e executar de novo

1. No editor, troque o texto **entre as aspas** (1). Exemplo:

```csharp
// Meu primeiro programa em C#
Console.WriteLine("Olá, turma de Desenvolvimento de Sistemas!");
Console.WriteLine("Este é o nosso primeiro programa em C#.");
```

2. Salve com **Ctrl + S**.
3. Clique em **Executar** (2).

![Editor com a nova mensagem](img/vs_07_editor_mensagem_recorte.png)

O console mostra as duas linhas novas, na ordem em que estão no código (1):

![Console mostrando a mensagem da turma](img/vs_08_execucao_mensagem_recorte.png)

---

## 9. Quando aparece um erro

Se faltar um sinal, o Visual Studio avisa antes de executar:

- (1) um **sublinhado vermelho** no lugar do erro;
- (2) o **indicador** mostra quantos erros existem;
- (3) a **Lista de Erros** mostra o código do erro, a descrição e a **linha**.

![Erro de ponto e vírgula: sublinhado, indicador e Lista de Erros](img/vs_09_lista_de_erros.png)

Para ir direto ao erro, dê **dois cliques** na linha dele na Lista de Erros. Corrija, salve e execute de novo.

Erros mais comuns no começo (mensagens conferidas no .NET 10, em 18/12/2026):

| Código | Mensagem | O que aconteceu | Como corrigir |
|---|---|---|---|
| CS1002 | `; esperado` | Faltou o ponto e vírgula no fim da linha. | Coloque `;` no fim. |
| CS1026 | `) esperado` | Faltou fechar o parêntese. | Coloque `)` antes do `;`. |
| CS1010 | `Newline em constante` | Faltou fechar as aspas do texto. | Coloque a aspa `"` no fim do texto. |
| CS0117 | `"Console" não contém uma definição para "Writeline"` | Nome escrito com maiúscula ou minúscula errada. | Escreva `WriteLine`, com **W** e **L** maiúsculos. |
| CS0103 | `O nome "console" não existe no contexto atual` | `Console` escrito com letra minúscula, ou texto sem aspas. | Escreva `Console` com **C** maiúsculo; ponha o texto entre aspas. |

> Um erro pode gerar mais de uma mensagem. Por exemplo, quando falta a aspa do fim, aparecem CS1010, CS1002 e CS1026 na mesma linha. Corrija o primeiro e veja se os outros somem.

---

## 10. Abrir um projeto pronto

O docente vai entregar projetos prontos (exemplos e arquivos para completar). Cada projeto é uma pasta com um arquivo `.csproj` e o `Program.cs`.

1. Na janela inicial, clique em **Abrir um projeto ou uma solução** (veja a imagem da seção 2).
2. Escolha o arquivo `.csproj` dentro da pasta do projeto e clique em **Abrir**.
3. Dê dois cliques em **Program.cs** no **Gerenciador de Soluções**.

Quando você abre um `.csproj` assim, ao fechar o Visual Studio ele pode perguntar se quer salvar a solução (arquivo `.slnx`). Tanto faz salvar ou não: o seu código fica no `Program.cs`, desde que você tenha salvado com **Ctrl + S**.

---

## 11. Criar e executar pelo terminal (dotnet)

O botão **Executar** faz duas coisas: **compila** o código e **executa** o programa. O .NET também faz isso pelo terminal, com o comando `dotnet`. É assim que muitos programadores trabalham, e é o que você vai praticar na atividade complementar.

1. Abra o **Terminal** do Windows e vá até a sua pasta do dia com `cd`. Exemplo: `cd LOG\Aula03`, a partir da pasta onde está a sua pasta `LOG`.
2. Crie o projeto: `dotnet new console -n PlacarCLI`. O .NET cria a pasta `PlacarCLI` com o `Program.cs` dentro.
3. Entre na pasta: `cd PlacarCLI`.
4. Execute: `dotnet run`. Aparece `Hello, World!`.

![Terminal com dotnet --version, dotnet new console, cd e dotnet run](img/vs_10_terminal_dotnet.png)

Para mudar o programa, abra o arquivo no Bloco de Notas com `notepad Program.cs`, troque as mensagens, salve (**Ctrl + S**) e rode `dotnet run` de novo.

| Comando | O que faz |
|---|---|
| `dotnet --version` | Mostra a versão do .NET instalada. |
| `dotnet new console -n Nome` | Cria um projeto de console chamado *Nome*, numa pasta com o mesmo nome. |
| `cd Nome` | Entra na pasta do projeto. |
| `dotnet run` | Compila e executa o programa da pasta atual. |
| `notepad Program.cs` | Abre o código no Bloco de Notas. |

> **Sobre esta tela:** para a captura, a pasta de trabalho foi uma unidade de teste chamada `L:`, e os comandos foram executados por um script que mostra cada comando antes de rodá-lo; as respostas do .NET são as reais. No seu computador aparece o caminho da sua pasta.

---

## 12. Problemas comuns

| Problema | O que fazer |
|---|---|
| Não acho o modelo **Aplicativo do Console** | Confira o filtro **Console** e procure a etiqueta **C#**. Se ainda não aparecer, falta a carga de trabalho do .NET (seção 1): chame o docente. |
| Criei o projeto na pasta errada | Feche o Visual Studio, mova a pasta do projeto para `LOG\Aula03` e abra o `.csproj` de lá (seção 10). |
| O Program.cs não está no editor | Dois cliques em **Program.cs** no **Gerenciador de Soluções**. |
| O console abriu e fechou rápido | Execute pelo botão **Executar** (seta verde): o console espera você apertar uma tecla. |
| Cliquei em **Executar** e apareceu um aviso sobre erros | O código tem erros. Se o aviso perguntar se quer executar a última versão que funcionou, responda **não**: senão roda o programa antigo, sem as suas mudanças. Abra a **Lista de Erros**, corrija e execute de novo (seção 9). |
| As letras com acento aparecem estranhas | Salve o arquivo pelo Visual Studio (**Ctrl + S**). No Bloco de Notas, salve com a codificação **UTF-8**. |
| A tela está diferente das imagens | Procure os mesmos nomes: **Criar um projeto**, **Aplicativo do Console**, **Gerenciador de Soluções**, **Lista de Erros**. |

## 13. Mais de um projeto na mesma solução: o projeto de inicialização (a partir da Aula 6)

Uma **solução** (o arquivo `.slnx`) pode ter vários projetos. Na SA2, o projeto `SA2_AlertaP07` entra na solução da SA1, que já tem o `SA1_FechamentoTurno`. O projeto novo é criado no Terminal, com o Visual Studio fechado (Guia do Git, seção 17). Depois, abra a solução de novo: o **Gerenciador de Soluções** mostra os dois projetos.

Com mais de um projeto, o botão **Executar** (seta verde, ou **F5**) roda só **um**: o **projeto de inicialização**. O nome dele aparece na barra de ferramentas, e ele fica em **negrito** no Gerenciador de Soluções.

> **Sobre as telas desta seção:** capturadas em 22/12/2026, no mesmo Visual Studio 2026 Enterprise das seções anteriores. Os destaques em vermelho foram colocados por nós.

### Escolher o projeto que vai rodar

Na barra de ferramentas, à esquerda do botão verde, fica a lista do projeto de inicialização, com uma engrenagem e o nome do projeto. Clique na setinha e escolha `SA2_AlertaP07`:

![A lista do projeto de inicialização, com SA2_AlertaP07 destacado](img/vs_11_lista_projeto_de_inicializacao.png)

Pronto: o nome aparece na lista e no botão verde, e `SA2_AlertaP07` fica em negrito no Gerenciador de Soluções:

![SA2_AlertaP07 escolhido como projeto de inicialização](img/vs_12_projeto_de_inicializacao.png)

Para rodar a SA1 de novo, escolha `SA1_FechamentoTurno` na mesma lista. O último item da lista, **Configurar Projetos de Inicialização...**, serve para rodar vários projetos ao mesmo tempo: não é usado nesta UC.

**Pelo Terminal:** na pasta da solução, `dotnet run --project SA2_AlertaP07` roda o projeto escolhido, sem mudar o projeto de inicialização.

| Problema | O que fazer |
|---|---|
| O Gerenciador de Soluções mostra só o projeto da SA1 | A solução estava aberta durante o `dotnet sln add`, ou o comando não foi feito. Feche a solução, confira no Terminal (Guia do Git, seção 17) e abra de novo. |
| O botão verde roda a SA1 | Escolha `SA2_AlertaP07` na lista da barra de ferramentas. |

Para saber mais: Microsoft Learn. *Definir vários projetos de inicialização* (onde a solução guarda o projeto de inicialização): <https://learn.microsoft.com/pt-br/visualstudio/ide/how-to-set-multiple-startup-projects>. Acesso em: 22 dez. 2026.

---

## 14. O depurador: o programa linha por linha (a partir da Aula 7)

O **depurador** para o programa numa linha escolhida, mostra o valor das variáveis e deixa avançar **uma linha por vez**. Ele serve para descobrir **por que** um resultado sai errado, olhando o caminho que o programa faz.

> **Sobre as telas desta seção:** capturadas em 22/12/2026, no mesmo Visual Studio 2026 Enterprise das seções anteriores, com o projeto `Treino_EstrelasDaFase` da Aula 7 e o valor 950 digitado. Os destaques em vermelho foram colocados por nós.

### Marcar o ponto de interrupção

Clique na **margem cinza**, à esquerda do número da linha. Aparece uma **bolinha vermelha** (1): é o **ponto de interrupção**. O programa vai parar **antes** de executar essa linha.

![O ponto de interrupção na linha 9](img/vs_13_ponto_de_interrupcao.png)

Outras formas de marcar: ponha o cursor na linha e aperte **F9**, ou use o menu **Depurar** > **Alternar Ponto de Interrupção**. Para tirar, clique na bolinha de novo. Para tirar todos: **Depurar** > **Excluir Todos os Pontos de Interrupção** (**Ctrl + Shift + F9**).

### Iniciar com o depurador

Clique no botão verde (**Iniciar Depuração**, **F5**). O console abre: digite os valores **no console** e aperte Enter. Quando o programa chega ao ponto de interrupção, o Visual Studio volta para a frente, e o título da janela mostra **(Depurando)**.

> **Iniciar Sem Depurar** (**Ctrl + F5**, no menu Depurar) executa o programa **sem** o depurador: ele não para no ponto de interrupção.

### O programa parado

A **seta amarela** (1) mostra a linha onde o programa está. Ela ainda **não** foi executada. Ao lado de um `if`, o Visual Studio mostra o resultado da condição (`→ true` ou `→ false`).

Embaixo, a janela **Locais** (2) mostra cada variável e o valor de agora. A variável `args` aparece sempre: ela não é usada nos nossos programas.

![O programa parado na linha 9, com a janela Locais](img/vs_15_parado_no_ponto.png)

Se a janela Locais não aparecer, clique na aba **Locais**, ao lado de **Automáticos** e **Inspeção 1**.

### Os botões do depurador

Com o programa parado, a barra de ferramentas mostra os botões do depurador:

![Os botões Continuar, Parar Depuração e Pular método](img/vs_14_barra_de_depuracao.png)

| Botão | Tecla | O que faz |
|---|---|---|
| (1) **Continuar** | **F5** | Segue até o próximo ponto de interrupção ou até o fim |
| (2) **Parar Depuração** | **Shift + F5** | Encerra o programa |
| (3) **Pular método** | **F10** | Executa a linha da seta amarela e para na próxima |

### Uma linha por vez

Clique em **Pular método** (1). A seta amarela (2) desce para a próxima linha que vai ser executada. O depurador também para nas chaves `{` e `}`.

![Pular método: a seta amarela na linha 11](img/vs_16_pular_metodo.png)

Continue apertando **Pular método** e olhe a janela **Locais** a cada vez. Quando a seta pula um bloco, aquele caminho não foi executado. Na imagem, a seta chegou à linha 22 (1) sem passar pelos dois `else if`, e `estrelas` vale 1 (2).

![Depois da decisão: a seta na linha 22 e estrelas valendo 1](img/vs_17_depois_da_decisao.png)

### Parar, corrigir e testar

1. Clique em **Parar Depuração** (**Shift + F5**).
2. Corrija o código e salve (**Ctrl + S**).
3. Execute de novo, com ou sem o depurador.

> Não feche o console com o programa parado: isso encerra o programa. Teste real: a janela **Saída** mostrou que o programa `foi fechado com o código 3221225786 (0xc000013a)`.

| Problema | O que fazer |
|---|---|
| O programa não para no ponto de interrupção | Use o botão verde (**F5**), não o **Ctrl + F5**. Confira se a bolinha vermelha está na linha certa. |
| Nada acontece depois do F5 | O programa espera a digitação: procure a janela do console na barra de tarefas e digite os valores. |
| A janela Locais sumiu | Com o programa parado, clique na aba **Locais**. Se a aba não existir, use o menu **Depurar** > **Janelas**. |
| Mudei o código e o programa não mudou | Pare com **Parar Depuração**, salve e inicie de novo. |

Para saber mais:

- Microsoft Learn. *Tutorial: Saiba como depurar código C# usando o Visual Studio*: <https://learn.microsoft.com/pt-br/visualstudio/get-started/csharp/tutorial-debugger>. Acesso em: 22 dez. 2026.
- Microsoft Learn. *Usar o tipo certo de ponto de interrupção*: <https://learn.microsoft.com/pt-br/visualstudio/debugger/using-breakpoints>. Acesso em: 22 dez. 2026.
- Microsoft Learn. *Inspecionar variáveis e retornar valores no depurador do Visual Studio* (as janelas Automáticos e Locais): <https://learn.microsoft.com/pt-br/visualstudio/debugger/autos-and-locals-windows>. Acesso em: 22 dez. 2026.

---

## 15. O programa que nunca para: como encerrar (a partir da Aula 9)

Um laço em que nada muda repete **para sempre**: é o **laço infinito**. O programa não travou e o computador não quebrou. Ele só precisa ser **encerrado** e corrigido.

> **Sobre as telas desta seção:** a tela do console foi capturada em 22/12/2026, com o narrador da partida da Aula 9 executado de verdade, sem a linha da leitura. A barra de depuração é a da seção 14.

### Como reconhecer

A mesma mensagem se repete sem parar, e o programa não espera você digitar:

![O console cheio da mesma pergunta](img/vs_18_programa_que_nunca_para.png)

Às vezes acontece o contrário: o console fica **vazio** e nada aparece. É o que ocorre com um ponto e vírgula depois do `while (...)`.

### Como encerrar

**Se você executou com o botão verde (F5):** volte para o Visual Studio e clique em **Parar Depuração** (2), o quadrado vermelho, ou aperte **Shift + F5**.

![Os botões Continuar, Parar Depuração e Pular método](img/vs_14_barra_de_depuracao.png)

**Em qualquer janela de console:**

- feche a janela no **X**; ou
- clique na janela e aperte **Ctrl + C**, a combinação que interrompe um programa de console.

| Problema | O que fazer |
|---|---|
| O quadrado vermelho não aparece | O programa foi executado **sem** o depurador (Ctrl + F5) ou pelo Terminal. Feche a janela do console ou use Ctrl + C. |
| A janela do console continua aberta depois de parar | Feche no **X**. |
| O Visual Studio diz que não consegue gravar o arquivo ao executar de novo | O programa antigo ainda está rodando. Encerre-o e execute de novo. |

### Como corrigir

Faça três perguntas, nesta ordem:

1. **Qual variável está na pergunta do `while`?** Por exemplo, `lance` em `while (lance != 0)`.
2. **Alguma linha muda essa variável?** Procure `lance = ...`. Se a linha não existe ou virou comentário (`//`), é esse o problema.
3. **Essa linha está dentro das chaves do laço?** Se ela ficou antes do `{` ou depois do `}`, leve-a para dentro.

Neste exemplo real, a linha 10 virou comentário, e `lance` vale sempre -1:

![O narrador da partida com a linha da leitura em comentário](../Aula_009/img/vs_nunca_para_codigo.png)

Para saber mais:

- Microsoft Learn. *Instruções de iteração: for, foreach, do e while*: <https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/statements/iteration-statements>. Acesso em: 22 dez. 2026.
- Microsoft Learn. *Evento Console.CancelKeyPress* (o que acontece com Ctrl + C): <https://learn.microsoft.com/pt-br/dotnet/api/system.console.cancelkeypress>. Acesso em: 22 dez. 2026.

---

## 16. A posição que não existe: ler a exceção (a partir da Aula 11)

Quando o programa procura no vetor uma posição que não existe, ele **para no meio**. Isso se chama **exceção**. Não é defeito do Visual Studio: a mensagem diz o que aconteceu, e a janela Locais mostra por quê.

> **Sobre a tela desta seção:** capturada em 23/12/2026, no mesmo Visual Studio 2026 Enterprise das seções anteriores, com o projeto `Exemplo_PosicaoQueNaoExiste` da Aula 11. Os destaques em vermelho foram colocados por nós.

### O que aparece

Execute com o botão verde (**F5**). O Visual Studio volta para a frente e mostra:

![O programa parado na linha 8, com a mensagem da exceção e a janela Locais](img/vs_19_posicao_que_nao_existe.png)

| Número | O que é | O que procurar |
|---|---|---|
| (1) | A linha onde o programa parou | Qual vetor é usado e o que está entre os colchetes: `gols[i]` |
| (2) | O nome e a mensagem da exceção | `IndexOutOfRangeException`: a posição está fora do vetor |
| (3) | A janela **Locais** | `i` vale **4**. `gols` é `{int[4]}`: tem 4 lugares, com posições de 0 a **3** |

A posição 4 não existe. Está descoberto o problema.

Para ver o que há dentro do vetor, clique na **setinha** à esquerda do nome `gols`, na janela Locais: ela abre a lista das posições com os valores.

### O que fazer

1. Leia o nome da exceção e a linha marcada.
2. Na janela Locais, compare o valor da posição com o tamanho do vetor.
3. Clique em **Parar Depuração** (**Shift + F5**), o quadrado vermelho.
4. Corrija e execute de novo.

| Valor da posição | Causa provável | Como corrigir |
|---|---|---|
| Igual ao tamanho do vetor | `<=` na pergunta do `for` | Troque por `<` |
| Igual ao tamanho do vetor | A pessoa digitou o último número, e o programa não tirou 1 | `gols[numero - 1]` |
| Maior que o tamanho, ou menor que 0 | A pessoa digitou um número que não existe | Recuse com um `while` antes de usar |

> **Sem o depurador** (**Ctrl + F5** ou pelo Terminal), a mesma mensagem aparece no console, com o número da linha no fim: `Program.cs:line 8`.

Se o Visual Studio mostrar o botão **Analisar com o Copilot**, você não precisa dele aqui: a mensagem e a janela Locais já respondem.

Para saber mais:

- Microsoft Learn. *Inspecionar e interromper exceções ao depurar*: <https://learn.microsoft.com/pt-br/visualstudio/debugger/exception-helper>. Acesso em: 23 dez. 2026.
- Microsoft Learn. *Classe IndexOutOfRangeException*: <https://learn.microsoft.com/pt-br/dotnet/api/system.indexoutofrangeexception>. Acesso em: 23 dez. 2026.

---

## 17. A linha trocada com a coluna: ler a exceção com dois números (a partir da Aula 12)

Na matriz, cada lugar tem **dois** números: `gols[linha, coluna]`. A exceção é a mesma da seção 16. A diferença é que agora é preciso conferir os dois.

> **Sobre a tela desta seção:** capturada em 23/12/2026, no mesmo Visual Studio 2026 Enterprise das seções anteriores, com o projeto `Exemplo_LinhaTrocada` da Aula 12. Os destaques em vermelho foram colocados por nós.

### O que a tela mostra

![O programa parado na linha 15, com a mensagem da exceção e a janela Locais com a matriz e as duas variáveis](img/vs_20_linha_trocada_com_coluna.png)

| Número | O que é | O que procurar |
|---|---|---|
| (1) | A linha onde o programa parou | O que está em cada lado da vírgula: `gols[rodada, time]` |
| (2) | O nome e a mensagem da exceção | `IndexOutOfRangeException`: um dos dois números está fora da tabela |
| (3) | A janela **Locais** | `gols` é `{int[3, 4]}`: 3 linhas (0 a 2) e 4 colunas (0 a 3). `time` vale **0**, e `rodada` vale **3** |

### Como descobrir

1. Escreva num papel os números no lugar dos nomes: `gols[rodada, time]` vira `gols[3, 0]`.
2. O primeiro número é a **linha**. Existe a linha 3? Não: elas vão de 0 a 2.
3. O segundo é a **coluna**. Existe a coluna 0? Sim.
4. O problema está no primeiro. A linha é o time, e o programa usou a rodada.
5. Pare a depuração (**Shift + F5**) e corrija: `gols[time, rodada]`.

| O número fora da tabela é | Causa provável |
|---|---|
| Igual à quantidade de linhas, e as variáveis estão trocadas | A linha trocada com a coluna |
| Igual à quantidade de linhas ou de colunas, com as variáveis na ordem certa | `<=` na pergunta de um dos laços |
| Maior que a tabela, ou menor que 0 | A pessoa digitou um número que não existe |

> **Quando a tabela é quadrada**, como 3 × 3, a troca não para o programa. Ele mostra os valores no lugar errado, sem avisar. Confira um valor da tela com o da tabela do código.

Para saber mais:

- Microsoft Learn. *O tipo de referência de matriz*, parte da matriz multidimensional: <https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/builtin-types/arrays>. Acesso em: 23 dez. 2026.

---

## 18. Um arquivo dentro do projeto (a partir da Aula 13)

O programa lê um arquivo, como `elenco.csv`. Para o Visual Studio levar esse arquivo até o programa, são dois passos: colocar no projeto e pedir a cópia.

> **Sobre as telas desta seção:** capturadas em 23/12/2026, no mesmo Visual Studio 2026 Enterprise das seções anteriores, com projetos da Aula 13. A janela **Propriedades** aparece como **desenho**, com os nomes dos campos conferidos nesse Visual Studio. Os destaques em vermelho foram colocados por nós.

### Colocar o arquivo no projeto

1. No Explorador de Arquivos, copie o CSV para a pasta do projeto, **ao lado do `Program.cs`**.
2. Volte ao Visual Studio. O arquivo aparece sozinho no **Gerenciador de Soluções** (1).
3. Se não aparecer, use o menu **Projeto > Adicionar Item Existente...** e escolha o arquivo. Se a janela mostrar só arquivos de C\#, troque o filtro para todos os arquivos.
4. Dois cliques no arquivo abrem o texto, para conferir o separador e os campos.

![O arquivo elenco.csv aberto no editor e destacado no Gerenciador de Soluções, ao lado do Program.cs](img/vs_22_csv_no_projeto.png)

### Pedir a cópia

O programa pronto fica em outra pasta, `bin\Debug\net10.0`, e procura o arquivo **lá**.

1. No Gerenciador de Soluções, clique **uma vez** no arquivo.
2. Abra a janela **Propriedades** (**F4**).
3. Em **Copiar para Diretório de Saída** (1), escolha **Copiar sempre**.

<img src="img/desenho_vs_propriedades_copiar.png" alt="Desenho da janela Propriedades: elenco.csv, com Copiar para Diretório de Saída em Copiar sempre" width="430">

| Opção | O que faz | Quando usar |
|---|---|---|
| Não copiar | O arquivo não vai para a pasta do programa | Um arquivo só de anotação |
| **Copiar sempre** | Copia a cada execução | **Nas nossas aulas** |
| Copiar se for mais novo | Copia só se a data do arquivo for mais nova que a da cópia | Arquivos grandes. Cuidado: um arquivo com data mais antiga não substitui o outro |

### Conferir no arquivo do projeto

A escolha fica gravada no arquivo do projeto, o `.csproj`. Para ver, clique uma vez no nome do projeto e use o menu **Projeto > Editar Arquivo do Projeto**. A linha (1) é a que pede a cópia:

![O arquivo do projeto, com a linha CopyToOutputDirectory em Always](img/vs_23_copiar_sempre_no_csproj.png)

Se a janela Propriedades não ajudar, dá para escrever essas linhas direto no `.csproj`, com o nome do seu arquivo, e salvar.

### Quando o programa não acha o arquivo

![O programa parado na linha 4, com a mensagem da FileNotFoundException e o arquivo elenco.csv no Gerenciador de Soluções](img/vs_21_arquivo_nao_encontrado.png)

| Número | O que é | O que procurar |
|---|---|---|
| (1) | A linha onde o programa parou | O nome do arquivo escrito no código: `elenco.cvs` |
| (2) | O nome e a mensagem da exceção | `FileNotFoundException`: arquivo não encontrado. A mensagem mostra a pasta e o nome procurados |
| (3) | O arquivo no Gerenciador de Soluções | O nome verdadeiro: `elenco.csv` |

#### Como descobrir

1. **O nome da mensagem é igual ao do Gerenciador de Soluções, letra por letra?** Se não, corrija o código. Na tela, as letras estão trocadas: `.cvs` e `.csv`.
2. **O nome está igual?** Então falta a cópia: confira o **Copiar sempre**.
3. **A exceção é a `IOException`, com `being used by another process`?** O arquivo está aberto em outro programa, como o Excel. Feche e execute de novo.
4. Antes de corrigir, pare a depuração (**Shift + F5**).

> **O Windows pode esconder o final do nome.** Um arquivo que parece `pontos.csv` pode se chamar `pontos.csv.txt`. No Gerenciador de Soluções, o nome aparece inteiro.

Para saber mais:

- Microsoft Learn. *Janela Propriedades*: <https://learn.microsoft.com/pt-br/visualstudio/ide/properties-window>. Acesso em: 24 dez. 2026.
- Microsoft Learn. *Itens comuns de projeto do MSBuild*, metadado `CopyToOutputDirectory`: <https://learn.microsoft.com/pt-br/visualstudio/msbuild/common-msbuild-project-items>. Acesso em: 24 dez. 2026.
- Microsoft Learn. *Classe FileNotFoundException*: <https://learn.microsoft.com/pt-br/dotnet/api/system.io.filenotfoundexception>. Acesso em: 24 dez. 2026.

---

## 19. Um pacote do NuGet (a partir da Aula 13)

Um **pacote** é uma peça de programa feita por outra pessoa. O **NuGet** é o serviço que guarda e entrega os pacotes do .NET. O exemplo desta seção é o `Newtonsoft.Json`, que transforma dados em texto JSON.

> **Sobre esta seção:** a tela do `.csproj` foi capturada em 24/12/2026. O jeito 2 foi testado com o pacote já guardado no computador e a partir de uma pasta. Baixar da internet e a janela do NuGet (jeito 1, que segue a documentação da Microsoft) ainda precisam ser conferidos no laboratório (PEN-05).

### Antes de instalar: quatro perguntas

| Pergunta | Onde olhar | No exemplo |
|---|---|---|
| O que ele faz? Eu preciso dele? | Na descrição do pacote | Transforma dados em JSON |
| Quem fez? | Autor | James Newton-King |
| Qual é a versão? | Versão | 13.0.4 |
| Qual é a licença? | Licença | MIT |

**Confira o nome, letra por letra.** Existem pacotes com nomes parecidos, e nem todos são confiáveis. Na escola, instale só o que o docente indicar.

### Jeito 1 — Pela janela do Visual Studio

1. Clique uma vez no nome do projeto, no Gerenciador de Soluções.
2. Menu **Projeto > Gerenciar Pacotes do NuGet...**
3. Na guia **Procurar**, digite `Newtonsoft.Json`.
4. Selecione o pacote. Ao lado, confira o autor, a versão e a licença. Escolha a versão **13.0.4**.
5. Clique em **Instalar**. Se o Visual Studio pedir uma confirmação, leia e clique em **Aplicar**.

Para tirar o pacote, use a guia **Instalado**, selecione o pacote e clique em **Desinstalar**.

### Jeito 2 — Pelo Terminal

Na pasta do projeto, onde está o `.csproj`:

| O que fazer | Comando |
|---|---|
| Instalar | `dotnet add package Newtonsoft.Json --version 13.0.4` |
| Ver os pacotes do projeto | `dotnet list package` |
| Tirar | `dotnet remove package Newtonsoft.Json` |

#### Sem internet

O docente entrega uma pasta com o arquivo `newtonsoft.json.13.0.4.nupkg`. No comando, diga onde ela está. Por exemplo, na pasta `C:\LOG\Pacotes`:

```text
dotnet add package Newtonsoft.Json --version 13.0.4 --source C:\LOG\Pacotes
```

### Conferir no arquivo do projeto

A linha (1) aparece no `.csproj`, com o nome e a versão. É por ela que outro computador sabe o que baixar:

![O arquivo do projeto, com a linha PackageReference, o nome Newtonsoft.Json e a versão 13.0.4](img/vs_24_pacote_no_csproj.png)

| O que aparece | Causa provável | Como resolver |
|---|---|---|
| `CS0246`, com o nome do pacote | O `using` está no código, mas o pacote não está no projeto | Instalar o pacote **neste** projeto |
| `CS0103`, "O nome "JsonConvert" não existe no contexto atual" | O pacote está no projeto, mas falta o `using` | `using Newtonsoft.Json;` no começo |

Para saber mais:

- Microsoft Learn. *O que é o NuGet e o que ele faz?*: <https://learn.microsoft.com/pt-br/nuget/what-is-nuget>. Acesso em: 24 dez. 2026.
- Microsoft Learn. *Início Rápido: Instalar e usar um pacote NuGet em Visual Studio (somente Windows)*: <https://learn.microsoft.com/pt-br/nuget/quickstart/install-and-use-a-package-in-visual-studio>. Acesso em: 24 dez. 2026.
- Microsoft Learn. *dotnet package add*: <https://learn.microsoft.com/pt-br/dotnet/core/tools/dotnet-package-add>. Acesso em: 24 dez. 2026.

---

## 20. Onde está o arquivo que o programa gravou (a partir da Aula 14)

O programa grava na pasta em que ele **roda**, e não ao lado do `Program.cs`. No projeto `Exemplo_GravarArquivo`, por exemplo, o arquivo fica aqui:

```text
Exemplo_GravarArquivo
├── Program.cs
└── bin
    └── Debug
        └── net10.0
            └── sumula.txt      <- gravado pelo programa
```

> **Sobre esta seção e a próxima:** os passos seguem a documentação da Microsoft. Elas não têm telas capturadas e ainda precisam ser conferidas no laboratório (PEN-05).

### Jeito 1 — Pelo Visual Studio

1. Execute o programa pelo menos uma vez. Antes disso, o arquivo não existe.
2. No **Gerenciador de Soluções**, clique uma vez no nome do projeto.
3. Na barra de botões do alto dessa janela, clique em **Mostrar Todos os Arquivos**. Aparecem pastas que estavam escondidas.
4. Abra `bin`, `Debug` e `net10.0`. Dois cliques no arquivo abrem o texto.
5. Para esconder essas pastas de novo, clique outra vez no mesmo botão.

### Jeito 2 — Pelo Explorador de Arquivos

1. No Gerenciador de Soluções, clique com o botão direito no nome do projeto e escolha **Abrir Pasta no Explorador de Arquivos**.
2. Abra `bin`, `Debug` e `net10.0`.

| O que acontece | Por quê | O que fazer |
|---|---|---|
| O arquivo não está lá | O programa não chegou à linha que grava, ou o nome no código é outro | Execute até o fim e confira o nome |
| O arquivo está, mas com o texto antigo | Ele ficou aberto desde a execução anterior | Feche e abra de novo |
| O arquivo do projeto não mudou | O programa lê e grava na pasta `net10.0`. O arquivo ao lado do `Program.cs` é o original | É o esperado |

> **E o Git?** A pasta `bin` fica fora dos commits, por causa do `.gitignore` (Guia do Git, seção 10). O relatório é um **resultado**: qualquer pessoa pode gerar outro, executando o programa.

Para saber mais:

- Microsoft Learn. *Saiba mais sobre o Gerenciador de Soluções*: <https://learn.microsoft.com/pt-br/visualstudio/ide/use-solution-explorer>. Acesso em: 24 dez. 2026.
- Microsoft Learn. *Método File.WriteAllLines*: <https://learn.microsoft.com/pt-br/dotnet/api/system.io.file.writealllines>. Acesso em: 24 dez. 2026.

---

## 21. Limpar o código: renomear e extrair método (a partir da Aula 14)

**Refatorar** é melhorar o código sem mudar o que ele faz. O Visual Studio ajuda em duas tarefas.

> **Os atalhos podem ser diferentes**, conforme o perfil de teclado escolhido na instalação. Se um deles não funcionar, use o botão direito do mouse.

### Renomear em todo o programa

1. Clique no nome que vai mudar, em qualquer lugar em que ele apareça. Pode ser uma variável, uma constante ou um método.
2. Tecle **Ctrl + R** e, de novo, **Ctrl + R**. Ou clique com o botão direito e escolha **Renomear**.
3. Digite o nome novo. Todos os lugares mudam juntos.
4. Tecle **Enter** para confirmar.
5. Execute. A tela precisa continuar igual.

Se o nome já existir no programa, o Visual Studio avisa que há um conflito. Escolha outro.

| Trocar à mão | Renomear |
|---|---|
| Fácil esquecer um lugar: aparece o `CS0103` | Troca todos |
| O **Localizar e Substituir** troca também pedaços de outras palavras | Troca só aquele nome |

### Extrair um método (para conhecer)

O Visual Studio também transforma um pedaço de código em método.

1. Selecione as linhas.
2. Tecle **Ctrl + R** e, em seguida, **Ctrl + M**. Ou use **Ctrl + .** e escolha **Extrair Método**.
3. Digite o nome do método e tecle **Enter**.

O Visual Studio escolhe os parâmetros e o tipo da resposta. **Leia o que ele fez** antes de aceitar. Na Aula 14, você escreve os métodos à mão, para entender cada parte.

### Arrumar a margem

Depois de colocar ou tirar chaves, tecle **Ctrl + K** e, em seguida, **Ctrl + D**. O documento inteiro fica alinhado. Se a margem ficar estranha, falta ou sobra uma chave.

Para saber mais:

- Microsoft Learn. *Renomear e mover refatorações*: <https://learn.microsoft.com/pt-br/visualstudio/ide/reference/rename>. Acesso em: 24 dez. 2026.
- Microsoft Learn. *Extrair e refatorações embutidas*: <https://learn.microsoft.com/pt-br/visualstudio/ide/reference/extract-method>. Acesso em: 24 dez. 2026.

---

## 22. Escrever o README (a partir da Aula 15)

O `README.md` é um arquivo de texto com sinais de Markdown. O Visual Studio abre, colore e mostra como a página vai ficar.

> **Sobre esta seção:** a tela foi capturada em 24/12/2026, com o modelo da Aula 15. O painel que abre depois de clicar em **Versão prévia** não foi capturado e precisa ser conferido no laboratório (PEN-05).

1. Copie o `README.md` da pasta `Modelo_README` para a pasta **de fora** do projeto, a mesma da pasta `.git`.
2. No Visual Studio, use **Arquivo > Abrir > Arquivo** e escolha o `README.md`. Arrastar o arquivo para o editor também funciona.

<img src="img/vs_25_readme_modelo.png" alt="O modelo do README no editor do Visual Studio, com o botão Versão prévia (1) no alto" width="430">

3. Troque o texto do modelo pelo do seu projeto. Os títulos ficam coloridos.
4. Clique em **Versão prévia** (1) para ver a página montada ao lado do texto. Clique de novo para fechar.
5. Salve com **Ctrl + S**.

| Problema | O que fazer |
|---|---|
| O título aparece com o `#` na frente | Falta o espaço depois do sinal: `# Placar` |
| A lista aparece numa linha só | Falta uma linha em branco antes dela |
| A tela do programa perdeu os espaços | Ela precisa ficar entre as duas linhas com três sinais de crase |
| O arquivo não aparece no Gerenciador de Soluções | Está certo: ele fica fora do projeto. Abra pelo menu **Arquivo** |

---

## 23. Localizar um valor no código (a partir da Aula 16)

Serve para achar números mágicos: um valor solto, repetido em vários lugares.

> **Sobre esta seção:** a busca no projeto inteiro foi executada no Visual Studio 2026 em 24/12/2026. As janelas não foram fotografadas: a posição dos botões precisa ser conferida no laboratório (PEN-05).

### No arquivo aberto

1. Tecle **Ctrl + F**. Uma caixa pequena abre no canto do editor.
2. Digite o valor. Exemplo: `70`.
3. O Visual Studio marca todos os lugares. **Enter** vai para o próximo; **Esc** fecha a caixa.

### No projeto inteiro

1. Tecle **Ctrl + Shift + F** (**Localizar nos Arquivos**).
2. Digite o valor e clique em **Localizar Tudo**.
3. A lista mostra o arquivo e a linha de cada lugar. Um clique duplo leva até lá.

### Como ler o resultado

| O que você achou | O que quer dizer |
|---|---|
| Só a linha da constante, como `const int TemperaturaDeAlerta = 70;` | Está certo: o valor tem nome e mora num lugar só |
| O valor também numa conta ou num `if` | É um número mágico: troque pelo nome da constante |
| O valor dentro de outro número, como o `70` de `700` | Não é o que você procura: ignore |

**Não use Substituir Tudo** para trocar o número pela constante: ele troca também a própria linha da constante. Troque um por um e execute.

Para saber mais:

- Microsoft Learn. *Localizar e substituir texto*: <https://learn.microsoft.com/pt-br/visualstudio/ide/finding-and-replacing-text>. Acesso em: 24 dez. 2026.

---

## Para saber mais

- Microsoft Learn. *Tutorial: Criar um aplicativo de console em C# simples no Visual Studio (parte 1 de 2)*: <https://learn.microsoft.com/pt-br/visualstudio/get-started/csharp/tutorial-console>. Acesso em: 18 dez. 2026.
- Microsoft Learn. *Instalar o Visual Studio e escolher seus recursos preferenciais*: <https://learn.microsoft.com/pt-br/visualstudio/install/install-visual-studio>. Acesso em: 18 dez. 2026.
- Microsoft Learn. *O modelo de aplicativo de console do C# gera instruções de nível superior*: <https://learn.microsoft.com/pt-br/dotnet/core/tutorials/top-level-templates>. Acesso em: 18 dez. 2026.
- Microsoft Learn. *dotnet new* e *dotnet run* (referência dos comandos): <https://learn.microsoft.com/pt-br/dotnet/core/tools/dotnet-new> e <https://learn.microsoft.com/pt-br/dotnet/core/tools/dotnet-run>. Acesso em: 18 dez. 2026.
- Microsoft Learn. *Erro do compilador CS1002* e *Erro do compilador CS0117*: <https://learn.microsoft.com/pt-br/dotnet/csharp/misc/cs1002> e <https://learn.microsoft.com/pt-br/dotnet/csharp/misc/cs0117>. Acesso em: 18 dez. 2026.
