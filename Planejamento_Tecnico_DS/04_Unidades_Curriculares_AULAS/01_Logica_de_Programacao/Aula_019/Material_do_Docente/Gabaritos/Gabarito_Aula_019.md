# Gabarito — Aula 19 (LOG-A019) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**, de 24/12/2026:
>
> - os programas foram compilados e executados com o .NET SDK 10.0.100 (`_fontes/codigo_a019.py testar`): 19 programas, com as resoluções erradas mais prováveis;
> - os comandos do Git foram executados com o Git 2.51.2. Os códigos dos commits são diferentes em cada computador;
> - o caminho no site foi feito num repositório **privado** de teste, com cinco *pull requests*, dois deles em conflito. Uma conta só fez todos os papéis.
>
> Soluções prontas: pasta `Codigo`. Lista M1 a M5 e casos de dúvida: `../../Avaliacao/Criterios_e_Instrumentos_Aula_019.md`.

---

## 1. AT01 — Duas ideias para a mesma falta

#### Parte A

| Passo | Resposta |
|---|---|
| 3 | **Sim**, a linha está como no começo. A ideia da Lia está na *branch* dela (Aula 18). |
| 4 | O palpite certo é **não**. |
| 5 | `CONFLICT` |
| 6 | `plano_de_jogo.txt` |
| 7 | Em cima: a ideia da `main`, **por cima da barreira**, porque o aluno está na `main`. Embaixo: a ideia da Lia, **no canto esquerdo**. |

```text
> git merge ideia-da-lia
Auto-merging plano_de_jogo.txt
CONFLICT (content): Merge conflict in plano_de_jogo.txt
Automatic merge failed; fix conflicts and then commit the result.
> type plano_de_jogo.txt
PLANO DE JOGO - FINAL DE DOMINGO
Goleira: Duda
<<<<<<< HEAD
Falta: Nina chuta direto, por cima da barreira
=======
Falta: Nina chuta direto, no canto esquerdo
>>>>>>> ideia-da-lia
Escanteio: bola no segundo poste
Lateral: Leo
```

#### Parte B

1. **Sim.** A bola passa por cima da barreira e vai ao canto esquerdo.
2. Uma resolução: `Falta: Nina chuta direto, por cima da barreira, no canto esquerdo`. A ordem das ideias e as palavras podem mudar. **As duas ideias precisam estar lá.**
5. Faltava o `git commit`, que termina a junção.
6. **Duas.** O último commit tem dois pais.
7. **Sim.** Importa porque dá para saber quem teve cada ideia, e nenhum trabalho sumiu.

```text
> git log --oneline --graph
*   90973e8 Junta as duas ideias da falta
|\
| * e1eb61e Falta no canto esquerdo
* | 250842c Falta por cima da barreira
|/
* b64bd89 Plano de jogo da final
```

#### Parte C

3. **Sim.**
4. **Não.** Só uma pessoa joga na lateral. Quem decide é o técnico do time.
6. `Lateral: Davi`. A `main` ficou como estava antes do `git merge`.
7. **Não.** Ela está na *branch* `ideia-do-caio`, gravada.

#### Quando dá diferente

| O que aconteceu | Por quê | Saída |
|---|---|---|
| Não deu conflito: `Fast-forward` | As duas mudanças foram feitas na mesma *branch*, ou a `main` não mudou | `git log --oneline --graph --all` mostra. Fazer a mudança na `main` e juntar de novo |
| `Already up to date` | Juntou estando na `ideia-da-lia` | `git switch main` primeiro |
| `Committing is not possible because you have unmerged files` | Faltou o `git add .` | Conferir o arquivo e fazer o `git add .` |
| `cannot switch branch while merging` | Tentou trocar de *branch* no meio | Terminar com `git commit` ou desistir com `git merge --abort` |
| As marcas foram gravadas dentro do arquivo | Fez `git add` e `git commit` sem abrir o arquivo. **O Git aceita** | Apagar as marcas e gravar um commit novo. O `--abort` não serve mais: `There is no merge to abort` |
| Um editor abriu dentro do Terminal | Digitou `git commit` sem o `-m` | No editor `vim`: tecla **Esc**, depois `:wq` e Enter. *(Depende da configuração do Git no laboratório, PEN-05)* |

---

## 2. AT02 — Quem fica?

| Carta | Monte | Como fica |
|---|---|---|
| 1. Aviso do time | **Os dois cabem** | `Treino: terça, 18h, na quadra 2. Levar colete` |
| 2. Jogo de plataforma | **Precisa perguntar** | Em branco. A quem decide as regras do jogo: "o modo campeonato é separado do modo comum?" |
| 3. Cartaz do campeonato | **Só um vale** | `Próximo jogo: sábado`. O lado de cima já corrige os dois acentos |
| 4. Placar do vôlei | **Os dois cabem** | `if (pontos >= 25 && vantagem >= 2)` |
| 5. Tela final do jogo | **Os dois cabem** | `Console.WriteLine($"Fim de jogo! Placar: {placar}");` |
| 6. Ingresso do ginásio | **Só um vale** | `const double PrecoDoIngresso = 9.50;`. Estamos em maio: vale o preço de abril |

- **Carta 2:** se o trio propuser duas constantes, uma para cada modo, é uma ótima ideia. **Mesmo assim, é uma decisão de quem pediu.** Deixe a sugestão registrada.
- **Carta 4, a pergunta:** **Não.** Com 25 pontos e 1 de vantagem, o set continua. Escolhendo só o lado de cima, some a regra da vantagem. Escolhendo só o de baixo, com 25 a 20 o set não termina.
- **Carta 6:** o que decide é a data. Sem "Estamos em maio", a carta iria para o monte de perguntar.

As linhas das cartas 4 e 5 foram compiladas e executadas.

---

## 3. AT03 — Três pedidos, e um conflito marcado

#### Parte A

| Pedido | Quem pediu e por quê | Arquivo | Em que lugar |
|---|---|---|---|
| 1 | A manutenção quer tempo para chegar antes do alerta | `Program.cs` | Constante no começo; método `Classificar`, em cima do `return "normal";` |
| 2 | A operação já usa `OK` no painel das prensas | `Program.cs` | Método `Classificar`, na linha do `return "normal";` |
| 3 | A supervisão quer explicar as palavras a quem chega | `README.md` | No fim do arquivo |

**O palpite certo é 1 e 2:** mexem em linhas **vizinhas** do mesmo método. Um põe um bloco em cima da linha que o outro troca.

#### Parte C

Os três pedidos fazem o que prometem, e **nenhum tem erro**. É importante que a turma veja isso antes do conflito: os dois lados estavam certos e revisados.

#### Parte D

2. `This branch has conflicts that must be resolved`.
3. **Não** está ligado. O arquivo é `MonitorDoTrio/Program.cs`.
4. Porque mexe em outro arquivo, o `README.md`.
5. **Ninguém.** Exemplo: "os dois pedidos estavam certos. Eles só chegaram no mesmo dia e no mesmo lugar".

**Se o pedido 2 foi juntado antes do 1,** o conflito aparece no pedido 1. Nada se perde: na AT04, a *branch* comum passa a ser `faixa-observar`, e os lados das marcas se invertem. A solução é a mesma. As ordens foram todas testadas.

---

## 4. AT04 — Resolver o conflito do trio

#### Parte A

```csharp
string Classificar(double temperatura)
{
    if (temperatura >= TemperaturaDeAlerta)
    {
        return "ALERTA";
    }

<<<<<<< HEAD
    return "OK";
=======
    if (temperatura >= TemperaturaDeObservacao)
    {
        return "OBSERVAR";
    }

    return "normal";
>>>>>>> main
}
```

| | O que diz o código | De qual pedido é |
|---|---|---|
| Em cima (`HEAD`) | `return "OK";` | 2, da operação |
| Embaixo (`main`) | O bloco do `OBSERVAR` e `return "normal";` | 1, da manutenção |

A constante `TemperaturaDeObservacao`, no começo do arquivo, já foi juntada sozinha, sem marcas.

#### Parte B — A solução

Solução em `Codigo/MonitorDoTrio_resolvido`:

```csharp
string Classificar(double temperatura)
{
    if (temperatura >= TemperaturaDeAlerta)
    {
        return "ALERTA";
    }

    if (temperatura >= TemperaturaDeObservacao)
    {
        return "OBSERVAR";
    }

    return "OK";
}
```

| Caso | Temperatura | Deve ser |
|---|---|---|
| P-03, hora 1 | 62,0 °C | `OK` |
| P-03, hora 4 | 66,0 °C | `OBSERVAR` |
| P-07, hora 2 | 69,5 °C | `OBSERVAR` |
| P-09, hora 3 | 70,0 °C | `ALERTA` |
| P-07, hora 4 | 74,5 °C | `ALERTA` |

Os casos de 66,0 e 70,0 são os limites. Os alertas do turno continuam **4**: nenhum pedido mexeu na contagem.

```text
==========================================
  MONITOR DO TRIO - Linha de prensas
  Leituras recebidas: 12 de 12
==========================================
P-03  hora 1  62,0 °C  OK (faltam 8,0 °C)
P-07  hora 1  66,5 °C  OBSERVAR (faltam 3,5 °C)
P-09  hora 1  64,0 °C  OK (faltam 6,0 °C)
P-03  hora 2  63,5 °C  OK (faltam 6,5 °C)
P-07  hora 2  69,5 °C  OBSERVAR (faltam 0,5 °C)
P-09  hora 2  68,0 °C  OBSERVAR (faltam 2,0 °C)
P-03  hora 3  64,0 °C  OK (faltam 6,0 °C)
P-07  hora 3  72,0 °C  ALERTA
P-09  hora 3  70,0 °C  ALERTA
P-03  hora 4  66,0 °C  OBSERVAR (faltam 4,0 °C)
P-07  hora 4  74,5 °C  ALERTA
P-09  hora 4  71,5 °C  ALERTA
Alertas no turno: 4
Maior do turno: 74,5 °C, na P-07
```

As linhas "Leituras recebidas", "faltam" e "Maior do turno" vêm das melhorias da Aula 18. Sem elas, as três palavras são as mesmas.

#### As resoluções erradas, e o que cada uma mostra

| O que o aluno fez | Compila? | O que aparece | A pergunta que ajuda |
|---|---|---|---|
| Deixou **só o de cima** (`return "OK";`) | Sim, com 1 aviso: `CS0219`, a variável `TemperaturaDeObservacao` "é atribuída, mas seu valor nunca é usado" | Nenhum `OBSERVAR`. Falha em 66,0 e 69,5 | "Para que a manutenção criou essa constante?" |
| Deixou **só o de baixo** | Sim, **sem nenhum aviso** | `OBSERVAR` aparece, mas o resto diz `normal`. Falha em 62,0 | "Que palavra a operação pediu?" |
| Apagou só as marcas (**os dois blocos**, `OK` primeiro) | Sim, com 1 aviso: `CS0162`, "Código inacessível detectado" | Nenhum `OBSERVAR`. Falha em 66,0 e 69,5 | "Com 69,5, em que `return` ele sai?" |
| Os dois blocos, com o `OK` no fim, depois do `normal` | Sim, com 1 aviso: `CS0162` | `OBSERVAR` aparece, mas o resto diz `normal`. Falha em 62,0 | "O programa chega à última linha?" |
| Esqueceu uma marca | **Não.** `CS8300`: "Marcador de conflito de mesclagem encontrado" | — | "O que sobrou na linha do erro?" |

**A segunda linha é a mais perigosa:** compila sem erro e sem aviso. Só o caso de teste mostra.

#### Parte C

O desenho do commit de mesclagem, na *branch* da pessoa 1:

```text
> git log --oneline --graph -6
*   b6379ef Junta a main: OBSERVAR e OK
|\
| *   69c27e9 Merge pull request #3 from SEU-USUARIO/tabela-no-readme
| |\
| | * 7631a23 Explica as palavras no README
| * |   e612519 Merge pull request #1 from SEU-USUARIO/faixa-observar
| |\ \
| | |/
| |/|
| | * 45c9866 Avisa antes do alerta
| |/
* / c79e071 Mostra OK no lugar de normal
|/
```

No site, a página do commit diz **2 parents**, "dois pais". É como conferir que é um commit de mesclagem:

<img src="img/commit_com_dois_pais.png" alt="A página do commit Junta a main: OBSERVAR e OK, na branch resolucao-1, com o texto 2 parents" width="600">

#### Parte D

1. As resoluções certas costumam ser iguais. Diferenças que **não** são erro: espaço em branco, comentário, `else if` no lugar do segundo `if`, os nomes das palavras guardados em constantes.
2. Vale o teste, e não o gosto.
3. `No conflicts with base branch`. Aparece alguns segundos depois do `git push`.

As três *branches* no site, com a da pessoa 2 ligada ao *pull request*:

<img src="img/tres_resolucoes.png" alt="A lista de branches: palavra-ok, com o pull request 10, resolucao-3 e resolucao-1, cada uma dois commits à frente da main" width="560">

**Para conferir rápido, do seu computador,** se a resolução de uma pessoa é igual à que entrou na `main`:

```text
git fetch
git diff main origin/resolucao-1 -- MonitorDoTrio/Program.cs
```

Nenhuma linha na resposta quer dizer "igual".

#### Quando dá diferente

| O que aconteceu | Por quê | Saída |
|---|---|---|
| `git merge main` diz `Already up to date` | A pessoa 2 já enviou a resolução, e o `git switch palavra-ok` ou o `git pull` trouxe pronta | `git switch main`, `git branch -D resolucao-1`, e recomeçar do commit anterior: `git switch -c resolucao-1 origin/palavra-ok~1` e `git merge main` |
| `git merge main` diz `Already up to date`, e ninguém enviou | Faltou o `git pull` na `main` | `git switch main`, `git pull`, voltar e juntar |
| `git switch palavra-ok` diz `invalid reference` | O `git pull` foi feito antes de a pessoa 2 enviar a *branch* | `git fetch` e repetir |
| `cannot switch branch while merging` | O conflito da AT01 ou deste repositório ainda está aberto | `git status` diz qual. Terminar ou `git merge --abort` |
| O Visual Studio mostra o arquivo sem marcas | Não recarregou | **Recarregar tudo**, ou fechar e abrir o arquivo |

---

## 5. AT05 — O rascunho do parecer

Parte A: **não** vai dar conflito, porque cada pessoa cria um arquivo diferente.

Um exemplo de cada parte, com o tamanho esperado hoje. **Não mostre antes de a turma escrever.**

#### Parte 1 — O que aconteceu

> Na segunda-feira, a Renata corrigiu a leitura do arquivo. Na quarta, o Igor incluiu a prensa P-09. Na quinta, o Sandro mudou o limite do alerta de 80 para 70 °C, direto no computador da linha. Na sexta, o Sandro trocou o título numa cópia antiga e a copiou por cima. As três correções sumiram, e o Windows só perguntou se podia substituir o arquivo.
>
> **Causa técnica:** não havia um lugar único com a versão que vale, nem histórico. **Causa de combinação:** ninguém avisava antes de mudar o programa da linha.
>
> De sábado a quarta, o painel quase não avisou. Na quarta, a prensa P-07 parou por aquecimento, e a linha ficou seis horas parada.

#### Parte 2 — O que a empresa mudou

> A empresa pôs o código num repositório privado, na nuvem; passou a fazer cada mudança numa *branch*, com *pull request*; e a revisão de outra pessoa virou obrigatória.
>
> No primeiro mês foram 9 mudanças, todas com autor, data e motivo, mas a aprovação demorava dois dias. No segundo, a revisão achou um limite de 700 no lugar de 70. No terceiro, a equipe escreveu um acordo, e nenhuma correção se perdeu.
>
> Concordamos com a revisão, porque ela pegou um erro antes de chegar à linha. Mudaríamos o começo: o acordo devia vir junto com a ferramenta.

#### Parte 3 — O que nós vivemos

> Em duas aulas, abrimos 6 *pull requests* e juntamos os 6. Os três da primeira aula mexiam em métodos diferentes e não deram conflito.
>
> Na segunda aula, dois pedidos mudaram o método `Classificar`. O GitHub não deixou juntar. Lemos os dois lados, escrevemos uma versão com `OBSERVAR` e `OK` e conferimos cinco casos de teste.
>
> Para a equipe da empresa: mudanças pequenas, juntar logo e testar depois de cada junção.

**O que devolver hoje, em uma pergunta:** "como vocês provam esta frase?", "isto é um fato ou uma opinião?", "quem ler vai achar que a culpa é de alguém?".

---

## 6. AT06 — O conflito que o Git não vê

3. **Sim**, as duas funcionam separadas. A `conta-observar` mostra `Leituras para observar: 4`.
5. **Não** aparece `CONFLICT`. Ao compilar: `error CS0103: O nome "TemperaturaDeObservacao" não existe no contexto atual`.
6. Uma *branch* trocou o nome em dois lugares. A outra usou o nome antigo num método **novo**, longe dali. Nenhuma linha foi mudada pelas duas. **O Git compara textos, e não sabe o que o programa quer dizer.**
7. Trocar `TemperaturaDeObservacao` por `LimiteDeObservacao` no método `MostrarObservacoes`. Solução em `Codigo/AT06_depois_da_juncao`.

**Erro comum:** começar a segunda *branch* sem voltar para a `main`. As mudanças vão uma em cima da outra, e o problema não aparece.

**O `--no-edit`** aceita a mensagem que o Git propõe e evita que um editor abra no Terminal.

---

## 7. AT07 — A AT04 em passos menores

- **Passo 6:** o lado de cima quer `OK`; o de baixo, `OBSERVAR`.
- **Passo 8** é o único que pede decisão. Se o aluno travar, use o teste de mesa com 69,5: "ele é 70 ou mais? É 66 ou mais? Então, que palavra?". O `return "normal";` sai, porque a operação pediu outra palavra.

---

## 8. O grupo de quatro pessoas

A quarta pessoa recebe `../Grupo_de_Quatro/pedido_4.txt`, *branch* `nome-da-linha`: o título passa a `Linha de prensas 1`. Ele se junta sem conflito, em qualquer ordem. Na AT04, ela cria `resolucao-4`. Na AT05, a quarta pessoa começa um arquivo novo, `4_fontes.md`, com os endereços e as datas de acesso do Quadro, parte 6.

---

## 9. Verificação do Material Teórico (seção 16)

1. Porque escolher errado apagaria o trabalho de alguém. Ele não sabe o que cada pessoa queria.
2. Não. Só quando as mudanças estão na mesma linha ou em linhas vizinhas.
3. O que está na *branch* em que você está.
4. Ler, escrever, executar e gravar.
5. Não. Falta executar e conferir os casos de teste: um dos lados pode ter sumido sem aviso.
6. Grava com a marca dentro, sem avisar. Quem reclama é o compilador.
7. Pergunta a quem marcou o treino. O arquivo não diz qual horário vale.
8. Para avisar ao Git que aquele arquivo está resolvido.
9. `git merge --abort`, antes do commit.
10. Duas destas: começar com `git pull`; mudanças pequenas; juntar logo; combinar antes quem mexe onde.
