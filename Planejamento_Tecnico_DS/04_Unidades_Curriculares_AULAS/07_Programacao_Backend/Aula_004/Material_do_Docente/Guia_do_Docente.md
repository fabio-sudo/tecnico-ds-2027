# Guia do docente — tutorial para aplicar a Aula 4 (BE-A004) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_004.md`;
> - retomada, lista V1 a V6 e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_004.md`;
> - guias das ferramentas, os mesmos de Lógica: Visual Studio, seções 9, 10 e 16; Git, seções 20 e 23;
> - criar pasta e classe no Visual Studio: Material Teórico, seção 11;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (52 slides).
>
> **Sobre as telas.** As imagens do Visual Studio são capturas reais de 25/12/2026. As saídas do console e do Git aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 12 | 1-5 | A prensa que sumiu da conta | O problema do texto livre | Projetor; pastas | Ter a pasta `BE\Aula04` com os arquivos |
| E2 | 21 | 6-10 | **Atividade 1** — Quem joga no gol?; ajuste da Aula 3 | Retomada: ler, gravar e conferir | Papel; **Visual Studio** | Achar o `"gol"` que não entrou na conta |
| E3 | 22 | 11-15 | **Atividade 2** — O quadro de missões | Lista fechada; dois motivos para recusar | **Quadro, cartões, regras e pedidos de papel** | Separar o lugar que não existe da hora errada |
| E4 | 34 | 16-25 | **Atividade 3** — A lista fechada | `enum`: escrever, usar e mostrar | **Visual Studio** | O programa não aceita mais "Batata" |
| — | 15 | 26 | Intervalo | — | — | — |
| E5 | 40 | 27-36 | Demonstração; **Atividade 4** — O quadro, no código e nas gavetas | Ficha dentro da ficha; hora certa; um arquivo para cada classe | **Visual Studio** | Duas pastas, e a tela igual à de antes |
| E6 | 78 | 37-48 | **Atividade 5** — A ordem de serviço | A segunda classe do cadastro e o projeto organizado | **Visual Studio**; **Terminal**; **GitHub** | Três ordens na tela, cinco testes e três commits |
| E7 | 18 | 49-52 | Fechamento | O nome que ficou registrado | Projetor; semáforo | Dizer por que o nome precisa ser verdadeiro |

Soma: 12 + 21 + 22 + 34 + 40 + 78 + 18 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Uma frase para repetir o dia todo:** "está na lista? e a hora é essa?".

**O caminho da aula.** Cada ideia aparece no papel, no treino e só depois na oficina:

| Etapa | O que entra de novo | Onde volta no desafio |
|---|---|---|
| AT01 | Nada: é retomada | Perceber que um texto errado passa sem aviso |
| AT02 | O lugar que não existe; a hora errada | Partes A e D; casos 10 a 13 |
| AT03 | `enum`; trocar o tipo; ler os erros | Partes B e D |
| AT04 | Ficha dentro da ficha; recusa fora de hora; pasta, `namespace`, `using`, `public` | Partes C e D |

**O que não entra hoje:** o nome dos relacionamentos (Aula 5), `switch`, `List` e números dentro da lista fechada. Se alguém perguntar por `switch`, diga que existe e que o `if` com `else if` resolve com o que a turma já conhece.

---

## 2. Antes da aula

### Uma semana antes

- [ ] Ler os ajustes da Aula 3 (Critérios da Aula 3, seção 9) e separar quem ainda não terminou a Parte D ou não enviou o projeto ao GitHub.
- [ ] Conferir se os horários combinados para a BE-NP1a estão funcionando. A devolutiva é na próxima aula.
- [ ] Combinar com cada aluno que precisa de adequação o que vai ser usado (Plano de Aula, seção B, "Adequações").

### Um dia antes

- [ ] Fazer a AT03, a AT04 e a AT05 num computador do laboratório, do começo ao fim (PEN-05).
- [ ] No mesmo computador, **criar uma pasta e uma classe pelo menu**, como na seção 11 do Material Teórico. Olhe se o arquivo novo vem com `namespace` e com `public class`. Se vier `internal class`, avise a turma: "troque por `public`".
- [ ] Imprimir o material da AT02: `../Atividades/Cartas_O_Quadro_de_Missoes_AT02.pdf`, 3 páginas A4 por grupo. **Página 1** (deitada): o quadro. **Página 2:** os quatro cartões e as regras. **Página 3:** os dez pedidos. Recorte, empilhe os pedidos na ordem, com o 1 em cima, e prenda com um clipe.
- [ ] Imprimir, por aluno: a AT01, a AT03, a AT04, a AT05 e o semáforo. Por grupo: a AT02. Separe algumas cópias da AT06 e da AT07.
- [ ] Compactar `Codigo_Fonte` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Contar os vermelhos do semáforo da Aula 3 e escolher a frase para retomar na E1.
- [ ] Conferir as anotações dos slides: as **respostas das atividades** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`.

<img src="../Atividades/img/cartas_at02.png" alt="O quadro com três lugares, os quatro cartões de missão, as regras e os dez pedidos numerados" width="460">

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: copiar `AT03_ListaFechada`, `AT04_QuadroDeMissoes`, `Demonstracao_ShowNumArquivoSo` e `Exemplo_ShowOrganizado` para uma pasta sua, abrir o Visual Studio e aumentar a fonte (**Ctrl** e a roda do mouse).
- [ ] Deixar os dois projetos do festival abertos, cada um numa janela.
- [ ] Deixar `PontoDePartida_Aula3/SA1_CadastroDaOficina` num pen drive ou na pasta da rede, para quem perdeu o projeto da Aula 3.
- [ ] Deixar `Gabaritos/Codigo/SA1_CadastroDaOficina_aula04` numa pasta sua, **fechado**.
- [ ] Deixar o quadro, os cartões e os pedidos nas mesas, virados para baixo.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT03, a AT04 e a AT05 | 1h50 | 30 min |
| Imprimir e recortar o quadro e os cartões; imprimir o caderno | 25 min | 5 min |
| Depois da aula: semáforo e registro | cerca de 2 min por aluno | o mesmo |
| Conferir a BE-NP1a, nesta aula e na próxima | cerca de 3 min por aluno | o mesmo |

---

## 3. Passo a passo da aula

### E1 — A prensa que sumiu da conta (12 min · slides 1 a 5)

1. **O caminho de hoje (2 min · slides 1 e 2).** Leitura rápida. Aproveite e retome **a frase do semáforo com mais vermelhos**, em um minuto.
2. **A história (4 min · slides 3 e 4).** A tela diz que a PRENSA-08 está em manutenção. A última linha conta: `Em manutenção: 0`. Pergunte: "quem está errado, a tela ou a conta?". Espere. Alguém vai achar o til. No slide 4, os dois textos aparecem juntos. "O programa avisou?" Não.
3. **As pastas (6 min · slide 5).** `BE\Aula04`, com os arquivos do `.zip`. O projeto da oficina **não** é copiado: continua em `BE\SA1_CadastroDaOficina`.

### E2 — O que ficou da Aula 3 (21 min · slides 6 a 10)

#### Atividade 1 — Quem joga no gol? (AT01 · 13 min · slides 6 a 9)

| | |
|---|---|
| **O que vai ser ensinado** | Nada novo. É a retomada: quem lê, quem grava, o construtor que confere |
| **Ferramenta** | Papel por 8 minutos; depois, o Visual Studio |
| **O que esperar do aluno** | As respostas escritas antes de executar e corrigidas com outra cor |

1. **Papel (8 min · slides 7 e 8).** **Não vale nota.** Silêncio. Passe pelas mesas sem corrigir.
2. **Tela (5 min · slide 9).** Cada um executa e corrige.
3. **Conte as mãos** e use a tabela da seção 2 dos Critérios.
4. **A ponte.** Termine pela pergunta 6. O construtor recusa a camisa 0, mas aceita a posição "Batata". "Como a gente ensina ao programa que só existem quatro posições?" Guarde as respostas para a AT03.

| Pergunta | Resposta | O erro mais comum |
|---|---|---|
| 1 | Ler: todo mundo. Gravar: só a ficha. A palavra é `private` | Achar que `private` esconde o dado de quem lê |
| 2 | `12 - Caio: gol`, com o `g` minúsculo; `No gol: 1` | Escrever `Gol` e `No gol: 2` |
| 3 | De verdade 2; o programa diz 1 | Confiar na tela |
| 4 | O texto do Caio é `"gol"` | Culpar o `if` ou o laço |
| 5 | Recusa: `Camisa inválida: 0. Use de 1 a 99.` | Achar que a linha não compila |
| 6 | Aceita | Achar que o construtor confere tudo |

#### O seu ajuste da Aula 3 (8 min · slide 10)

Cada um abre o próprio `SA1_CadastroDaOficina` e faz **um** ajuste: o que você anotou na Aula 3. Quem não tinha terminado a Parte D termina agora. Quem não enviou o projeto ao GitHub envia agora. Quem está sem o projeto recebe o ponto de partida.

**Combine:** aos 8 minutos, para. O projeto precisa **executar** com a tela da Aula 3. Quem mudou alguma linha grava um commit. Quem não chegou lá usa o ponto de partida no desafio.

### E3 — O quadro de missões (22 min · slides 11 a 15)

#### Atividade 2 — O quadro de missões (AT02 · 15 min · slides 11 a 13)

| | |
|---|---|
| **O que vai ser ensinado** | Os dois motivos para recusar: o lugar não existe ou a hora está errada |
| **Ferramenta** | O quadro, os cartões, as regras e os pedidos de papel. Sem computador |
| **O que esperar do aluno** | Olhar **onde o cartão está** antes de responder |

1. **Combinar (2 min · slide 12).** Um cuida do quadro, um das regras, dois leem os pedidos. Em trio, só um lê. Os quatro cartões começam em **Disponível**. As regras são lidas em voz alta, uma vez.
2. **Demonstre uma vez**, com o pedido 1: *Comece "Resgatar o gato"*. "Onde está o cartão?" Em Disponível. "Pode começar?" Pode. O cartão anda.
3. **Os pedidos (9 min · slide 13).** Um por vez, na ordem. No pedido 6, os papéis trocam. **Não conte quantos são recusados.**
4. **Conversa no grupo (4 min).** As duas perguntas do fim. Ouça dois grupos.

| Pedido | O que costuma acontecer | O que perguntar |
|---|---|---|
| 2, *Termine "Abrir o portão"* | O grupo aceita, porque Concluída existe | "Alguém começou essa missão?" |
| 4, *"Quase pronta"* | Alguém quer desenhar mais uma coluna | "Quem decide que lugares o quadro tem?" |
| 6, *Comece "Resgatar o gato"* | Dúvida: pode fazer de novo? | "Leia a regra: de onde ele pode sair?" |
| 10, *Quantas estão em andamento?* | O grupo procura um cartão para mover | "Ele quer mudar alguma coisa ou só olhar?" |

**No fim:** gato e portão em Concluída, mapa em Em andamento, dragão em Disponível. O lugar não existe: 4 e 8. A hora está errada: 2 e 6.

#### Dar nome às coisas (7 min · slides 14 e 15)

1. **Aberta ou fechada (4 min · slide 14).** À esquerda, o texto: aceita `Gol`, `gol`, `goleiro` e `Batata`. À direita, a lista: só o que está escrito nela. O quadro de papel é uma lista fechada de três lugares.
2. **Do papel para o código (3 min · slide 15).** "Quase pronta" não existe na lista: o programa nem começa. Terminar o que não começou: o lugar existe, a hora é que está errada, e quem recusa é a **ficha**, com o programa andando.

<img src="../img/quadro_e_codigo.png" alt="O quadro de missões com três colunas e, ao lado, a lista StatusDaMissao com os mesmos três valores" width="520">

### E4 — A lista fechada no código (34 min · slides 16 a 25)

#### Do quadro ao código (7 min · slides 16 a 18)

1. **As partes da lista (3 min · slide 16).** A palavra `enum`, o nome, no singular, e os valores separados por **vírgula**. Sem aspas, sem acento, sem espaço. A turma vai querer pôr ponto e vírgula: aponte a vírgula.
2. **Onde ela entra (2 min · slide 17).** O nome da lista vira o **tipo** do dado, no lugar de `string`. Para escolher um valor: o nome da lista, um ponto, o valor.
3. **O nome e o texto (2 min · slide 18).** O açaí: no código, `Medio`; para quem compra, "500 ml". Um método olha a lista e responde o texto.

<img src="../img/partes_da_lista.png" alt="A lista PosicaoEmCampo com as partes numeradas: enum, o nome, os valores e as vírgulas" width="540">

#### Atividade 3 — A lista fechada (AT03 · 27 min · slides 19 a 25)

| | |
|---|---|
| **O que vai ser ensinado** | Trocar um texto por uma lista e usar os erros como lista de tarefas |
| **Ferramenta** | Visual Studio, com o projeto `AT03_ListaFechada` |
| **O que esperar do aluno** | Não se assustar com seis erros e corrigir um por vez |

**Escreva junto, no projetor.** Só avance quando a maioria tiver a tela do passo.

1. **Passo 1, piore de propósito (3 min · slide 20).** A Bia passa a jogar na posição "Batata". Ninguém reclama. É a última vez que isso funciona.
2. **Passo 2, escreva a lista (8 min · slide 21).** A lista fica **acima** de `class Jogador`, depois do programa. Depois, o tipo muda em três lugares: a propriedade, o construtor e o `MudarPosicao`. Avise antes: vão aparecer **seis erros**, e é o que a gente quer. O Visual Studio achou sozinho todos os lugares que usavam texto.
3. **Passo 3, escolha da lista (9 min · slide 22).** Digite `PosicaoEmCampo.` e pare no ponto: as quatro opções aparecem. Peça para a turma **escolher** com as setas e o **Tab**, em vez de digitar. A cada linha corrigida, um erro some. No fim, `No gol: 2`.
4. **Passo 4, ataque a lista (4 min · slide 23).** `PosicaoEmCampo.Batata`. Não execute: leia a mensagem. O erro apareceu **antes** de o programa existir.

![O Visual Studio marca PosicaoEmCampo.Batata em vermelho e mostra o CS0117 na Lista de Erros](../img/vs_fora_da_lista.png)

5. **Passo 5, uma posição nova (3 min · slide 24).** `Lateral` entra na lista, com a vírgula. A classe não muda nenhuma linha.

#### Erros que vão aparecer

| O que aparece | Causa | Pergunta |
|---|---|---|
| CS1003, `"," esperado` | Ponto e vírgula entre os valores, vírgula esquecida ou espaço no nome | "Que sinal separa os valores?" |
| CS1001, `Identificador esperado` | Aspas na lista | "A lista tem textos ou nomes?" |
| CS8803 | A lista ficou no começo do arquivo | "O que vem primeiro: o programa ou os moldes?" |
| CS0029, dentro da classe | Trocou só a propriedade; faltam o construtor e o método | "O que a classe recebe: texto ou valor da lista?" |
| CS0103, `Meio` | Faltou o nome da lista | "De qual lista é esse Meio?" |
| CS0117 | Letra trocada: `meio` | "Como está escrito na lista?" |
| CS0019 | O `if` ainda compara com `"Gol"` | "Você compara a lista com texto?" |

Deixe o slide 25 na tela enquanto a turma trabalha. A lista completa, com as situações testadas, está no Gabarito, seção 8.

### Intervalo (15 min · slide 26)

### E5 — A hora certa e as gavetas (40 min · slides 27 a 36)

#### Três ideias e uma demonstração (10 min · slides 27 a 31)

1. **Uma ficha dentro da outra (3 min · slide 27).** A missão não guarda o nome da Lia: guarda a **ficha** da Lia. Leia `gato.Heroi.Nome` em voz alta: "da missão, vá à pessoa; da pessoa, vá ao nome". Se a ficha da Lia mudar, a missão já mostra a mudança.
2. **A hora certa (2 min · slide 28).** O caminho tem duas setas. Cada seta é um método, e cada método pergunta: "você está no lugar de onde essa seta sai?". O aviso é novo: `InvalidOperationException`, a hora está errada.

3. **A gaveta e o endereço (2 min · slides 29 e 30).** Uma gaveta, uma pasta. Um arquivo, uma classe. O `namespace` é o endereço, o `using` abre a gaveta, o `public` deixa os outros enxergarem. Diga a palavra da ementa: **pacote**.
4. **Demonstração — O festival num arquivo só (3 min · slide 31).** Só o docente faz:
    - mostre o `Demonstracao_ShowNumArquivoSo`: "onde está a classe `Show`?". Role a tela até achar;
    - mude para a janela do `Exemplo_ShowOrganizado`: "e agora?". O nome do arquivo responde;
    - execute os dois. A tela é a mesma:

```text
19h - Nota Sete (samba): Encerrado
21h - Os Parafusos (rock): No palco
23h - Nota Sete (samba): Marcado
```

5. **Se sobrar um minuto,** apague a primeira linha do `Program.cs` organizado (`using Exemplo_ShowOrganizado.Bandas;`), mostre o CS0246 e desfaça com **Ctrl + Z**.

#### Atividade 4 — O quadro de missões, no código e nas gavetas (AT04 · 30 min · slides 32 a 36)

| | |
|---|---|
| **O que vai ser ensinado** | Recusar fora de hora e levar cada classe para o próprio arquivo |
| **Ferramenta** | Visual Studio, com o projeto `AT04_QuadroDeMissoes` |
| **O que esperar do aluno** | Escrever a recusa do `Concluir` olhando o `Iniciar`; fazer a segunda gaveta sozinho |

1. **Parte A (5 min · slide 33).** Todos executam. O portão está Concluída, e ninguém começou. É o pedido 2 da dinâmica: no papel, a turma recusou; no código, passou.
2. **Parte B (9 min · slide 34).** O `Iniciar` já confere e serve de modelo. A turma escreve o `if` do `Concluir`. O programa vai **parar**, com a mensagem dela. **Shift + F5**, apagar a linha `portao.Concluir();` e executar.
3. **Parte C, a primeira gaveta (8 min · slide 35).** Faça **junto**, passo a passo, com `Personagem`:

| Passo | O que fazer | Onde a turma erra |
|---|---|---|
| 1 | Botão direito no **projeto** > **Adicionar** > **Nova Pasta**: `Personagens` | Clicar na solução, e não no projeto |
| 2 | Botão direito na **pasta** > **Adicionar** > **Classe...**: `Personagem.cs` | Criar o arquivo fora da pasta |
| 3 | No `Program.cs`, recortar a classe inteira (**Ctrl + X**) | Deixar uma chave para trás, ou copiar em vez de recortar |
| 4 | No arquivo novo, selecionar a classe vazia e colar **no lugar** | Colar dentro da classe vazia |
| 5 | Escrever `public` antes de `class` | Esquecer |
| 6 | Ler o erro no `Program.cs`: falta uma diretiva `using` | Achar que estragou o programa |
| 7 | `using AT04_QuadroDeMissoes.Personagens;` na primeira linha | Escrever `Personagem`, o nome da classe |

![O Visual Studio com as linhas de Personagem em vermelho e o CS0246 na Lista de Erros](../img/vs_falta_o_using.png)

4. **Parte C, a segunda gaveta (8 min · slide 36).** Agora é o aluno: a pasta `Missoes`, com a lista e a classe. A dica que mais ajuda: o `Missao.cs` **também** precisa de um `using`, porque a missão guarda uma pessoa. No arquivo da lista, `class` vira `enum`.

<img src="../img/vs_gavetas.png" alt="O Visual Studio com o arquivo StatusDaMissao.cs e, no Gerenciador de Soluções, as pastas Missoes e Personagens" width="560">

**Uma dica de organização:** peça para executar depois de **cada** arquivo. Quem leva tudo de uma vez não sabe qual passo falhou.

**Se o nome do projeto for outro.** O `namespace` começa com o nome do projeto. Quem copiou o projeto com outro nome terá outro começo, e o `using` precisa ser igual ao `namespace`. Está certo assim.

### E6 — A ordem de serviço (78 min · slides 37 a 48)

#### Antes do desafio (5 min · slides 37 a 39)

1. **A ordem 102 (2 min · slide 37).** Na planilha, ela está Concluída, e a coluna do técnico está vazia. "Quem trocou a correia?" Ninguém sabe. O supervisor mandou reabrir e refazer a conferência.
2. **O caminho da ordem (2 min · slide 38).** Aberta, Em andamento, Concluída. Para começar, é preciso dizer **quem**. É a novidade em relação ao quadro de missões.

<img src="../img/caminho_do_status.png" alt="Aberta, Em andamento e Concluída ligados pelas setas Iniciar(tecnico) e Concluir, com o atalho proibido de Aberta direto para Concluída" width="540">

3. **O mesmo caminho do treino (1 min · slide 39).** Deixe o `Exemplo_ShowOrganizado` aberto no projetor durante o desafio.

#### Atividade 5 — A ordem de serviço (AT05 · 73 min · slides 40 a 48)

| | |
|---|---|
| **O que vai ser ensinado** | Criar a segunda classe do cadastro, com o status protegido, e organizar o projeto |
| **Ferramenta** | Visual Studio, Terminal e GitHub |
| **O que esperar do aluno** | Duas pastas, quatro arquivos novos, cinco testes anotados e três commits |

| Quando | Parte | O que fazer |
|---|---|---|
| 0 a 6 min | A — o tipo de cada dado, no papel (slide 41) | A pergunta que importa é a 1: a ordem guarda o nome ou a **ficha** da máquina? |
| 6 a 20 min | B — o status da máquina vira lista (slide 42) | É a AT03 de novo. A tela **não pode mudar**: se aparecer `EmManutencao`, falta o `DescreverStatus` no programa. Primeiro commit. |
| 20 a 33 min | C — a primeira gaveta da oficina (slide 43) | É a AT04 de novo. A `Maquina` tem uma constante e um construtor: recortar a classe **inteira**. Segundo commit. |
| 33 a 57 min | D — a ordem de serviço (slides 44 e 45) | É a parte mais longa. Quem ainda está na Parte B aos 30 min recebe a AT07. O bloco do programa é copiado do arquivo `AT05_BlocoDasOrdens.txt`. |
| 57 a 73 min | E — testes, commit e envio (slides 46 a 48) | V1 a V6 com cada aluno. Comece por quem terminou antes. |

**Cuidado com o arquivo do bloco.** O `AT05_BlocoDasOrdens.txt` abre com dois cliques, no Bloco de Notas. O aluno copia tudo e cola no **fim** do `Program.cs`. Quem digita gasta dez minutos à toa.

**Onde os testes são escritos.** Cada linha da tabela vai **depois** de `ordem102.Iniciar("Davi Reis");`, uma por vez. Executar, anotar, apagar. O caso 10 não compila: é o esperado.

**O caso 11 merece uma parada.** É a história da planilha. Peça para um aluno ler a mensagem em voz alta: `A ordem 103 está Aberta. Só uma ordem Em andamento pode ser concluída.`

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Apareceu `EmManutencao` na tela" | "Quem sabe o texto com acento? O programa chamou esse método?" |
| "Tudo ficou vermelho depois que levei a classe" | "Você abriu a gaveta? Em que linha fica o `using`?" |
| "O erro está no `OrdemDeServico.cs`, e não no programa" | "A ordem guarda uma máquina. Em que gaveta mora a máquina?" |
| "Acessibilidade inconsistente" | "As outras gavetas enxergam essa classe? E essa lista?" |
| "O computador diz que não converte `string` para `Maquina`" | "A ordem quer o nome ou a ficha?" |
| "A ordem 101 deu erro no `Concluir`" | "Leia a mensagem. O sinal do `if` é igual ou diferente?" |
| "Escrevi a recusa e a ordem sem técnico ainda passa" | "O `if` pergunta antes ou depois de guardar?" |
| "Apareceu um aviso verde no `Tecnico`" | "Quanto vale o técnico antes de alguém pegar o serviço?" |
| "Posso criar a situação Cancelada?" | "Pode. De onde se chega a ela? Quem conta isso ao supervisor?" |

**Quem não vai terminar.** A Parte C pronta já mostra muito: o status em lista fechada e o projeto na primeira gaveta. Grave o commit com o que está funcionando. A Parte D é a primeira coisa da Aula 5.

**Código limpo (BE-CT03).** Anote quem põe cada lista no próprio arquivo, quem deixa o texto com acento num lugar só e quem apaga as linhas de teste. É a terceira observação. Ainda **não há nível**.

**Se alguém perguntar "a máquina não deveria ir para manutenção quando a ordem começa?",** elogie e escreva no quadro. É uma boa regra, e a AT06 mostra como uma ficha pede licença à outra. Não é para hoje.

#### Os três commits e o envio

A turma já tem o repositório desde a Aula 3. Hoje é só o ciclo de todo dia (Guia do Git, seção 23). O ponto do `git add .` é importante: ele leva as **pastas novas** junto. A resposta esperada:

```text
> git log --oneline
2de9746 OrdemDeServico com status em lista fechada e técnico obrigatório
8f352a1 Maquina e StatusDaMaquina em arquivos próprios, na pasta Maquinas
4576bfb Maquina: o status agora é uma lista fechada
9b13019 Maquina recusa limite e leitura fora da faixa do sensor
b8a3365 Maquina: só a própria classe grava os dados
e960864 Maquina registra leitura, calcula a situação e muda o status
4934ee1 Construtor da classe Maquina: nenhuma ficha nasce em branco
b11c7a0 Cadastro com a classe Maquina e três objetos
abb08ea Programa antigo da oficina: um vetor para cada coluna
```

Os códigos mudam em cada computador. **Sem internet?** Os commits bastam para hoje. O envio é a primeira coisa da Aula 5, e o item V6 atende se o envio foi combinado.

**Quem recebeu o ponto de partida** não tem repositório na pasta. Antes da Parte B: `git init`, `dotnet new gitignore`, o nome e o e-mail com `git config` e um commit do que recebeu. O primeiro envio está no Guia do Git, seções 21 e 22.

**Enquanto a turma trabalha,** veja a BE-NP1a de quem já terminou: 3 min por aluno, com a lista N1 a N6.

**Quem terminar antes** faz a AT06: a Lia em dois lugares.

### E7 — Fechamento (18 min · slides 49 a 52)

1. **Quem fez o serviço? (6 min · slide 49).** A PRENSA-02 travou de novo. A ordem 101 diz "Carla Dias": dá para perguntar o que ela encontrou. Agora a pergunta difícil: "o Davi fez o serviço e escreveu o nome da Carla. O programa percebe?". Não. "Quem pode se machucar com isso?" O programa garante que **existe** um nome. A verdade do nome é com as pessoas. Apresente a palavra **rastreabilidade**. Não julgue as respostas: peça para dizerem **para quem** o nome serve.
2. **O que fica de hoje (3 min · slide 50).** A turma completa cada linha antes de você ler.
3. **Semáforo (4 min · slide 51).** Individual, no papel. Recolha.
4. **Próxima aula (5 min · slide 52).** O projeto agora tem duas classes, duas listas e duas pastas. Na Aula 5, a turma desenha tudo isso numa página: o **diagrama de classes**. Peça para **anotar o que trazer**: o projeto e o desenho da BE-NP1a. Pergunte quem ainda precisa de computador e confirme o horário combinado.

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O projeto da Aula 3 não está no computador | O aluno usou outra máquina, ou a pasta foi apagada | Baixar do repositório dele (Guia do Git, seção 25) ou entregar o `PontoDePartida_Aula3/SA1_CadastroDaOficina` |
| O menu do botão direito não tem **Classe...** | O clique foi na solução, e não no projeto ou na pasta | Clicar no nome do projeto, que tem o ícone do C\# |
| O arquivo novo veio com `internal class` | Outra versão do Visual Studio | Trocar por `public class` |
| O arquivo novo veio com `namespace` sem chaves | A forma curta, configurada no computador | Funciona igual: `namespace Projeto.Pasta;`, e a classe logo abaixo |
| O arquivo ficou fora da pasta | A classe foi criada com o projeto selecionado | Arrastar para a pasta e corrigir o `namespace` à mão |
| O Visual Studio pergunta se quer continuar com a última compilação | Há um erro no código. No caso 10, é o esperado | Responder **Não** e ler a **Lista de Erros** |
| O programa ficou parado na linha amarela | Uma recusa interrompeu a execução | **Shift + F5** para parar; só depois mudar o código |
| Os acentos do bloco copiado saíram trocados | O arquivo foi aberto num programa antigo | Abrir de novo com o Bloco de Notas |
| CS0101 e CS8802 em um projeto que estava certo | O aluno copiou um projeto para **dentro** de outro | Mover a pasta: cada projeto fica ao lado do outro, dentro de `Aula04` |
| O computador não abre o GitHub | Rede da escola ou bloqueio | Ficar com os commits e combinar o envio |

---

## 5. Registro depois da aula

- Anote na tabela dos Critérios, seção 9: quais itens V1 a V6 ficaram "sim" e quem já mostrou a BE-NP1a.
- Escreva **um** ajuste por aluno. Ele volta no começo da Aula 5.
- Conte os vermelhos de cada frase do semáforo: a Aula 5 começa pela frase com mais vermelhos.
- Anote quantos fizeram a segunda gaveta sem ajuda. É a melhor pista de quem vai bem nas Partes C e D do desafio.
- Anote o que viu de código limpo, sem nível, e as situações novas que a turma criou, como Cancelada.
- Anote os tempos reais da Parte C da AT04 e da Parte D da AT05: são os que mais podem variar.
