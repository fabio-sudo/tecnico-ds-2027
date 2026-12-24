# Aula 18 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA4 — A semana perdida da equipe de manutenção**

> Pessoas, times, empresa e dados **fictícios**, criados para fins didáticos. Crie a pasta `LOG\Aula18` e copie para ela os arquivos de hoje.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | A jogada de treino: criar, trocar e juntar *branches* | Individual, no Terminal e no Bloco de Notas | 26 min | E2 |
| AT02 | O repositório do trio | Em trios, cada um no seu computador | 25 min | E3 |
| AT03 | A minha melhoria e o meu *pull request* | Individual, dentro do repositório do trio | 30 min | E4 |
| AT04 | O VAR do código: treino de revisor | Em trios, com as cartas | 19 min | E5 |
| AT05 | **Desafio:** revisar o colega, responder e juntar | Em trios, no site e no Visual Studio | 40 + 10 min | E6 e E7 |
| AT06 | Complementar: a quarta melhoria | Individual, com um colega que revisa | 20 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: o caminho em passos menores | Individual, com o docente | O mesmo da AT03 e da Parte D da AT05 | Junto com elas, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- pasta `Codigo_Fonte`: `AT01_JogadaDeTreino`, `Monitor_do_Trio`, `Melhorias` e `modelo_pull_request.txt`;
- `Atividades/Cartas_O_VAR_do_Codigo.pdf`: os 8 comentários e os 2 códigos da AT04;
- `Atividades/Lista_do_Revisor.pdf`: fica na mesa na AT04 e na AT05;
- `Atividades/Folha_do_Pull_Request.pdf`: só para o dia sem internet.

**O trio** é o mesmo da Aula 17. Escolham os números agora. Eles valem para a aula toda:

| | Nome | Usuário no GitHub |
|---|---|---|
| **Pessoa 1** | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| **Pessoa 2** | | |
| **Pessoa 3** | | |

---

## AT01 — A jogada de treino

- **Contextualização:** o time tem um plano de jogo para a final de domingo. Você quer testar um escanteio diferente, sem riscar o plano que já funciona.
- **Objetivo:** criar uma *branch*, ver a pasta mudar, juntar o que deu certo e jogar fora o que não deu.
- **Tempo estimado:** 26 min (Parte A 12, Parte B 8, Parte C 6).
- **Recursos:** Terminal; Bloco de Notas; pasta `AT01_JogadaDeTreino`; Material Teórico, seções 2 a 4; Guia do Git, seções 30 e 31.
- **Conhecimentos envolvidos:** 7.2 Pull Requests (PC p. 30): a *branch* é o que o *pull request* pede para juntar.
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** pasta `AT01_JogadaDeTreino` copiada para `LOG\Aula18`.
- **Entregáveis:** as respostas das três partes.
- **Critérios de avaliação:** formativa, sem nota. O aluno diz em que *branch* está e explica por que o arquivo muda.
- **Evidências esperadas:** o histórico no fim da Parte B e as respostas.

#### Parte A — Treine sem riscar o plano (12 min)

1. Abra `plano_de_jogo.txt`, leia e **feche**. Abra o Terminal na pasta e crie o repositório:

```text
git init
git branch -M main
git config user.name "Seu Nome"
git config user.email "seu.email@exemplo.com"
git add .
git commit -m "Plano de jogo da final"
```

2. Crie a *branch* e confira onde está: `git switch -c treino-escanteio` e depois `git branch`. Onde está o asterisco? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. No Bloco de Notas, troque `Escanteio: bola curta` por `Escanteio: bola no segundo poste`. **Salve e feche** o Bloco de Notas.
4. Grave: `git add .` e `git commit -m "Treina o escanteio no segundo poste"`. Que nome aparece dentro dos colchetes da resposta? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. **Dê o seu palpite antes de fazer.** De volta à `main`, o arquivo vai mostrar: ( ) bola curta ( ) segundo poste
6. Confira: `git switch main` e depois `type plano_de_jogo.txt`. Apareceu: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
7. A sua mudança foi perdida? Onde ela está? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
8. Volte à *branch* para ter certeza: `git switch treino-escanteio` e `type plano_de_jogo.txt`.

#### Parte B — Deu certo: junte (8 min)

O time gostou da jogada. Ela vai para o plano oficial.

1. Vá para quem **recebe** a mudança: `git switch main`.
2. Junte: `git merge treino-escanteio`.
3. Confira com `type plano_de_jogo.txt`. O que mudou na `main`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. A *branch* já cumpriu o papel dela. Apague: `git branch -d treino-escanteio`.
5. Veja o histórico: `git log --oneline`. O commit do treino continua lá? ( ) Sim ( ) Não

#### Parte C — Não deu certo: jogue fora (6 min)

1. Crie `treino-lateral`, troque `Lateral: Leo` por `Lateral: Bia`, salve, feche e grave `Treina a Bia na lateral`.
2. O time não gostou. Volte para a `main`. Quem está na lateral? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Tente apagar: `git branch -d treino-lateral`. O que o Git está protegendo? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Você tem certeza. Use `git branch -D treino-lateral`, com D maiúsculo.
5. **Para pensar:** na semana perdida, o que teria mudado se cada técnico tivesse a sua *branch*?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

<div style="break-before: page"></div>

## AT02 — O repositório do trio

- **Contextualização:** a Metalúrgica Horizonte pediu melhorias numa versão curta do Monitor de Turno. O trio vai trabalhar no mesmo código, e não em três cópias.
- **Objetivo:** ter um repositório privado na nuvem, com as três pessoas dentro e o programa executando nos três computadores.
- **Tempo estimado:** 25 min (Parte A 14, Parte B 7, Parte C 4).
- **Recursos:** Visual Studio; Terminal; navegador, com a conta do GitHub da Aula 15; pasta `Monitor_do_Trio`; Guia do Git, seções 21, 22, 25 e 26.
- **Conhecimentos envolvidos:** 7.2 Pull Requests (PC p. 30). Retomado: 7.1.1 Github (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** o trio formado; os três usuários do GitHub anotados na capa deste caderno.
- **Entregáveis:** o repositório `monitor-do-trio`, privado, com o trio e o docente.
- **Critérios de avaliação:** formativa, sem nota. Os três computadores têm o mesmo programa, ligado ao mesmo repositório.
- **Evidências esperadas:** a tabela da Parte C.

#### Parte A — Pessoa 1 cria, pessoas 2 e 3 preparam (14 min)

**Pessoa 1**

1. Copie a pasta `Monitor_do_Trio` para `LOG\Aula18`. Abra `MonitorDoTrio.slnx` e execute (Ctrl + F5).
2. Abra o Terminal na pasta `Monitor_do_Trio` e grave o ponto de partida:

```text
git init
git branch -M main
git config user.name "Seu Nome"
git config user.email "seu.email@exemplo.com"
dotnet new gitignore
git add .
git status
git commit -m "Monitor do trio: ponto de partida"
```

3. No `git status`, aparece alguma pasta `bin` ou `obj`? Se aparecer, pare e chame o docente.
4. No site, crie o repositório `monitor-do-trio`, **privado** e **vazio**: sem README e sem mais nada (Guia do Git, seção 21).
5. Ligue e envie, com o endereço do **seu** repositório:

```text
git remote add origin https://github.com/SEU-USUARIO/monitor-do-trio.git
git push -u origin main
```

6. Convide as pessoas 2 e 3 e o docente (Guia do Git, seção 26). Confira cada usuário **letra por letra**.

**Pessoas 2 e 3**, enquanto isso, leem `Monitor_do_Trio\MonitorDoTrio\Program.cs` e `README.md` no Bloco de Notas, e respondem para o trio:

| Pergunta | Resposta |
|---|---|
| Que método mostra o título? | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Qual é o limite do alerta, e onde ele está escrito? | |
| O que o README pede antes de juntar uma mudança? | |

#### Parte B — Pessoas 2 e 3 entram (7 min)

1. Aceitem o convite, que chega por **e-mail**.
2. No Terminal, na pasta `LOG\Aula18`, tragam o repositório. O endereço é o da pessoa 1:

```text
git clone https://github.com/USUARIO-DA-PESSOA-1/monitor-do-trio.git
cd monitor-do-trio
git config user.name "Seu Nome"
git config user.email "seu.email@exemplo.com"
```

3. Abram `MonitorDoTrio.slnx` nessa pasta e executem.

#### Parte C — Os três prontos? (4 min)

Cada um digita `git status` na pasta do repositório. A resposta esperada é `Your branch is up to date with 'origin/main'`.

| Confira | Pessoa 1 | Pessoa 2 | Pessoa 3 |
|---|---|---|---|
| O programa executa e mostra 4 alertas | ( ) | ( ) | ( ) |
| O `git status` deu a resposta esperada | ( ) | ( ) | ( ) |
| O repositório é privado e o docente foi convidado | ( ) | | |

---

<div style="break-before: page"></div>

## AT03 — A minha melhoria e o meu *pull request*

- **Contextualização:** a empresa pediu três melhorias. Cada pessoa faz uma, ao mesmo tempo, no mesmo arquivo `Program.cs`. Na semana perdida, foi aí que tudo deu errado.
- **Objetivo:** fazer a sua mudança numa *branch*, enviar e pedir para juntar.
- **Tempo estimado:** 30 min (Parte A 5, Parte B 12, Parte C 5, Parte D 8).
- **Recursos:** Visual Studio; Terminal; navegador; `Melhorias/melhoria_1.txt`, `melhoria_2.txt` ou `melhoria_3.txt`; `modelo_pull_request.txt`; Guia do Git, seções 30 a 33.
- **Conhecimentos envolvidos:** 7.2 Pull Requests (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** AT02 terminada nos três computadores.
- **Entregáveis:** um *pull request* aberto por pessoa, com título e descrição.
- **Critérios de avaliação:** formativa. Começa o critério **LOG-SA4-CR01**: "Abre pull request com título e descrição da mudança e responde aos comentários da revisão."
- **Evidências esperadas:** o *pull request* no site.

#### Parte A — Quem faz o quê (5 min · em trio)

A pessoa 1 fica com a melhoria 1; a 2, com a 2; a 3, com a 3. Cada um lê o seu arquivo em voz alta. Completem juntos:

| | O que a tela vai ganhar | *Branch* | Em que método |
|---|---|---|---|
| Pessoa 1 | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Pessoa 2 | | | |
| Pessoa 3 | | | |

Duas pessoas vão mexer no mesmo método? ( ) Sim ( ) Não

> **O rascunho funciona, mas não está perfeito, de propósito.** Cole do jeito que está. Se achar alguma coisa, guarde segredo: quem vai achar é o seu colega, na revisão.

#### Parte B — Na minha *branch* (12 min · individual)

1. Crie a *branch* da sua melhoria: `git switch -c NOME-DA-BRANCH`. Confira com `git branch`.
2. No Visual Studio, cole o código no lugar que o seu arquivo indica. Se o Visual Studio avisar que o arquivo mudou, aceite recarregar.
3. Execute (Ctrl + F5). Na tela deve aparecer, além do que já havia:

| Melhoria | A linha para conferir |
|---|---|
| 1 | `Leituras recebidas: 12 de 12`, embaixo do nome do programa |
| 2 | `P-07  hora 2  69,5 °C  normal (faltam 0,5 °C)` |
| 3 | `Maior do turno: 74,5 °C, na P-07`, no fim |

4. Veja o que mudou: `git diff`. Só há linhas com `+`? ( ) Sim ( ) Não. Se houver uma linha com `-`, veja se não apagou nada sem querer.
5. Grave, com a mensagem que está no seu arquivo:

```text
git add .
git commit -m "A MENSAGEM DO SEU ARQUIVO"
```

#### Parte C — Envie a *branch* (5 min · individual)

1. Digite `git push -u origin NOME-DA-BRANCH`.
2. O envio foi recusado, como na demonstração da Aula 17? ( ) Sim ( ) Não. Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. No site, a `main` já tem a sua melhoria? ( ) Sim ( ) Não

#### Parte D — Peça para juntar (8 min · individual)

1. No site, abra o repositório do trio e clique em **Compare & pull request**.
2. Confira: `base: main` e `compare:` com a **sua** *branch*.
3. Escreva o título. Quem lê só o título precisa saber o que mudou.
4. Escreva a descrição, com as três partes de `modelo_pull_request.txt`: o que mudou, por que e como testei. **Com as suas palavras.**
5. Clique em **Create pull request**. O número do meu *pull request*: #\_\_\_\_\_\_
6. **Não junte ainda.** Falta a revisão.

---

<div style="break-before: page"></div>

## AT04 — O VAR do código: treino de revisor

- **Contextualização:** o VAR revisa o lance, e não o jogador. O trio treina antes, com código de mentira.
- **Objetivo:** reconhecer o comentário que ajuda e escrever o seu, com Vi, Por quê e Sugestão.
- **Tempo estimado:** 19 min (Parte A 8, Parte B 11).
- **Recursos:** as cartas; `Lista_do_Revisor.pdf`; Material Teórico, seções 9 a 12. Sem computador.
- **Conhecimentos envolvidos:** 3.8 Técnicas de código limpo (*clean code*) (PC p. 30); 7.2 Pull Requests (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB11 — Aplicar técnicas de código limpo (clean code) (PC p. 30); LOG-CS03 — Demonstrar inteligência emocional (PC p. 30).
- **Requisitos:** nenhum.
- **Entregáveis:** a classificação da Parte A e um comentário de cada pessoa, na Parte B.
- **Critérios de avaliação:** formativa. Prepara o critério **LOG-SA4-CR04**: "A revisão de código aponta problemas de código limpo com sugestões concretas (rubrica de 4 níveis)."
- **Evidências esperadas:** as duas tabelas.

#### Parte A — Oito comentários (8 min)

Ponham o código do **placar do vôlei** no meio da mesa. Os comentários A a H são de pessoas que revisaram esse código. Leiam um por vez e façam três montes:

| Monte | O comentário... | Letras |
|---|---|---|
| **Ajuda** | Diz o que viu e dá para fazer alguma coisa com ele | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| **Vago** | Não ofende, mas ninguém sabe o que fazer | |
| **Fala da pessoa ou ofende** | Quem recebe se defende, e o código continua igual | |

1. Um dos comentários que ajudam **não pede mudança nenhuma**. Qual? \_\_\_\_ Por que ajuda?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

2. Escolham um comentário **vago** e completem, para ele passar a ajudar:

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

#### Parte B — Agora o comentário é de vocês (11 min)

Usem o código da **barra de vida**. O programa funciona. Ele tem pelo menos três coisas que uma revisão apontaria: **uma para cada pessoa**. Combinem quem fica com qual e escrevam sozinhos:

| | O meu comentário, na linha \_\_\_\_\_\_ |
|---|---|
| **Vi** | <br><br><br>&nbsp; |
| **Por quê** | <br><br><br>&nbsp; |
| **Sugestão** | <br><br><br>&nbsp; |

Leiam em voz alta. Quem ouve responde: **eu saberia o que fazer?** e **eu gostaria de receber?** Se algum for "não", reescrevam.

Uma coisa que está **boa** nesse código: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

<div style="break-before: page"></div>

## AT05 — Desafio: revisar o colega, responder e juntar

- **Contextualização:** os três *pull requests* estão abertos. Os rascunhos executam, mas têm problemas que vão dar trabalho para quem mexer depois. Ninguém junta sem revisão.
- **Objetivo:** revisar o código de um colega, responder à revisão do seu, juntar as três melhorias e trazer o resultado para os três computadores.
- **Tempo estimado:** 40 min (Parte A 15, Parte B 15, Parte C 10) e, na E7, 10 min (Parte D).
- **Recursos:** navegador; Visual Studio; Terminal; `Lista_do_Revisor.pdf`; Guia do Git, seções 34 a 38.
- **Conhecimentos envolvidos:** 7.2 Pull Requests; 3.8 Técnicas de código limpo (*clean code*) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento; LOG-CB11 — Aplicar técnicas de código limpo (clean code); LOG-CS03 — Demonstrar inteligência emocional (PC p. 30).
- **Requisitos:** os três *pull requests* da AT03 abertos; AT04 feita.
- **Entregáveis:** a revisão no *pull request* do colega; as respostas e a correção no seu; os três *pull requests* juntados.
- **Critérios de avaliação:** **LOG-SA4-CR01**, registrado hoje; primeira amostra do **LOG-SA4-CR04** e observação do **LOG-SA4-CR05**.
- **Evidências esperadas:** os três *pull requests*, com a conversa; a tela final do programa.

#### Parte A — Revise (15 min)

| Quem revisa | O *pull request* de |
|---|---|
| Pessoa 1 | Pessoa 2 |
| Pessoa 2 | Pessoa 3 |
| Pessoa 3 | Pessoa 1 |

1. Abra o *pull request* do colega e leia o **título e a descrição**. Você entendeu o que mudou antes de ver o código?
2. Abra a aba **Files changed**. Siga a Lista do Revisor, parte 1, item por item.
3. Passe o mouse na linha, clique no **+** azul e escreva: **Vi, Por quê, Sugestão**. No primeiro comentário, clique em **Start a review**. Nos outros, em **Add review comment**.
4. Deixe **pelo menos dois** comentários em linhas. Só vale o que você sabe explicar.
5. Clique em **Submit review**. No comentário geral, diga **o que está bom**. Deixe marcado **Comment** e envie.

#### Parte B — Responda e corrija (15 min)

1. Abra o **seu** *pull request*, na aba **Conversation**. Leia tudo antes de responder.
2. Decida, para cada comentário: concordo, penso diferente ou não entendi (Lista do Revisor, parte 3).
3. No computador, confira com `git branch` se está na **sua** *branch*. Corrija, execute e envie:

```text
git add .
git commit -m "Revisão: O QUE VOCÊ CORRIGIU"
git push
```

4. No site, **responda a cada comentário** (**Reply**). A resposta diz o que você fez, ou por que não fez.

| O comentário que recebi | O que decidi | Por quê |
|---|---|---|
| \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_<br><br>&nbsp; | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| <br><br>&nbsp; | | |

#### Parte C — Junte, um de cada vez (10 min)

Na ordem: primeiro o da pessoa 1, depois o da 2, depois o da 3. **Os três olham para a mesma tela.**

1. **Quem revisou** confere a correção, clica em **Resolve conversation** em cada conversa, abre **Submit review** de novo, marca **Approve** e envia.
2. **Quem escreveu** clica em **Merge pull request**, em **Confirm merge** e, no fim, em **Delete branch**.
3. Passem para o próximo.

> Se aparecer `This branch has conflicts`, **parem** e chamem o docente. Não deve acontecer hoje.

#### Parte D — Traga para o seu computador (10 min · na E7, todos)

1. O que o seu programa vai mostrar **antes** de você trazer? O seu palpite: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Volte para a `main` e traga:

```text
git switch main
git pull
```

3. Execute. Marque o que aparece na tela: ( ) Leituras recebidas ( ) faltam ... °C ( ) Maior do turno
4. Quantas dessas três linhas você escreveu? \_\_\_\_\_\_ E como as outras chegaram ao seu computador? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. Veja o desenho das *branches*: `git log --oneline --graph`. Aperte `q` para sair.
6. Apague a *branch* que já foi juntada: `git branch -d NOME-DA-BRANCH`.
7. **Compare com a semana perdida:** três pessoas mudaram o mesmo arquivo no mesmo dia. Quantas mudanças sumiram hoje? \_\_\_\_\_\_ O que foi diferente? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

<div style="break-before: page"></div>

## AT06 — Complementar: a quarta melhoria

- **Contextualização:** a supervisão gostou das três melhorias e pediu mais uma: a **média** das temperaturas do turno.
- **Objetivo:** fazer o caminho inteiro sem roteiro, e usar a **sugestão** do GitHub.
- **Tempo estimado:** 20 min.
- **Recursos:** Visual Studio; Terminal; navegador; Guia do Git, seções 30 a 38.
- **Conhecimentos envolvidos:** 7.2 Pull Requests; 3.8 Técnicas de código limpo (*clean code*) (PC p. 30). Retomado: 3.5 Laços de repetição (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento; LOG-CB11 — Aplicar técnicas de código limpo (clean code) (PC p. 30).
- **Requisitos:** AT05 terminada pelo trio, com a `main` atualizada.
- **Entregáveis:** o quarto *pull request*, juntado.
- **Critérios de avaliação:** formativa, sem nota. A média tem o seu próprio método, sem número solto.
- **Evidências esperadas:** a tela do programa e o *pull request*.

A última linha da tela deve ficar assim:

```text
Média do turno: 67,6 °C
```

1. Crie a *branch* `melhoria-media` **a partir da `main` atualizada**.
2. Escreva o método `MostrarMedia()` e chame-o embaixo das outras chamadas, no começo do arquivo. Você decide os nomes das variáveis: capriche, porque vão revisar.
3. Envie e abra o *pull request*, com as três partes da descrição.
4. Quem revisa usa uma **sugestão** em pelo menos uma linha (Guia do Git, seção 36). Quem escreveu lê e, se concordar, clica em **Apply suggestion**.
5. **Atenção:** a sugestão aceita criou um commit **no site**. Antes de mexer de novo no Visual Studio, faça `git pull`. O que aconteceria sem ele? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT07 — Apoio: o caminho em passos menores

- **Contextualização:** é o mesmo caminho da AT03 e da Parte D da AT05, com um comando por vez e a resposta esperada ao lado.
- **Objetivo:** chegar ao *pull request* sem se perder entre o Terminal, o Visual Studio e o site.
- **Tempo estimado:** o mesmo da AT03 e da Parte D da AT05.
- **Recursos:** os mesmos; Guia do Git, seções 30 a 38.
- **Conhecimentos envolvidos:** 7.2 Pull Requests (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** AT02 terminada.
- **Entregáveis:** os mesmos.
- **Critérios de avaliação:** os mesmos. O apoio não diminui o que o aluno atinge.
- **Evidências esperadas:** a tabela com os passos marcados e o *pull request*.

A minha *branch* é: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Escreva esse nome onde estiver `BRANCH`.

| Passo | Onde | Faça | Deve aparecer | Feito |
|---|---|---|---|---|
| 1 | Terminal | `git switch -c BRANCH` | `Switched to a new branch` | ( ) |
| 2 | Terminal | `git branch` | O asterisco ao lado da sua *branch* | ( ) |
| 3 | Visual Studio | Cole o código e execute | A linha nova na tela | ( ) |
| 4 | Terminal | `git add .` | Nada. É assim mesmo | ( ) |
| 5 | Terminal | `git commit -m "MENSAGEM"` | O nome da sua *branch* entre colchetes | ( ) |
| 6 | Terminal | `git push -u origin BRANCH` | `[new branch]` | ( ) |
| 7 | Site | **Compare & pull request** | O formulário, com `base: main` | ( ) |
| 8 | Site | Título e descrição, e **Create pull request** | `Open`, em verde | ( ) |
| | | **Agora, a revisão do colega e a junção** | | |
| 9 | Terminal | `git switch main` | `Switched to branch 'main'` | ( ) |
| 10 | Terminal | `git pull` | `Fast-forward` e `Program.cs` | ( ) |
| 11 | Visual Studio | Execute | As três melhorias | ( ) |

Travou? Digite `git status`. Quase sempre a resposta diz onde você está e o que falta.

---

<div style="break-before: page"></div>

## Confira o seu *pull request*

Nome: ______________________________ *Pull request* nº: ________

É o critério **LOG-SA4-CR01**. Marque o que você já fez. A última coluna é do docente.

| O meu *pull request*... | Eu | Docente |
|---|---|---|
| 1. sai de uma *branch* minha, e não da `main` | ( ) | ( ) |
| 2. tem um título que diz o que mudou | ( ) | ( ) |
| 3. tem descrição: o que mudou, por que e como testei | ( ) | ( ) |
| 4. tem resposta minha em todos os comentários | ( ) | ( ) |
| 5. recebeu a correção na mesma *branch*, ou o motivo de não corrigir | ( ) | ( ) |

## Semáforo da aula

Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei criar uma *branch* e explicar por que a pasta muda. | | | |
| 2. Sei abrir um *pull request* com título e descrição. | | | |
| 3. Sei comentar com Vi, Por quê e Sugestão. | | | |
| 4. Sei receber um comentário, corrigir e responder. | | | |
| 5. Sei trazer para o meu computador o que a equipe juntou. | | | |

Na revisão de hoje, um comentário que me ajudou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
