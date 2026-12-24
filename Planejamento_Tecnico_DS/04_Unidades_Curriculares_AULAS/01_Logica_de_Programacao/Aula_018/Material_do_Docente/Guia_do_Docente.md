# Guia do docente — tutorial para aplicar a Aula 18 (LOG-A018) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_018.md`;
> - lista P1 a P5, rubrica, observação e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_018.md`;
> - textos para colar na demonstração: `Demonstracao_Cantina_do_Time/Roteiro_da_Demonstracao.txt`;
> - guia da ferramenta: Git, seções 30 a 40;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (48 slides).
>
> **Sobre o que foi testado.** Os programas, os comandos e o caminho inteiro no site foram executados em 24/12/2026, num repositório privado de teste. **Uma conta só fez os dois papéis.** Por isso, dois passos não foram testados: **Approve** com uma segunda conta e o aceite do convite. Teste os dois na véspera, com um colega.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-5 | A pergunta que ficou | Por que o segundo envio foi recusado | Quadros da Aula 17 | "Os dois enviavam para a mesma linha" |
| E2 | 35 | 6-13 | **Atividade 1** — A jogada de treino | Criar, trocar, juntar e apagar uma *branch* | **Terminal**; Bloco de Notas | "A mudança não sumiu: está na outra *branch*" |
| E3 | 30 | 14-17 | **Atividade 2** — O repositório do trio | Um repositório privado, três pessoas | **GitHub**; Terminal | O mesmo programa nos três computadores |
| E4 | 40 | 18-26 | Demonstração; **Atividade 3** — O meu *pull request* | Mudar na *branch*, enviar e pedir para juntar | **Visual Studio**; Terminal; **GitHub** | Um *pull request* por pessoa, com título e descrição |
| — | 15 | 27 | Intervalo | — | — | — |
| E5 | 25 | 28-32 | **Atividade 4** — O VAR do código | Comentar o código, e não a pessoa | **Cartas**; Lista do Revisor | Um comentário com Vi, Por quê e Sugestão |
| E6 | 50 | 33-41 | Demonstração; **Atividade 5** — Revisar, responder e juntar | Revisar, responder, corrigir e juntar | **GitHub**; Visual Studio | Três pedidos juntados, todos com conversa |
| E7 | 15 | 42-44 | Atividade 5, Parte D — Trazer | `git pull` | Terminal; Visual Studio | As três melhorias nos três computadores |
| E8 | 15 | 45-48 | Fechamento | — | Última folha do caderno | A conferência e o semáforo |

Soma: 15 + 35 + 30 + 40 + 25 + 50 + 15 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Uma frase para repetir o dia todo:** "o VAR revisa o lance, e não o jogador".

**O caminho da aula.** Cada atividade usa a anterior:

| Etapa | O que entra | Onde volta |
|---|---|---|
| AT01 | A *branch*, num arquivo de texto | É onde cada um faz a melhoria (AT03) |
| AT02 | O repositório do trio | Recebe os três *pull requests* (AT03) |
| AT03 | O rascunho e o pedido para juntar | São revisados pelo colega (AT05) |
| AT04 | O comentário que ajuda, com código de mentira | É o que se escreve na revisão de verdade (AT05) |
| AT05 | As três melhorias na `main` | A Aula 19 começa deste repositório |

---

## 2. Antes da aula

### Uma semana antes

- [ ] Conferir se cada **usuário do GitHub** recolhido na Aula 17 existe. Um erro de letra custa dez minutos na E3.
- [ ] Combinar com a coordenação o uso das contas pessoais, inclusive dos alunos menores de idade (PEN-10). Os repositórios são privados.
- [ ] Pedir à TI o acesso a `github.com` e confirmar que a janela do login do Git abre (PEN-05).
- [ ] Ler os Quadros da Aula 17 e escrever em cada um: um ponto forte e um item para completar.
- [ ] Rever os trios. Faltou gente? Uma dupla faz as melhorias 1 e 2, e um revisa o outro. Com quatro pessoas, a quarta recebe `Grupo_de_Quatro/melhoria_4.txt`.

### Um dia antes

- [ ] **Criar o repositório da demonstração** (15 min). No site, crie `cantina-do-time`, **privado** e **vazio**. Copie a pasta `Demonstracao_Cantina_do_Time/Cantina` para `C:\LOG\cantina-do-time\Cantina`. No Terminal, em `C:\LOG\cantina-do-time`:

```text
git init
git branch -M main
git config user.name "Seu Nome"
git config user.email "seu.email@exemplo.com"
dotnet new gitignore
git add .
git commit -m "Cantina do time"
git remote add origin https://github.com/SEU-USUARIO/cantina-do-time.git
git push -u origin main
```

- [ ] **Ensaiar com um colega**, em outra conta: ele aceita o convite, comenta e clica em **Approve**. São os dois passos que não foram testados neste material.
- [ ] Fazer a AT01 e a AT03 num computador do laboratório.
- [ ] Imprimir, por trio: as cartas (`../Atividades/Cartas_O_VAR_do_Codigo.pdf`, 2 páginas; corte na linha tracejada) e três cópias da Lista do Revisor (`../Atividades/Lista_do_Revisor.pdf`).
- [ ] Imprimir, por aluno: o caderno, da AT01 à AT05, e a última folha **separada**, porque ela é recolhida. Para quem precisar: a AT07.
- [ ] Imprimir para o caso de a internet cair: a Folha do Pull Request, uma por aluno.
- [ ] Compactar `Codigo_Fonte` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`, e **depois** da aula.

<img src="../Atividades/img/cartas_comentarios.png" alt="As oito cartas de comentários, de A a H, sobre o código do placar do vôlei" width="600">

### No dia, antes de os alunos chegarem (10 min)

- [ ] Entrar no GitHub no computador do projetor. **Cuidado:** o passo **Confirm merge** mostra o e-mail da sua conta na tela.
- [ ] Abrir, lado a lado: o Terminal em `C:\LOG\cantina-do-time`, o Visual Studio com o projeto `Cantina` e o navegador no repositório. Letra grande nos três.
- [ ] Abrir `Roteiro_da_Demonstracao.txt` no Bloco de Notas, para copiar.
- [ ] Deixar `Gabaritos` numa pasta sua, **fechada**.
- [ ] Pôr os Quadros da Aula 17 em ordem, por trio.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT01 e a AT03 | 1h15 | 30 min |
| Criar o repositório da demonstração e ensaiar com um colega | 40 min | 15 min |
| Imprimir e cortar as cartas | 15 min | 5 min |
| Conferir os usuários do GitHub | cerca de 1 min por aluno | o mesmo |
| Depois da aula: conferir os *pull requests* e contar o semáforo | cerca de 3 min por aluno | o mesmo |

---

## 3. Passo a passo da aula

### E1 — A pergunta que ficou (15 min · slides 1 a 5)

1. **A frase mais vermelha (4 min · slides 1 e 2).** Diga qual frase do semáforo da Aula 17 teve mais vermelhos e responda com um exemplo. Se foi o `git diff`, por exemplo, mostre um. Uma frase só.
2. **A pergunta (4 min · slide 3).** "Na última aula, o computador 2 foi recusado. Como ele consegue enviar?" Aceite palpites. Alguém vai dizer "manda à força". Pergunte: "e o trabalho do computador 1?". Conclua: **o problema é que os dois enviavam para a mesma linha. E se cada um tivesse a sua?**
3. **Os Quadros (4 min · slide 4).** Devolva. O item para completar fica para casa ou para a Aula 20, no parecer. Mostre as atividades de hoje.
4. **Os números (3 min · slide 5).** Cada trio escolhe as pessoas 1, 2 e 3, e anota na capa do caderno. **A pessoa 1 cria o repositório:** é melhor que seja alguém que consegue entrar na conta sem ajuda. Todos copiam os arquivos para `LOG\Aula18`.

### E2 — A jogada de treino (35 min · slides 6 a 13)

#### Atividade 1 — A jogada de treino (AT01 · 26 min)

| | |
|---|---|
| **O que vai ser ensinado** | A *branch* é uma linha à parte. Ao trocar de *branch*, o Git troca o que está nos arquivos |
| **Ferramenta** | Terminal e Bloco de Notas, um computador por pessoa |
| **O que esperar do aluno** | "O arquivo voltou a mostrar bola curta, mas a minha mudança está na outra *branch*" |

1. **A ideia (3 min · slides 6 e 7).** "O time quer testar um escanteio novo. Vocês riscam o plano oficial antes de saber se funciona?" Siga o desenho com o dedo: sai da linha, treina, volta.

<img src="../img/jogada_de_treino.png" alt="A linha azul é a main, o plano oficial. A linha laranja sai dela, tem a jogada nova e volta para a main com o git merge" width="560">

2. **Como fazer (3 min · slides 8 e 9).** Mostre os três comandos: criar, conferir, voltar. Escreva no quadro: `git branch` = **onde eu estou?**
3. **Parte A (12 min).** Insista em **salvar e fechar** o Bloco de Notas: é a causa de quase todos os problemas. No passo 5, ninguém executa antes de marcar o palpite. Quando a maioria chegar ao passo 6, pare: "quem marcou segundo poste?". Só então mostre o **slide 10**: a pasta é a mesma, o Git troca o que está dentro.
4. **Parte B (8 min · slide 11).** A pergunta que evita o erro mais comum: "**quem recebe a mudança? Então vá para lá primeiro**".
5. **Parte C (6 min · slide 12).** O Git recusa apagar. Leia a mensagem com a turma: ele está protegendo um trabalho que não existe em nenhum outro lugar.
6. **Conversa (3 min · slide 13).** "Na semana perdida, o que mudaria se cada técnico tivesse a sua *branch*?" As três correções e o título novo existiriam ao mesmo tempo. **E o que ainda faltaria?** Alguém para juntar com cuidado. É a próxima etapa.

**Erros que vão aparecer:**

| O que aparece | Causa | Pergunta |
|---|---|---|
| Na `main`, o arquivo já mostra "segundo poste" | Faltou o commit na *branch*. A mudança veio junto | "O que o `git status` diz?" |
| O Bloco de Notas continua mostrando o texto antigo | Ele não se atualiza sozinho | "Você fechou e abriu de novo?" Fechar **sem salvar** |
| `fatal: a branch named '...' already exists` | Usou `-c` para voltar | "Você quer criar ou quer ir para lá?" |
| `Already up to date.` no `git merge` | Juntou estando na própria *branch* | "Onde está o asterisco?" |
| `Author identity unknown` | Pulou o `git config` | "Que linha do bloco ficou para trás?" |

### E3 — Um repositório para o trio (30 min · slides 14 a 17)

#### Atividade 2 — O repositório do trio (AT02 · 25 min)

| | |
|---|---|
| **O que vai ser ensinado** | Pôr três pessoas no mesmo repositório privado |
| **Ferramenta** | GitHub, Terminal e Visual Studio |
| **O que esperar do aluno** | Os três computadores com o mesmo programa e a resposta `up to date with 'origin/main'` |

1. **Quem faz o quê (3 min · slides 14 a 16).** A pessoa 1 cria. As outras duas **leem o programa** enquanto esperam. Diga os três cuidados: **privado**, **vazio**, usuário **letra por letra**.
2. **Parte A (14 min).** Comece pelas pessoas 1. Olhe o `git status` antes do commit: não pode ter `bin` nem `obj`. Depois, olhe a tela de criação: **Private** marcado.
3. **Parte B (7 min).** O convite chega por e-mail. Quem não achar abre o endereço do repositório com `/invitations` no fim. **Este caminho segue a documentação e não foi testado:** confira no ensaio.
4. **Parte C (4 min · slide 17).** Faça a turma toda digitar `git status` ao mesmo tempo. A resposta deve ser a mesma em todos os computadores.

**Erros que vão aparecer:**

| O que aparece | Causa | Pergunta |
|---|---|---|
| `repository not found` no `git clone` | O convite não foi aceito, ou o login é de outra conta | "Você consegue abrir o repositório no site?" |
| `rejected` no primeiro `git push` | O repositório foi criado com README | "Ele nasceu vazio?" Apague no site e crie de novo |
| `src refspec main does not match any` | Faltou o commit | "O que o `git log` mostra?" |
| O convite não chega | Usuário errado, ou caixa de spam | "Leia para mim, letra por letra" |
| Clonou dentro de outro repositório | O Terminal estava na pasta errada | "O que o `pwd` mostra?" |

**Um trio ficou para trás?** Uma pessoa faz a Parte C com quem já terminou. As melhorias podem começar com dois computadores prontos.

### E4 — Peça para juntar (40 min · slides 18 a 26)

#### Demonstração — Da *branch* ao *pull request* (8 min · slides 18 a 22)

Use a cantina. Mostre primeiro o caminho inteiro (slide 19), em um minuto:

<img src="../img/caminho_do_pull_request.png" alt="No computador: criar a branch, mudar e testar, enviar. No site: pedir para juntar, o colega revisa, juntar. De volta ao computador: todos trazem a main" width="600">

1. No Terminal: `git switch -c melhoria-total`.
2. No Visual Studio: cole as duas linhas do roteiro no fim do programa. Execute: `Total: 25,20`.
3. No Terminal: `git add .`, `git commit -m "Mostra o total do pedido"` e `git push -u origin melhoria-total`. "Foi recusado?" Não: **a linha é só minha**.
4. No site, atualize a página. O aviso amarelo aparece (slide 20). Clique em **Compare & pull request**.
5. Leia em voz alta: "a `main` recebe; a `melhoria-total` traz" (slide 21). Cole o título e a descrição do roteiro.
6. "O que falta nesta descrição?", com o slide 22: um pedido que diz só "mudanças" não ajuda ninguém. Clique em **Create pull request**. **Não junte:** ele será revisado depois do intervalo.

#### Atividade 3 — A minha melhoria e o meu *pull request* (AT03 · 30 min)

| | |
|---|---|
| **O que vai ser ensinado** | Fazer a mudança na própria *branch*, enviar e pedir para juntar |
| **Ferramenta** | Visual Studio, Terminal e GitHub, um computador por pessoa |
| **O que esperar do aluno** | Um *pull request* aberto, com um título claro e as três partes da descrição |

1. **Parte A (5 min · slides 23 e 24).** Diga antes: "**o rascunho funciona e não está perfeito, de propósito. Quem achar guarda segredo**". Se você não disser, metade da turma corrige antes, e não sobra o que revisar.
2. **Parte B (12 min · slide 25).** O primeiro comando é o que mais se esquece. Passe pelas mesas com uma pergunta só: "**mostre o seu `git branch`**".
3. **Parte C (5 min).** "Por que hoje ninguém foi recusado?" Cada um tem a sua linha.
4. **Parte D (8 min · slide 26).** Leia dois títulos em voz alta e pergunte ao trio: "o que mudou no programa?". Se ninguém souber, o título precisa de ajuste. O lápis ao lado do título corrige.
5. **Fechamento (2 min).** "A `main` já tem as melhorias?" Não. **Ninguém junta sem revisão.**

**Erros que vão aparecer:**

| O que aparece | Causa | O que fazer |
|---|---|---|
| Mudou o código, ainda na `main`, sem commit | Esqueceu o `git switch -c` | `git switch -c NOME`. A mudança vai junto |
| Fez o commit na `main` | O mesmo | `git switch -c NOME` e seguir. Não enviar a `main` |
| `has no upstream branch` | Digitou só `git push` | `git push -u origin NOME` |
| `error CS0103` depois de colar, ou a linha nova no lugar errado da tela | Colou fora do método que o arquivo indica | Ctrl + Z e colar de novo, na linha certa |
| O `git diff` mostra o arquivo inteiro em vermelho e verde | O editor mudou a formatação | `git restore .` e colar de novo |
| O aviso amarelo não aparece | Passou o tempo dele | **Pull requests**, **New pull request**, escolher a *branch* em `compare` |
| Abriu com `base` e `compare` trocados | Não leu a linha 1 | Fechar o pedido e abrir outro |
| Clicou em **Merge** sem revisão | Pressa | Deixe assim. O colega comenta no pedido já juntado, e a correção vai num novo |

**Quem travar entre o Terminal e o site** usa a AT07.

### Intervalo (15 min · slide 27)

Abra os repositórios dos trios no projetor **desligado** e veja se há três *pull requests* em cada um. Os que faltam são a sua primeira parada depois do intervalo.

### E5 — O VAR do código (25 min · slides 28 a 32)

#### Atividade 4 — O VAR do código (AT04 · 19 min)

| | |
|---|---|
| **O que vai ser ensinado** | Um comentário diz o que viu, por quê e o que sugere. Ele fala do código |
| **Ferramenta** | As cartas e a Lista do Revisor. Sem computador |
| **O que esperar do aluno** | Um comentário que o colega saberia atender e gostaria de receber |

1. **O VAR (3 min · slides 28 e 29).** "O que a cabine revisa: o lance ou o jogador?" É a regra do dia.
2. **Parte A (8 min).** Um lê, e o trio decide o monte. O **F** gera discussão: ele não pede nada. Pergunte: "quem escreveu o código ganha o que com este comentário?".
3. **Antes da Parte B (1 min · slides 30 e 31).** As três coisas para olhar são as regras da Aula 14. Mostre o comentário da cantina, com as três partes.
4. **Parte B (10 min).** Um problema para cada pessoa, escrito em silêncio. Depois, em voz alta. As duas perguntas do caderno decidem: "eu saberia o que fazer?" e "eu gostaria de receber?".
5. **Conversa (3 min · slide 32).** "E quem recebe, faz o quê?" Três respostas possíveis: concordo, penso diferente, não entendi. **Quem revisa também pode estar errado.**

**Se aparecer uma piada com alguém da sala,** volte à carta D: "você nunca". Pergunte: "em que linha está isso?".

### E6 — Revisar, responder e juntar (50 min · slides 33 a 41)

#### Demonstração — A revisão da cantina (8 min · slides 33 a 36)

1. Abra o *pull request* da cantina, na aba **Files changed** (slide 33). "Verde entrou. Vermelho saiu."
2. Passe o mouse na linha do `8.40` e clique no **+** azul. Cole o comentário do roteiro. Clique em **Start a review** (slide 34).
3. Clique em **Submit review**, cole o comentário geral, deixe **Comment** e envie (slide 35). Mostre que **Approve** está apagado para você: ninguém aprova o próprio pedido.
4. Troque de papel: "agora eu sou quem escreveu". No Visual Studio, crie a constante e troque o `t` por `total`. Execute, `git add .`, `git commit -m "Revisão: constante e nome do total"`, `git push`.
5. No site, responda ao comentário com o texto do roteiro (slide 36). Mostre que o pedido se atualizou sozinho.
6. **Junte** o da cantina só se sobrar tempo. O slide 40 mostra os três cliques.

> A cantina também pode ficar aberta até o fim, como exemplo na tela.

#### Atividade 5 — Revisar o colega, responder e juntar (AT05 · 40 min + 10 min na E7)

| | |
|---|---|
| **O que vai ser ensinado** | Revisar de verdade, responder com calma, corrigir na mesma *branch* e juntar |
| **Ferramenta** | GitHub, Visual Studio, Terminal; a Lista do Revisor na mesa |
| **O que esperar do aluno** | Dois comentários em linhas e um geral; resposta em todos os que recebeu; três pedidos juntados |

<img src="../img/quem_revisa_quem.png" alt="A pessoa 1 revisa a 2, a 2 revisa a 3 e a 3 revisa a 1. A seta aponta para quem recebe a revisão" width="430">

| Quando | O que fazer |
|---|---|
| 0 a 15 min | **Parte A, revisar** (slides 37 e 38). Silêncio: cada um lê. Aos 5 minutos, passe em quem ainda não comentou: "leia só os nomes das variáveis. Algum você não entendeu?". Aos 12: "**quem já clicou em Submit review?**" |
| 15 a 30 min | **Parte B, responder** (slide 39). "Leiam tudo antes de responder." Quem recebeu um comentário que não entendeu pergunta **no site**, e não de longe |
| 30 a 40 min | **Parte C, juntar** (slides 40 e 41). Na ordem 1, 2, 3, com os três na mesma tela. Quem revisou aprova; quem escreveu junta |

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Não achei nada de errado" | "Que nome você teve que ler duas vezes? Que número alguém vai querer mudar?" |
| "Está tudo ruim" | "Escolha dois. O que pode dar errado em cada um?" |
| Comentou "troca o x" | "Troca por quê? Por qual?" |
| "Ele não respondeu ao meu comentário" | "Aparece `Pending` ao lado dele? Então ele ainda não viu" |
| "Não concordo com o comentário" | "Ótimo. Escreva o motivo. O que ele não viu?" |
| Corrigiu e quer abrir outro *pull request* | "Faça o `git push` e recarregue a página. O que mudou?" |
| Respondeu "ok" | "Quem ler isso daqui a um mês vai saber o que você fez?" |
| Pessoa 3: "é muita coisa para mudar" | "Troque os nomes agora. O método novo pode ficar para depois, com o motivo escrito" |

**Observe a LOG-CS03** nas partes A e B. Anote um exemplo por aluno, sem nível. Os comentários ficam no site: o que você não vir hoje, lê depois.

**Se aparecer** `This branch has conflicts that must be resolved`: não deveria. Alguém mexeu fora do lugar combinado. A saída mais curta está no Gabarito, seção 5. Não ensine a resolver hoje.

**Quem terminar antes** faz a AT06.

### E7 — De volta para os três computadores (15 min · slides 42 a 44)

1. **O palpite (2 min · slide 42).** Antes de qualquer comando: "o que o seu programa mostra agora?". Execute e confira: não tem as melhorias dos colegas.
2. **Trazer (6 min · slide 42).** `git switch main`, `git pull`, executar. Espere a reação: aparecem duas linhas que a pessoa não escreveu.
3. **O desenho (2 min · slide 43).** `git log --oneline --graph`. Quem ficar preso aperta **q**.
4. **A comparação (5 min · slide 44).** "Três pessoas, o mesmo arquivo, o mesmo dia. Quantas mudanças sumiram?" Nenhuma. "O que foi diferente?" Peça duas respostas: uma sobre a ferramenta, outra sobre as pessoas.

| O que aparece | Causa | O que fazer |
|---|---|---|
| `Already up to date`, sem as melhorias | O `git pull` foi feito na *branch*, e não na `main` | `git branch`, `git switch main`, `git pull` |
| `is not fully merged` ao apagar | Ainda não fez o `git pull` na `main` | Trazer primeiro |
| O Visual Studio mostra o código antigo | Não recarregou | Aceitar **Recarregar tudo** ou reabrir o projeto |

### E8 — Fechamento (15 min · slides 45 a 48)

1. **Três ideias (4 min · slide 45).** A turma completa as frases: cada mudança na sua *branch*; *pull request* é pedir para juntar, com conversa; revisa-se o código, e não a pessoa.
2. **Confira o seu *pull request* (4 min · slide 46).** Cada um abre o seu e marca os cinco itens. O que faltar ainda dá tempo: o título e a descrição podem ser editados depois de juntar.
3. **Semáforo (4 min · slide 47).** Na mesma folha. Recolha.
4. **Próxima aula (3 min · slide 48).** "E se duas pessoas mudarem a **mesma linha**?" Guarde a pergunta. **Peça que ninguém apague o repositório do trio.**

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| A janela do login não abre | A credencial de outra pessoa ficou guardada no Windows | Guia do Git, seção 27 |
| `Permission to ... denied` | O Git está usando a conta de outro aluno | O mesmo |
| `github.com` não abre | Bloqueio da rede | O plano sem internet, abaixo |
| O site pede para confirmar o acesso (**Confirm access**) | Segurança do GitHub | O próprio aluno digita a senha dele. **Ninguém digita a senha de outra pessoa** |
| **Approve** não aparece para quem revisa | Está no próprio *pull request*, ou não aceitou o convite | Conferir de quem é o pedido |
| O programa mostra os acentos trocados | Configuração do console | Não muda o resultado. Seguir |
| Uma ferramenta automática comenta no pedido | A conta de alguém tem um aplicativo instalado | Ignorar. A revisão da aula é a do colega |

As mensagens do Git estão traduzidas no Guia do Git, seção 40.

### Aula sem internet

A AT01 e a AT04 não usam internet. O resto muda assim, com **um computador por trio**:

1. **AT02:** a pessoa 1 faz os passos 1 a 3, sem o site. Os três trabalham nesse computador (10 min).
2. **AT03:** um de cada vez, cada pessoa cria a sua *branch* **a partir da `main`**, cola, executa e grava:

```text
git switch -c melhoria-titulo main
git add .
git commit -m "Mostra quantas leituras chegaram"
```

3. O pedido é a **Folha do Pull Request**, no papel: título, o que mudou, por que e como testou.
4. **AT05, Parte A:** quem revisa vê o verde e o vermelho no Terminal e escreve na folha:

```text
git switch main
git diff main...melhoria-titulo
```

5. **Parte B:** quem escreveu volta à sua *branch*, corrige, grava e responde na folha.
6. **Parte C:** na ordem, depois do "pode juntar" assinado:

```text
git switch main
git merge --no-edit melhoria-titulo
git merge --no-edit melhoria-leituras
git merge --no-edit melhoria-resumo
```

7. **Parte D:** `git log --oneline --graph` mostra o mesmo desenho.

Este caminho foi executado do começo ao fim em 24/12/2026. A folha vale como evidência dos itens P1 a P5. Com internet, na Aula 19, o trio envia o repositório.

### Se faltar tempo

| Onde atrasou | O que encurtar |
|---|---|
| E1 | Entregar os Quadros no intervalo |
| E2 | A Parte C da AT01, no projetor |
| E3 | Quem não conseguiu entrar trabalha ao lado de um colega e clona no intervalo |
| E4 | A demonstração, só com os slides 19 a 22 |
| E6, Parte B | Corrigir **um** comentário e responder a todos |
| E6, Parte C | Juntar o da pessoa 1 com a turma, no projetor; os outros dois, cada trio |

**Não corte a AT04:** sem ela, a revisão da AT05 vira "legal" e "arruma isso".

---

## 5. Registro depois da aula

- Abra os *pull requests* de cada trio, em **Pull requests**, **Closed**, e marque a lista P1 a P5. Registre o **LOG-SA4-CR01**.
- Dê o nível **provisório** do LOG-SA4-CR04 pelos comentários que a pessoa escreveu, com a rubrica.
- Deixe **um comentário seu** em cada *pull request*: um ponto forte e um passo para a próxima vez. É a devolutiva, no lugar em que o aluno vai ler.
- Anote as observações da LOG-CS03, sem nível.
- Conte os vermelhos de cada frase do semáforo: a Aula 19 começa pela frase com mais vermelhos.
- Confira se os três *pull requests* de cada trio foram juntados. **A Aula 19 começa com a `main` igual para todos.** Trio com pedido aberto resolve isso nos primeiros minutos.
- Anote o tempo real da E3 e da Parte A da AT05: são os que mais podem variar.
