# Guia do docente — tutorial para aplicar a Aula 12 (BE-A012) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_012.md`;
> - critérios, rubricas, casos de dúvida e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_012.md`;
> - guias das ferramentas, os mesmos de Lógica: Visual Studio, seções 9, 10 e 22; draw.io, seções 8 e 9; Git, seções 23, 24, 27 e 38;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (49 slides).
>
> **Sobre as telas.** As imagens do draw.io são capturas reais de 26/12/2026. As saídas do console e do Git aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 12 | 1-4 | O dia da entrega | A pergunta que ficou vermelha; o projeto aberto nos dois computadores | **Terminal**; **Visual Studio** | A oficina funcionando antes de começar |
| E2 | 18 | 5-13 | **Atividade 1** — Quantos arquivos mudam? | Um tipo novo não mexe no que já funciona | Papel; demonstração | Dizer o nome dos arquivos antes de digitar |
| E3 | 60 | 14-21 | **Atividade 2** — Prova prática da SA2, em dupla | Avaliação dos cinco critérios | **Visual Studio**; **draw.io**; **Terminal**; **GitHub** | O equipamento surpresa dentro do sistema, e cada pessoa explicando |
| E4 | 28 | 22-26 | **Atividade 3** — Dois minutos de oficina | Mostrar, provar e contar | Projetor | As duas pessoas falam |
| — | 15 | 27 | Intervalo | — | — | — |
| E5 | 77 | 28-36 | Autoavaliação; **Atividade 4** — O meu roteiro; **Atividade 5** — A vitrine | Refazer o que ficou aberto; escrever o README | Papel; **Visual Studio**; **draw.io** | Um critério recuperado e explicado; ou a página do projeto pronta |
| E6 | 30 | 37-49 | Correção e fechamento do semestre | Dois erros ao vivo; o caminho das doze aulas | Projetor; papel | Dizer o que faz hoje que não fazia no começo |

Soma: 12 + 18 + 60 + 28 + 77 + 30 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Duas frases para repetir o dia todo:** "que arquivo você **não** abriu?" e "me mostra a linha que prova".

**Não há conteúdo novo de programação hoje.** O `git status --short` é o `git status` de sempre, escrito de um jeito curto. A linha «usa» do diagrama é só para ler.

**O ninja é o ensaio da prova:**

| O gesto | No jogo (demonstração) | Na oficina (AT02) |
|---|---|---|
| A classe nova | `Ninja : Personagem` | o equipamento do cartão, que herda de `Equipamento` |
| A resposta dela | `Atacar`, com `override` | `Inspecionar`, com `override` |
| No programa | criar e pôr na lista | criar, registrar a medida e pôr na lista |
| A prova | `git status --short` | igual |

---

## 2. Antes da aula

**Atenção ao calendário.** No cronograma simulado, a Aula 12 é **no dia seguinte** à Aula 11. Comece esta lista antes da Aula 11.

### Uma semana antes

- [ ] **Juntar as fichas da dupla** das Aulas 7 a 11, por **pessoa**. O nível do CR05 sai hoje, e cada um precisa ter fatos anotados. Quem não tem nenhum é o primeiro que você observa na prova.
- [ ] **Listar os critérios da SA1 que ainda estão abertos** (registro da Aula 6 e recuperação da loja de jogos). Preencha hoje mesmo o `Roteiro_Individual_de_Recuperacao` dessas pessoas.
- [ ] Listar as duplas que não terminaram a Parte D da Aula 11.
- [ ] Combinar com cada aluno que precisa de adequação (Plano de Aula, seção B). Pergunte **em particular** quem prefere fazer a Parte D falando.

### Um dia antes

- [ ] Fazer a AT02 do começo ao fim num computador do laboratório (PEN-05), partindo do `PontoDePartida_Aula11`. O passo do draw.io (colar as peças) é o que mais gasta tempo.
- [ ] **Testar o conferidor** no laboratório (seção 5). Se a escola bloquear scripts, os testes são feitos à mão.
- [ ] Ensaiar a demonstração do ninja com o relógio: são 8 min.
- [ ] Contar os vermelhos das frases 1 a 3 do semáforo da Aula 11 e escolher a pergunta da abertura (Critérios, seção 2).
- [ ] Imprimir os cartões: `../Avaliacao/Cartoes_da_Prova_AT02.pdf`, 1 página para cada **duas** duplas. Cortar na linha tracejada.
- [ ] Imprimir o caderno em blocos: páginas 1 a 3, uma por dupla; **a prova, páginas 4 a 9**, uma por dupla, com **uma página 9 a mais** (a Parte D é individual); páginas 10 a 14, uma por dupla; página 18 (fechamento), uma por aluno. A AT07 (páginas 15 a 17) só para quem precisar. A prova é entregue só na E3.
- [ ] Imprimir por aluno a `Autoavaliacao_SA2`, 2 páginas.
- [ ] Imprimir alguns `Roteiro_Individual_de_Recuperacao` em branco e, para quem vai recuperar, **só as partes marcadas** da loja de jogos (Aula 6) ou do clube do bairro.
- [ ] Copiar para um pendrive: `Conferir_SA2.ps1`, o `PontoDePartida_Aula11`, a pasta `Avaliacao/Recuperacao_SA2` e a `Recuperacao_SA1` da Aula 6.
- [ ] Imprimir o registro e as duas rubricas (Critérios, seções 4, 5 e 8) para você.
- [ ] Preparar dois `.zip` para a turma: um com `AT05_Modelo_README` e `Atividades/drawio`, para o começo da aula; outro com `Exemplo_ChegouONinja` e `AT06_PainelDaOficina`, para **depois**: o primeiro traz a resposta da AT01, e o segundo, a ordem 111 de um cartão. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Separar o `Material_Teorico.pdf` para entregar **depois da AT01**: a figura da seção 3 é a resposta do jogo. Na prova, ele pode ser consultado.
- [ ] Conferir as anotações dos slides: as **respostas** estão só lá. Entregue o `Apresentacao.pdf` **depois da aula**.

<img src="img/cartoes_da_prova.png" alt="Os dois cartões da prova: X, a ponte rolante, e Y, a serra de fita, cada um com as regras do equipamento, os dois objetos e a ordem 111" width="330">

### No dia, antes de os alunos chegarem (10 min)

- [ ] Copiar `Demonstracao/Demonstracao_TodosAtacam` para `BE\Demonstracao`. No Terminal, **dentro dela**: `git init`, `dotnet new gitignore`, `git add .` e `git commit -m "O time da Aula 9"`. Sem esse commit, o `git status --short` não mostra a diferença.
- [ ] Executar uma vez e aumentar a letra do editor e do Terminal.
- [ ] Conferir se `github.com` e `app.diagrams.net` abrem.
- [ ] Deixar `Gabaritos` e os cartões numa pasta sua, **fechada**.
- [ ] Escrever no quadro as três mensagens de commit da prova. Elas ficam lá até o fim.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial, ensaiar a demonstração e fazer a AT02 | 2 h | 40 min |
| Juntar as fichas da dupla e preparar os roteiros | cerca de 4 min por aluno | o mesmo |
| Imprimir e cortar | 25 min | 10 min |
| Depois da aula: registro, autoavaliação e devolutiva | cerca de 8 min por aluno | o mesmo |

---

## 3. Passo a passo da aula

### E1 — O dia da entrega (12 min · slides 1 a 4)

1. **O caminho de hoje (2 min · slides 1 e 2).** Diga o que muita gente quer saber: "a prova é até o intervalo. Depois, cada um cuida do que ficou aberto". **Não conte** qual é o equipamento.
2. **A frase com mais vermelhos (3 min · slide 3).** Uma pergunta, uma resposta curta.
3. **Os dois computadores (5 min · slide 4).** As **duas** pessoas fazem `git pull`, abrem e executam. Passe pelas mesas e procure a mão levantada.
4. **Quem não tem a Parte D da Aula 11 (2 min).** Essas duplas fazem o `try` e o `catch` **no lugar do jogo**, com o roteiro da AT07 da Aula 11, e voltam para ver a demonstração. O CR02 depende disso.

**O `git pull` foi recusado por causa do `ordens.json`?** Alguém executou o programa em casa, e ele gravou de novo. Se era só teste: `git restore ordens.json`.

**Dupla sem projeto:** entregue o `PontoDePartida_Aula11`, numa pasta nova: `git init`, `dotnet new gitignore` e um commit do que recebeu. O CR02 dessa dupla depende mais da **explicação** (Critérios, seção 6).

### E2 — Quantos arquivos mudam? (18 min · slides 5 a 13)

#### Atividade 1 — Quantos arquivos mudam? (AT01 · 10 min · slides 5 a 9)

| | |
|---|---|
| **O que vai ser ensinado** | Prever quais arquivos uma novidade abre |
| **Ferramenta** | Papel e lápis, com o computador fechado |
| **O que esperar do aluno** | O nome de cada arquivo, e não só a quantidade |

1. **O projeto (1 min · slide 6).** Leia a lista de arquivos. É o time da Aula 9.
2. **O jogo (6 min · slide 7).** Cinco novidades. Passe pelas mesas. Quem escreveu só "2" ouve: "quais?".
3. **A conferência (3 min · slides 8 e 9).** Uma linha por vez. Pare na 4 e na 5:

| Linha | O que costuma aparecer | A pergunta |
|---|---|---|
| 1. Mais um mago | "`Mago.cs`" | "O molde mudou, ou saiu mais uma peça dele?" |
| 3. 120 de vida | "Os quatro" | "Onde está escrito o 100? Quantas vezes?" |
| 4. O ninja | "Só o `Ninja.cs`" | "Quem põe o ninja na lista?" |
| 5. O projeto antigo | "Também são 2. Então é igual?" | "Qual dos dois arquivos já funcionava? Quem mais depende dele?" |

<img src="../img/chegou_um_tipo_novo.png" alt="À esquerda, a fila de if: um arquivo que muda em todos os métodos. À direita, Ninja.cs novo e Program.cs com duas linhas, e os outros fechados com cadeado" width="560">

**Entregue agora** o `Material_Teorico.pdf` e o projeto `Exemplo_ChegouONinja`.

#### O docente demonstra — O ninja chega (8 min · slides 10 a 13)

Abra o `Demonstracao_TodosAtacam` e o Terminal, lado a lado.

1. **A classe (3 min · slide 10).** Na pasta `Personagens`, **Adicionar > Classe**, `Ninja.cs`. Escreva `: Personagem` e **pare**: aparece o erro CS0534. Leia em voz alta: falta o `Atacar`. "Quem está cobrando?" A base. Complete:

```csharp
public class Ninja : Personagem
{
    public int Bombas { get; private set; }   // de fumaça

    public Ninja(string nome) : base(nome)
    {
        Bombas = 3;
    }

    public override string Atacar()
    {
        Bombas = Bombas - 1;
        return "some na fumaça e volta, 35 de dano";
    }
}
```

2. **Duas linhas no programa (2 min · slide 11).** `Ninja kai = new Ninja("Kai");` e `grupo.Add(kai);`. Execute. "O `foreach` mudou?"

```text
O GRUPO ATACA
- Bruna: golpe de espada, 30 de dano
- Milo: bola de fogo, 45 de dano
- Nina: flecha certeira, 20 de dano
- Lia: não ataca: cura o grupo, 25 de vida
- Kai: some na fumaça e volta, 35 de dano
```

3. **O Git conta (2 min · slide 12).** No Terminal:

```text
> git status --short
 M Program.cs
?? Personagens/Ninja.cs
```

`M`, mudou. `??`, é novo. "Cadê o guerreiro?" Não aparece: ninguém mexeu. Os alunos copiam no caderno.

4. **As quatro perguntas (1 min · slide 13).** É um? O que já vem? O que é só dele? Como ele responde? É o roteiro da Parte A.

### E3 — Prova prática da SA2 (60 min · slides 14 a 21)

#### Atividade 2 — Prova prática (AT02 · 5 + 55 min)

| | |
|---|---|
| **O que vai ser avaliado** | CR01 a CR05 da SA2 |
| **Ferramenta** | O repositório da dupla, no Visual Studio, no draw.io, no Terminal e no GitHub |
| **O que esperar do aluno** | O equipamento novo na tela, a ordem 111 no arquivo, o diagrama versão 5 e a explicação de **cada** pessoa |

**Orientação (5 min · slides 14 a 19).**

<img src="../img/prova_em_partes.png" alt="As quatro partes da prova: A, o equipamento, 20 minutos, digita a Pessoa 2; B, a ordem 111, 13 minutos, digita a Pessoa 1; C, o diagrama, 14 minutos, desenha a Pessoa 2; D, a explicação, 8 minutos, cada um a sua" width="560">

- As quatro partes e quem digita (slide 15). Quem não digita **trabalha igual**: lê o cartão, confere e pergunta.
- O que pode e o que não pode consultar (slide 16). Os cinco critérios (slide 17).
- As duas telas do draw.io (slides 18 e 19). São 40 segundos que poupam 5 minutos na Parte C.
- Diga: "se um teste falhar, eu digo qual, e vocês podem corrigir até o fim".

Entregue as folhas e o cartão: **X** para uma dupla, **Y** para a vizinha. Tire as dúvidas agora. Deixe o **slide 20** na tela.

**A sua rota (55 min).**

| Quando | O que fazer |
|---|---|
| 0 a 12 min | **Só observe** (CR05): quem lê o cartão, quem fala, como decidem o nome da classe. Anote fatos. Indique a AT07 a quem ainda não escreveu a primeira linha aos 8 min. |
| 12 a 47 min | Passe nas duplas: cerca de 3 min em cada uma. Comece por quem já executou a Parte A. Avise a turma aos 20 e aos 33 min: "troca de teclado". |
| 47 a 55 min | Parte D, em silêncio (slide 21). Olhe os repositórios e volte a quem corrigiu depois da sua passagem. |

**Os 3 minutos com cada dupla.**

1. **A tela (1 min).** As duas linhas novas, no cadastro e na inspeção. O primeiro equipamento está **no** limite: tem que aparecer `Dentro do limite`. Peça um valor fora da faixa, à sua escolha.
2. **O código (30 s).** `git status --short`, ou o último commit: só um arquivo novo e o `Program.cs`? Um olhar na classe com a rubrica na mão.
3. **Uma pergunta para cada pessoa (90 s), sempre sobre a parte que a outra digitou:**

| Para quem **não** digitou... | A pergunta | Critério |
|---|---|---|
| a classe (Pessoa 1) | "O programa já sabia inspecionar. Quem ensinou esse equipamento a responder?" | CR01 |
| a ordem 111 (Pessoa 2) | "Se eu fechar agora, onde a ordem 111 fica guardada? E se faltar uma vírgula?" | CR02 |
| o diagrama, se já houver (Pessoa 1) | "Por que este losango é vazio?" | CR03 |

Quem não falou nada, ou só disse "foi ele que fez", ganha uma segunda pergunta. O que faltar aparece na Parte D, que é individual.

**Se algo falhar,** diga só **o que apareceu**. Não diga a causa. Perguntas que ajudam: "a medida é **maior** que o limite?"; "quem põe o equipamento na lista?"; "que linha ele disse? E a de cima?".

**Sintomas mais comuns** (tabela completa nos Critérios, seção 3, e no Gabarito, seção 2):

| O que você vê | Provável causa |
|---|---|
| O primeiro equipamento com `ACIMA DO LIMITE` | `>=` no lugar de `>` |
| CS0534 | Faltou o `Inspecionar`, ou a palavra `override` |
| CS7036 | Faltou o `: base(nome, ano)` |
| "Limite inválido", falando em °C | Herdou de `Prensa` |
| `Sequence contains no matching element` | Nome diferente no arquivo, ou faltou o `Add` |
| `0 ordens gravadas.` | Uma vírgula no `ordens.json` |
| O limite 0 é aceito | O construtor guarda sem perguntar |

**Na Parte B, a dupla que se perdeu no arquivo** não perdeu nada: o `ordens_com_erro.json` tem tudo o que ela escreveu. E o commit da Parte A tem o arquivo de antes.

**Na Parte C, o clique que atrapalha.** As peças chegam selecionadas, por cima das outras. Se a pessoa clicar em outro lugar antes de arrastar, solta a seleção. **Ctrl + Z** e colar de novo.

<img src="../Atividades/img/tela_02_colar.png" alt="As peças coladas por cima do diagrama. 1: diminuir o zoom. 2: segurar pelo nome e arrastar" width="430">

**A Parte D é individual.** Avise dois minutos antes. Quem escreve com dificuldade responde falando, baixinho, para você. Quem não terminou a Parte C para e responde do mesmo jeito: a explicação vale por ela mesma.

O histórico esperado, com os códigos de cada computador:

```text
> git log --oneline
8f243b9 Versão entregue da SA2
7b9daa7 Ordem 111 no arquivo
6c15d68 Equipamento surpresa na oficina
```

**Mais de 10 duplas:** faça as perguntas do item 3 em todas e deixe a tela e o código para o conferidor (seção 5), durante a autoavaliação ou depois da aula.

**Pessoa sem dupla hoje:** faz as Partes A e B, a C até onde der e a D. A que faltou faz a prova em outra data, com o **outro** cartão. O CR05 das duas usa os fatos das Aulas 7 a 11.

### E4 — Dois minutos de oficina (28 min · slides 22 a 26)

#### Atividade 3 — Dois minutos de oficina (AT03 · 28 min)

| | |
|---|---|
| **O que vai ser ensinado** | Apresentar um resultado em pouco tempo; ouvir com atenção |
| **Ferramenta** | O projetor, com o projeto de cada dupla |
| **O que esperar do aluno** | As duas pessoas falam; quem ouve anota um fato |

<img src="../img/dois_minutos.png" alt="Mostre, 40 segundos; Prove, 40 segundos; Conte, 40 segundos" width="520">

1. **Preparar (4 min · slides 23 e 24).** Só o começo de cada frase. Quem escreve o texto inteiro acaba lendo.
2. **Como se ouve (slide 25).** "Foi legal" não ajuda ninguém. "Vocês mostraram o arquivo novo antes de eu perguntar" ajuda.
3. **As duplas (2 min cada · slide 26).** Cronômetro na tela. Aos 2 min, palmas, mesmo no meio da frase. Comece por uma dupla que se voluntarie. Entre uma e outra, a próxima já se levanta.

**Para trocar rápido,** escolha um jeito antes da aula. Trocar o projeto no computador do projetor, na hora, gasta o tempo de todos.

- Cada dupla mostra **no próprio computador**, com a turma em pé em volta; ou
- você faz o `git clone` de cada repositório na sua máquina, no fim da prova, e só executa.

**Mais de 12 duplas:** duas rodas ao mesmo tempo, em cantos opostos. Você fica no meio e troca de roda na metade.

**A terceira fala é a mais importante para o CR05.** Anote as palavras. Se alguém expuser a outra pessoa ("ele não fez nada"), corte com calma: "conte o que **vocês** combinaram depois". A conversa sobre isso é em particular.

**Quem trava para falar em público** pode mostrar a tela enquanto a outra pessoa fala, ou apresentar só para você. Combine antes.

### Intervalo (15 min, não letivo · slide 27)

Recolha as folhas da prova e os cartões. Separe os roteiros individuais.

### E5 — O que ficou aberto (77 min · slides 28 a 36)

#### Autoavaliação e avaliação da dupla (10 min · slide 28)

Entregue a folha `Autoavaliacao_SA2`. **Individual, em silêncio, e só você lê.** Diga duas vezes: "escrevam o que a pessoa **fez**, e não o que ela **é**".

**Enquanto eles escrevem, você fecha o que dá para fechar.** Leia primeiro a Parte D de quem ficou em dúvida na sua passagem. Quem já tem um "não atende" claro da SA2 ganha a linha marcada no roteiro **hoje**. O que você ainda não sabe fica para depois da aula: o resultado volta na Aula 13. Não invente uma resposta por pressa.

#### Quem faz o quê (5 min · slides 29 a 36)

Entregue os roteiros **em mãos, sem ler nomes em voz alta**. Uma frase para a turma: "todo mundo tem trabalho agora, e ninguém tem o mesmo". Deixe o **slide 36** na tela.

| Situação | O que faz | Material |
|---|---|---|
| Tem critério da **SA1** aberto | AT04, começando pela SA1 | A loja de jogos, da **Aula 6**, só a parte marcada |
| Tem critério da **SA2** aberto | AT04 | O clube do bairro, só a parte marcada |
| Não terminou a prova | Termina a parte que falta, com você por perto. O critério usa o que ficou pronto hoje | As próprias folhas |
| Não tem nada aberto | AT05 e, depois, AT06 | O modelo do README e o painel |

#### Atividade 4 — O meu roteiro de recuperação (AT04 · 62 min · slides 29 a 31)

| | |
|---|---|
| **O que vai ser ensinado** | Voltar a um critério, com outro tema, até conseguir explicar |
| **Ferramenta** | O roteiro individual; o material indicado; Visual Studio ou draw.io |
| **O que esperar do aluno** | Uma parte refeita e uma explicação de um minuto. **Uma bem feita vale mais do que três pela metade** |

<img src="../img/caminho_da_recuperacao.png" alt="Ache, releia, refaça e explique: um critério de cada vez, primeiro os da SA1" width="520">

| Minuto | Você | O aluno |
|---|---|---|
| 0 a 12 | Senta **5 minutos** com cada grupo que tem o mesmo critério aberto | Lê a parte indicada, fecha o material e escreve o que entendeu |
| 12 a 45 | Circula só entre quem recupera. Uma pergunta por vez | Refaz a parte |
| 45 a 62 | Ouve as explicações, uma por uma | Executa, mostra e explica o que mudou |

**A conversa que fecha o critério** tem três passos: a pessoa executa ou mostra; explica com as palavras dela; responde à pergunta da parte. Se conseguiu, escreva "agora atende" no roteiro, com a data. Se não, combinem a próxima vez e escrevam os dois.

**Quem tem muita coisa aberta** faz **uma** parte hoje. O resto entra no "Combinado" do roteiro. As datas dependem da escola (PEN-04): não prometa um dia que você não pode cumprir.

**A partida de uma parte contém a resposta de outra.** Copie do pendrive só a pasta da parte marcada.

| Parte | O tropeço mais comum | A pergunta |
|---|---|---|
| Clube 1 (CR01) | Deixar o `Limite` na classe base | "26 na piscina e 12 na quadra querem dizer a mesma coisa?" |
| Clube 2 (CR02) | Não achar por que o Caio volta sem pagar | "Quem monta o objeto? O que ele recebe?" |
| Clube 3 (CR03) | Trocar os losangos | "Onde está o `new`?" |
| Clube 4 (CR04) | Renomear e deixar os três blocos | "Quantas vezes essa conta aparece?" |
| Clube 5 (CR05) | Escrever adjetivos | "Se eu filmasse a cena, o que daria para ver?" |

#### Atividade 5 — A vitrine do projeto (AT05 · 35 min · slides 32 a 34)

| | |
|---|---|
| **O que vai ser ensinado** | Contar o projeto para quem não programa |
| **Ferramenta** | Visual Studio, com o modelo `AT05_Modelo_README`; GitHub |
| **O que esperar do aluno** | A página do repositório com texto, tela e diagrama |

1. Copiam o modelo para o lado do `Program.cs` e completam as lacunas.
2. **O teste da porta:** "leia a primeira frase para alguém que passou no corredor. Ela entendeu?"
3. Se o diagrama não aparecer no site, é o caminho: maiúsculas e minúsculas contam.
4. **Trocam com outra dupla.** Quem lê diz o que faltou. Essa turma trabalha **sozinha**: a sua atenção é da recuperação.

**Se o repositório da dupla é usado pelas duas pessoas ao mesmo tempo** (uma recupera, a outra faz o README), não há conflito: a recuperação acontece em outra pasta.

**Quem terminar** faz a AT06, o painel (slide 35), com o `AT06_PainelDaOficina`.

### E6 — Correção e fechamento do semestre (30 min · slides 37 a 49)

1. **A correção (12 min · slides 37 a 44).** Abra o `Turno_X`.
    - A classe e a resposta (slides 37 e 38). "O que este código tem igual ao do torno?" Depois, o Y ao lado (slide 39): **os dois cartões são a mesma prova**.
    - **Erro 1, ao vivo (slide 40).** Troque `>` por `>=` no `Inspecionar` e execute. A PONTE-01 fica acima do limite sem estar. Desfaça (**Ctrl + Z**).
    - **Erro 2, ao vivo (slide 41).** Apague `equipamentos.Add(ponte02);` e execute. O programa para, e a mensagem fala da **ordem**, não da ponte. "Quem procurou quem?" Desfaça e feche **sem salvar**.
    - O diagrama (slides 42 e 43): por que a composição sobrou.
    - A pergunta do `foreach` (slide 44). Leia em voz alta uma resposta boa, **sem dizer de quem é**.
2. **O semestre (5 min · slides 45 e 46).** "O que você faz hoje que não fazia na Aula 1?" Três ou quatro vozes.

<img src="../img/semestre.png" alt="O semestre em doze aulas, em duas situações de aprendizagem" width="560">

3. **A devolutiva da turma (4 min · slide 47).** Um ponto forte e um ponto a treinar, da turma, e não de alguém. O resultado de cada um volta na Aula 13.
4. **O segundo semestre (3 min · slide 48).** A oficina sai da tela preta. "Digitei um endereço e apertei Enter. O que aconteceu até a página aparecer?" Deixe a pergunta no ar.
5. **Para levar (4 min) e sair (2 min · slide 49).** Cada um preenche a página de fechamento e entrega na porta. Os três commits enviados? Conta fechada no navegador **e** no Windows (Guia do Git, seção 27).

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| Só uma pessoa da dupla tem o projeto | A outra não fez o `git pull` das últimas aulas | `git pull`, ou `git clone` numa pasta nova (Guia do Git, seção 25) |
| O `git pull` é recusado, citando `ordens.json` | O programa gravou de novo | `git restore ordens.json` e puxar outra vez |
| Conflito no `ordens.json` | As duas pessoas gravaram ordens diferentes | Escolher a versão certa com a dupla (Guia do Git, seções 41 e 42) |
| O `git status --short` mostra um arquivo que ninguém lembra | Um espaço ou uma linha em branco | `git diff` e o nome do arquivo. Se não importa, `git restore` nele |
| `FileNotFoundException`, e o `ordens.json` está no projeto | Alguém executou com `dotnet run` | Executar pelo Visual Studio (**Ctrl + F5**): o caminho conta a partir de `bin\Debug\net10.0` |
| O `git status --short` mostra `bin/` ou `obj/` | Falta o `.gitignore` | `dotnet new gitignore` e olhar de novo |
| O Visual Studio pergunta se quer recarregar o arquivo | O programa gravou o `ordens.json` aberto no editor | Responder **Sim** |
| A pasta tem `ordens_com_erro.json` no commit | Esqueceram de apagar | Apagar e gravar de novo. Não muda critério |
| As peças colaram, e o draw.io mostra tudo pequeno demais | Zoom | `Ctrl` e a roda do mouse, depois de afastar |
| O draw.io não abre | Rede ou bloqueio | Usar o draw.io para computador, se a TI instalou. Sem ele: a dupla desenha a caixa e as duas ligações **no papel** e passa a limpo depois |
| `github.com` não abre na hora da entrega | Rede | O commit fica no computador, e o envio é feito depois. A segunda pessoa continua no mesmo computador. Não muda nenhum critério |
| O commit saiu com o nome de outra pessoa | O `user.name` é de quem usou antes | `git config user.name "..."`, **dentro** da pasta do projeto. Vale do próximo commit em diante |
| Duas duplas vizinhas com o mesmo cartão | Distribuição | Trocar um deles. Se já começaram, deixar e anotar |

---

## 5. O conferidor opcional (`../Avaliacao/Conferir_SA2.ps1`)

O script executa o programa da dupla quatro vezes, experimenta a classe nova, compara o código com o diagrama e mostra o que olhar no código e no histórico. Ele trabalha numa cópia temporária, **não muda o projeto da dupla** e leva cerca de 4 segundos.

1. Copie `Conferir_SA2.ps1` para o seu pendrive. **Não deixe cópia** no computador do aluno.
2. No Terminal, troque a letra da unidade e a pasta, e execute:

    `powershell -NoProfile -ExecutionPolicy Bypass -File E:\Conferir_SA2.ps1 -Pasta "C:\BE\cadastro-da-oficina"`

3. Exemplo real, encurtado, do cartão Y certo:

```text
O arquivo (CR02):
  Ordem 111: SERRA-02, Carla Dias, EmAndamento, Trocar a lâmina (40 min) + Alinhar as guias (50 min)
  Abrir e fechar: todas as ordens voltam iguais               certo
  Concluir a 111, fechar e abrir: continua concluída          certo
  Arquivo sem uma vírgula: o programa não para                certo
  Arquivo sem uma vírgula: há um aviso na tela                certo
  Arquivo sem uma vírgula: ficou uma cópia                    certo

O que mudou para o equipamento entrar (CR01):
  mudou: Program.cs
  arquivo novo: Maquinas/SerraDeFita.cs

A classe do equipamento surpresa (CR01):
  SerraDeFita herda de Equipamento.
  Limite 0: recusa                                certo
  Limite 121: recusa                              certo
  Medida -1: recusa e guarda a anterior           certo
  Medida 121: recusa e guarda a anterior          certo
  Medida igual ao limite: Dentro do limite        certo
  Medida um acima do limite: ACIMA DO LIMITE      certo
  Casos certos: 6 de 6

Diagrama comparado com o código (CR03):
  Arquivo: Diagrama_de_Classes.drawio
  Todas as linhas do código estão no diagrama, e nenhuma sobra.
  As 9 ligações do código estão no diagrama.
```

- **"Confira" não é "errado".** A dupla pode ter usado outros nomes ou outra ordem nos parâmetros. Olhe antes de marcar.
- **Ele espera um limite inteiro** e um método que recebe um número. Com `double`, faça os casos à mão.
- **Se a escola bloquear scripts**, não tente contornar o bloqueio: use a tela, digite dois valores fora da faixa e apague uma vírgula.
- O script não avalia a explicação, não vê quem trabalhou e não decide o nível da rubrica.

---

## 6. Registro depois da aula

- Termine o registro da SA2, **por pessoa** (Critérios, seção 8): A ou N nos três primeiros, e o nível do CR04 e do CR05. A menção depende do Regimento (PEN-04).
- Leia a Parte D de cada um **antes** de fechar o CR01, o CR02 e o CR03: o produto é da dupla, mas o critério é de cada pessoa.
- Compare a autoavaliação com o que a outra pessoa escreveu e com os seus fatos. Se três fontes dizem a mesma coisa, o nível está seguro. Se alguém marcou "prefiro contar pessoalmente", **converse antes de registrar o CR05**.
- O que uma pessoa escreveu sobre a outra **não é mostrado** a ela. Transforme em pergunta: "como vocês dividiam o teclado?".
- Passe a limpo os roteiros: o que foi recuperado hoje, com a data, e o que ficou combinado.
- Escreva a devolutiva de cada aluno: um ponto forte, um critério a melhorar e o que fazer. Ela é entregue na Aula 13.
- Guarde as páginas de fechamento. A linha "vou fazer diferente" ajuda a montar as duplas do segundo semestre.
- Anote os tempos reais das Partes A e C: são os que mais podem variar.
