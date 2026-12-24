# Aula 15 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA3 — Monitor de turno: histórico de leituras das prensas**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `LOG\Aula15` e salve nela os treinos de hoje. O Monitor de Turno continua em `LOG\SA3_MonitorDeTurno`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | O save do jogo: o que está no computador e o que está na nuvem | Individual, no caderno | 10 min | E2 |
| AT02 | Jogo: caça ao README | Em duplas, com as cartas | 18 min | E3 |
| AT03 | Prática guiada: o placar de vôlei vai para o GitHub | Individual, no Terminal e no site, junto com o docente | 40 min | E4 |
| AT04 | Prática guiada: uma melhoria e mais um envio; o que pode ir para a nuvem | Individual e em dupla, junto com o docente | 30 min | E5 |
| AT05 | **Desafio da SA3:** o Monitor de Turno publicado, com README | Individual, no Visual Studio, no Terminal e no site | 65 min | E6 |
| AT06 | Complementar: a tela do programa no README | Individual | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com as telas esperadas | Individual, com o docente | 65 min | No lugar do enunciado da AT05, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- pasta `Codigo_Fonte`:
    - `Exemplo_LerNivel`: exemplo do Material Teórico, modelo da AT05;
    - `AT03_PlacarDeVolei`: o ponto de partida da AT03 e da AT04;
    - `Modelo_README`: o arquivo `README.md` para preencher;
- `Atividades/Cartas_Caca_ao_README_AT02.pdf`: as cartas do jogo.

Guias das ferramentas (pasta `../../Ferramentas`):

- Git: seções 21 a 28 (da conta no GitHub até as mensagens do envio);
- Visual Studio: seção 22 (escrever o README).

**O que você precisa ter hoje:** a sua conta no GitHub, com o e-mail confirmado. Digite a senha só no site do GitHub ou na janela do Git, e não mostre a ninguém.

> **Privado.** Os repositórios desta aula são **privados**: só você e quem você convidar conseguem ver.

---

## AT01 — O save do jogo

- **Contextualização:** no videogame, o save fica no console. Se o console quebra, o progresso some, a não ser que ele também esteja na nuvem. Com o seu programa é igual.
- **Objetivo:** dizer quais commits estão no computador e quais estão no GitHub.
- **Tempo estimado:** 10 min (Parte A 5, Parte B 2, Parte C 3).
- **Recursos:** este caderno; Material Teórico, seções 2 a 4.
- **Conhecimentos envolvidos:** 7 Versionamento em nuvem (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** ter acompanhado a explicação do repositório remoto.
- **Entregáveis:** as respostas das três partes.
- **Critérios de avaliação:** formativa, sem nota. O commit guarda no computador; o push envia para a nuvem.
- **Evidências esperadas:** as três partes preenchidas.

#### Parte A — Onde está cada commit? (5 min)

A Lia está fazendo um jogo. Escreva **quantos commits** há em cada lugar, no fim de cada momento:

| Momento | O que a Lia fez | No computador | No GitHub |
|---|---|---|---|
| 1 | `git commit -m "Menu do jogo"` | \_\_\_\_\_\_ | \_\_\_\_\_\_ |
| 2 | `git commit -m "Placar"` | | |
| 3 | `git push` | | |
| 4 | Mudou o código e salvou, sem commit | | |
| 5 | `git commit -m "Recorde"` | | |
| 6 | O computador quebrou | não há mais | |

1. Quais commits a Lia ainda tem? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. O que ela perdeu? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Que comando faltou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — O computador novo (2 min)

A Lia pega outro computador e digita `git clone`, com o endereço do repositório. Quantos commits aparecem no `git log`? \_\_\_\_\_\_

#### Parte C — Complete (3 min)

| O que você faz | Onde fica guardado |
|---|---|
| Salvar no Visual Studio (`Ctrl + S`) | Só no arquivo, no \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| `git commit` | No histórico do projeto, no \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| `git push` | Também no \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_, na nuvem |

---

## AT02 — Jogo: caça ao README

- **Contextualização:** você achou quatro projetos na internet e só tem a primeira página de cada um: o README. Dá para usar o programa sem perguntar nada a ninguém?
- **Objetivo:** descobrir o que não pode faltar num README.
- **Tempo estimado:** 18 min (3 para as regras, 12 de jogo e 3 de fechamento).
- **Recursos:** as cartas (`Cartas_Caca_ao_README_AT02.pdf`); este caderno; lápis.
- **Conhecimentos envolvidos:** 7.1.1 Github (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** ter acompanhado a explicação do README.
- **Entregáveis:** o registro das quatro cartas.
- **Critérios de avaliação:** formativa, sem nota. O resultado é só do jogo. A dupla responde com o que está escrito e reconhece o que falta.
- **Evidências esperadas:** o registro preenchido e o que falta em uma das cartas.

#### Regras do jogo

1. Joguem em duplas. Cada dupla recebe as quatro cartas, viradas para baixo.
2. O docente diz a letra e abre a rodada, de **3 minutos**. Virem a carta.
3. Procurem no README a resposta das **cinco perguntas** e escrevam no registro, em poucas palavras.
4. Se a resposta não está na carta, escrevam **"não está escrito"**. Não vale adivinhar.
5. No fim da rodada, a turma confere: **1 ponto** por resposta certa. "Não está escrito", quando não está mesmo, também vale 1. Resposta **inventada tira 1 ponto**.
6. São quatro rodadas e 20 pontos possíveis.

#### Registro da dupla

| Pergunta | Carta A | Carta B | Carta C | Carta D |
|---|---|---|---|---|
| 1. O que o programa faz? | \_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_ |
| 2. Como eu executo? | | | | |
| 3. O que eu digito? | | | | |
| 4. O que aparece na tela? | | | | |
| 5. Quem fez? | | | | |
| **Pontos** | | | | |

#### Depois do jogo (3 min)

1. Qual destes projetos você conseguiria usar agora? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Escolha a carta B, C ou D: \_\_\_\_. Escreva **uma linha** que falta nela: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Os nomes "projeto final v2" e "Cronômetro do Kart" são dois títulos. Qual ajuda mais quem chega? Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT03 — Prática guiada: o placar de vôlei vai para o GitHub

- **Contextualização:** o programa do placar está pronto e só existe no seu computador. Você vai criar um repositório no GitHub, enviar o projeto e escrever o README.
- **Objetivo:** fazer o caminho inteiro, do `git init` até o projeto aparecer no site.
- **Tempo estimado:** 40 min, fazendo junto com o docente.
- **Recursos:** computador com internet; a sua conta no GitHub; Terminal; Visual Studio; projeto `AT03_PlacarDeVolei`; `Modelo_README`; Material Teórico, seções 5 a 11; Guia do Git, seções 21 a 24; Guia do Visual Studio, seção 22.
- **Conhecimentos envolvidos:** 7 Versionamento em nuvem; 7.1.1 Github (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** projeto `AT03_PlacarDeVolei` copiado para `LOG\Aula15`; conta no GitHub com o e-mail confirmado.
- **Entregáveis:** o repositório `placar-de-volei` no GitHub, com 2 commits e o README; as respostas.
- **Critérios de avaliação:** formativa, sem nota. O projeto e o README aparecem no site.
- **Evidências esperadas:** a página do repositório; as respostas.

#### Passo 1 — Criar o repositório no GitHub (6 min)

1. No navegador, entre na sua conta do GitHub.
2. Abra este endereço, que já preenche o formulário:

```text
https://github.com/new?name=placar-de-volei&visibility=private
```

3. Confira e não mude mais nada:

| No site | O que precisa estar |
|---|---|
| **Repository name** | `placar-de-volei` |
| **Choose visibility** | `Private` (privado) |
| **Add README** | `Off` (desligado) |
| **Add .gitignore** | `No .gitignore` |

4. Clique em **Create repository** (criar repositório). Deixe a página aberta: ela mostra o endereço do repositório.

Endereço do meu repositório: `https://github.com/`\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_`/placar-de-volei.git`

#### Passo 2 — O repositório no computador (8 min)

1. Execute o programa uma vez e digite 25, 20, 22, 25, 25 e 18. O placar é \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_. Feche o Visual Studio.
2. Abra o Terminal na pasta `AT03_PlacarDeVolei` e digite, uma linha de cada vez, com o **seu** nome e o **seu** e-mail:

```text
git init
dotnet new gitignore
git config user.name "Seu Nome"
git config user.email "seu.email@exemplo.com"
git add .
git commit -m "Placar de vôlei em 3 sets"
```

3. Neste momento, há \_\_\_\_\_\_ commit no computador e \_\_\_\_\_\_ no GitHub.

#### Passo 3 — Ligar e enviar (10 min)

1. No site, clique no botão de copiar, ao lado do endereço. No Terminal, digite `git remote add origin ` e cole o endereço:

```text
git remote add origin https://github.com/SEU-USUARIO/placar-de-volei.git
git remote -v
```

2. O `git remote -v` mostra o endereço duas vezes. O seu nome de usuário está certo? ( ) Sim ( ) Não
3. Envie:

```text
git branch -M main
git push -u origin main
```

4. Na primeira vez, abre a janela **Connect to GitHub**. Clique em **Sign in with your browser** (entrar pelo navegador) e autorize. Confira o endereço: precisa ser `github.com`.
5. Copie a última linha da resposta: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Passo 4 — Ver no site (4 min)

1. Volte ao navegador e atualize a página (**F5**). Quantos commits aparecem? \_\_\_\_\_\_
2. A pasta `bin` aparece? ( ) Sim ( ) Não. Quem deixou ela de fora? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Que arquivo o site pede para você criar, no fim da página? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Passo 5 — O README (12 min)

1. Copie o arquivo `README.md`, da pasta `Modelo_README`, para dentro da pasta do projeto, ao lado do `Program.cs`.
2. Abra o arquivo no Visual Studio: **Arquivo > Abrir > Arquivo**. Troque o texto do modelo pelo do placar: o título, a frase, o que ele faz e o exemplo. O exemplo é **copiado da tela** do programa.
3. Na autoria, escreva só o **primeiro nome**. Clique em **Versão prévia** e veja como fica. Salve.
4. No Terminal:

```text
git status
git add .
git commit -m "README do placar"
git status
```

5. O segundo `git status` diz `Your branch is ahead of 'origin/main' by 1 commit`. O que falta fazer? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. Digite `git push`, só isso, e atualize a página. O README apareceu embaixo dos arquivos? ( ) Sim ( ) Não

---

## AT04 — Uma melhoria e mais um envio

- **Contextualização:** o mesário digitou `vinte` no lugar de 20, e o placar parou no meio do jogo. O programa já está no GitHub. Você vai melhorar, gravar e enviar de novo. Depois, decidir o que pode e o que não pode ir para a nuvem.
- **Objetivo:** repetir o ciclo **mudar, testar, gravar e enviar**, e reconhecer o que não se publica.
- **Tempo estimado:** 30 min, junto com o docente (Parte A 4, Parte B 9, Parte C 7, Parte D 10).
- **Recursos:** Visual Studio; Terminal; o projeto da AT03; Material Teórico, seções 11 a 14.
- **Conhecimentos envolvidos:** 7.1.1 Github; 3.8 Técnicas de código limpo (*clean code*) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30); LOG-CB11 — Aplicar técnicas de código limpo (*clean code*) (PC p. 30).
- **Requisitos:** AT03 terminada, com o projeto no GitHub.
- **Entregáveis:** o projeto com o método `LerPontos` e 3 commits no GitHub; a tabela da Parte D.
- **Critérios de avaliação:** formativa, sem nota. A letra não para o programa, e o site mostra o terceiro commit.
- **Evidências esperadas:** a página com 3 commits; a tabela preenchida.

#### Parte A — A letra para o programa (4 min)

1. Execute com o botão verde. Digite 25, 20 e, no segundo set, `vinte`. A exceção é \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_.
2. Pare a depuração. Quantos `Convert.ToInt32` há no programa? \_\_\_\_\_\_ Os dois fazem a mesma tarefa? ( ) Sim ( ) Não

#### Parte B — Um método que pergunta até valer (9 min)

1. No fim do programa, escreva:

```csharp
// ---------- Métodos ----------

int LerPontos(string pergunta)
{
    int pontos = -1;   // ainda não foi digitado

    while (pontos < 0)
    {
        Console.Write(pergunta);

        if (!int.TryParse(Console.ReadLine(), out pontos))
        {
            pontos = -1;   // letra não é ponto: pergunta de novo
        }
    }

    return pontos;
}
```

2. Dentro do laço, troque as quatro linhas que perguntam e convertem por duas:

```csharp
    int azul = LerPontos("  Pontos do Azul: ");
    int verde = LerPontos("  Pontos do Verde: ");
```

3. O método recebe a \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ e devolve os \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_.
4. Execute e digite 25, 20, `vinte`, 22, 25, 25 e 18. O programa chegou ao fim? ( ) Sim ( ) Não
5. Por que `pontos` começa com `-1`, e não com `0`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte C — Gravar e enviar (7 min)

1. No Terminal, escreva você mesmo os três comandos. A mensagem do commit é `Pontos sem parar com letras`:

| Para | Comando |
|---|---|
| preparar os arquivos | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| gravar no computador | |
| enviar para o GitHub | |

2. Atualize a página. Clique em **3 Commits** e, depois, no commit novo. O que o site mostra em verde? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte D — Pode ir para a nuvem? (10 min, em dupla)

Conversem e marquem. Escrevam o porquê em poucas palavras:

| O que está no projeto | Pode | Não pode | Por quê? |
|---|---|---|---|
| 1. A senha do Wi-Fi da escola, num comentário | | | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| 2. As temperaturas das prensas fictícias | | | |
| 3. O telefone de um colega, "para dúvidas" | | | |
| 4. Um método achado num site, com um comentário que diz de onde veio | | | |
| 5. O trabalho de outra pessoa, com o seu nome na autoria | | | |
| 6. A foto da turma, sem ter perguntado a ninguém | | | |
| 7. O exemplo da tela do programa | | | |

**Pergunta:** a senha foi enviada por engano. Você apagou a linha, fez outro commit e enviou. Resolveu? ( ) Sim ( ) Não. Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT05 — Desafio da SA3: o Monitor de Turno publicado

- **Contextualização:** a supervisão aprovou o relatório e pediu duas coisas: que o programa não pare quando alguém digita uma letra, e que outra pessoa consiga achar, entender e executar o projeto. Você vai entregar a primeira parte da **Etapa 4**.
- **Objetivo:** terminar a limpeza do código, escrever o README e enviar o histórico inteiro para o GitHub.
- **Tempo estimado:** 65 min (Parte A 8, Parte B 17, Parte C 15, Parte D 12, Parte E 5, Parte F 8).
- **Recursos:** o seu projeto `LOG\SA3_MonitorDeTurno`; a sua conta no GitHub; a folha do portfólio da SA3; o projeto `Exemplo_LerNivel`; `Modelo_README`; Material Teórico, seções 5 a 15; Guia do Git, seções 21 a 28; Guia do Visual Studio, seção 22.
- **Conhecimentos envolvidos:** 7 Versionamento em nuvem; 7.1.1 Github; 3.8 Técnicas de código limpo (*clean code*) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30); LOG-CB11 — Aplicar técnicas de código limpo (*clean code*) (PC p. 30).
- **Requisitos:** a AT05 da Aula 14 funcionando. Se a sua não está pronta, peça ao docente o ponto de partida.
- **Entregáveis:** o repositório `monitor-de-turno`, privado, no GitHub, com README e pelo menos 8 commits; o convite ao docente; a parte do aluno na Etapa 4 do portfólio.
- **Critérios de avaliação:** formativa, no portfólio. Lista V1 a V6, abaixo. O docente faz a primeira conferência do critério CR05 da SA3; o registro final é na Aula 16.
- **Evidências esperadas:** a página do repositório; a cópia clonada executando; a folha do portfólio.

> **Uma parte de cada vez.** Só passe para a próxima quando a atual funcionar.

#### Parte A — Conferir a casa (8 min)

1. Abra o seu Monitor, execute e escolha 4. O total é 4, e aparece a linha 9 ignorada? Se faltou alguma coisa da Aula 14, termine agora.
2. No Terminal, na pasta de fora do projeto, digite `git status`. Se aparecer `modified`, grave antes de continuar: `git add .` e `git commit -m "Ajuste do relatório do turno"`.
3. `git log --oneline` mostra \_\_\_\_\_\_ commits.
4. Execute com o botão verde, escolha 1 e digite `oito`. A exceção é \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_. Pare a depuração.
5. Na opção 1, quantos `Convert` leem o teclado? \_\_\_\_\_\_

#### Parte B — As leituras não param com letras (17 min)

Use o `Exemplo_LerNivel` como modelo:

| No exemplo | Para a quantidade | Para a temperatura |
|---|---|---|
| `const int NivelMaximo = 10;` | `const int MaximoDeLeituras = `\_\_\_\_`;` | `const int TemperaturaMaxima = `\_\_\_\_\_\_`;` |
| `int LerNivel(string pergunta)` | `int LerQuantidade()` | \_\_\_\_\_\_\_\_\_\_\_\_` LerTemperatura(int numero)` |
| Começa com `0`, que não vale | Começa com \_\_\_\_\_\_ | Começa com \_\_\_\_\_\_ |
| Pergunta enquanto não está entre 1 e 10 | Entre \_\_\_\_ e \_\_\_\_\_\_ | Entre \_\_\_\_ e \_\_\_\_\_\_ |
| `int.TryParse` | `int.TryParse` | \_\_\_\_\_\_\_\_\_\_\_\_`.TryParse` |

1. Embaixo da `TemperaturaDeAlerta`, crie as duas constantes.
2. No fim do programa, junto dos outros métodos, escreva `LerQuantidade`. As mensagens usam as constantes: `Console.Write($"Quantas leituras, de 1 a {MaximoDeLeituras}? ");`
3. Na opção 1, apague o laço que pergunta a quantidade. No lugar dele: `quantidade = LerQuantidade();` Execute e digite `oito`.
4. Escreva `LerTemperatura`. Ela recebe o número da leitura, para mostrar `Temperatura 1`, `Temperatura 2`.
5. O laço da opção 1 fica com uma linha só dentro dele: `temperaturas[i] = LerTemperatura(i + 1);`
6. Na opção 2, a mínima começa em `150`. Troque pela constante.
7. Teste:

| Teste | O que digitar | O que precisa aparecer | Aconteceu? |
|---|---|---|---|
| 1 | 1; `oito`; 2; 68; `quente`; 72,5; e a opção 2 | Pergunta de novo duas vezes. Média 70,2; máxima 72,5, na leitura 2; 1 alerta | |
| 2 | 1; 9; 4; 68; 72,5; 200; 91; 64,5; e a opção 2 | Pergunta de novo duas vezes. Média 74,0; máxima 91,0, na leitura 3; 2 alertas | |
| 3 | 4 | A tabela de antes, com total 4 | |

8. Grave: `git add .` e `git commit -m "Etapa 4: leituras sem parar com letras"`.

#### Parte C — O README do Monitor (15 min)

1. Copie o `README.md` da pasta `Modelo_README` para a pasta **de fora** do projeto, ao lado do arquivo `SA3_MonitorDeTurno.slnx`.
2. Abra no Visual Studio (**Arquivo > Abrir > Arquivo**) e escreva, com as **suas** palavras:

| Parte do README | O que ela responde | Dica para o Monitor |
|---|---|---|
| O título e a frase | O que é e para quem serve? | Quem usa é a supervisão da linha de prensas |
| **O que ele faz** | O que eu ganho com ele? | De 3 a 5 itens. Olhe o menu |
| **Como executar** | O que eu faço para ver funcionando? | Diga qual arquivo abrir e qual opção escolher |
| **Exemplo** | O que aparece na tela? | Copie da tela a tabela da opção 4 |
| **Autoria** | Quem fez? | Só o primeiro nome e o curso |

3. Diga também que a empresa e os dados são **fictícios**.
4. Clique em **Versão prévia** e confira. Salve.
5. **Teste do colega (3 min):** peça que alguém leia só o README, sem você explicar. Ele consegue responder às cinco perguntas da AT02? O que faltou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. Grave: `git add .` e `git commit -m "Etapa 4: README do Monitor de Turno"`.

#### Parte D — Enviar tudo (12 min)

1. Antes de enviar, procure no código e no README: há senha, telefone ou dado de alguma pessoa real? ( ) Sim ( ) Não
2. Crie o repositório no GitHub, privado e sem README:

```text
https://github.com/new?name=monitor-de-turno&visibility=private
```

3. No Terminal, na pasta de fora do projeto, escreva você mesmo:

| Para | Comando |
|---|---|
| ligar o computador ao GitHub | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| conferir o endereço | |
| dar à linha principal o nome `main` | |
| enviar pela primeira vez | |

4. `git status` diz `Your branch is up to date with 'origin/main'`?
5. Atualize a página do repositório e confira:

| No site | Está lá? |
|---|---|
| A palavra `Private`, ao lado do nome | |
| O README, embaixo da lista de arquivos | |
| \_\_\_\_\_\_ commits, os mesmos do seu `git log` | |
| Nenhuma pasta `bin` ou `obj` | |

#### Parte E — Convidar o docente (5 min)

1. No repositório: **Settings > Collaborators > Add people**.
2. Digite o usuário do docente, que está no quadro. Confira o nome antes de confirmar.
3. O docente recebe o convite e aceita. Até lá, ele aparece como pendente.

#### Parte F — A prova final, o portfólio e a saída (8 min)

1. Abra o Terminal na pasta `LOG\Aula15` e traga uma cópia do GitHub: `git clone` e o endereço do repositório.
2. Abra a cópia, siga o **seu** README e execute. A opção 4 funciona? ( ) Sim ( ) Não
3. Na folha da SA3, preencha a parte do **aluno** na **Etapa 4**: a mensagem do último commit, o que já funciona e o que você aprendeu. Entregue a folha.
4. O computador é de todos: **saia da sua conta**. No Terminal, `git credential-manager github list` mostra a conta guardada, e `git credential-manager github logout` com o seu usuário apaga. No site, clique na sua foto e em **Sign out**.

Quando travar, tente nesta ordem: **ler a mensagem**, **procurar no material ou no guia**, **perguntar a um colega**, **chamar o docente**.

#### Registro de decisões (anote pelo menos uma vez)

| Onde travei | Onde procurei | O que decidi |
|---|---|---|
| | | |
| | | |

#### Para pensar

Daqui a um ano, outra pessoa da empresa precisa mudar o limite de alerta para 65 °C. O que, no seu repositório, ajuda essa pessoa? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Confira antes de chamar o docente

| Item | Descrição | Sim | Ainda não |
|---|---|---|---|
| V1 | Uma letra ou um número fora da faixa não param a opção 1: o programa pergunta de novo. | | |
| V2 | `LerQuantidade` e `LerTemperatura` são métodos, e o 8 e o 150 estão em constantes. Sei dizer o que cada método recebe e o que devolve. | | |
| V3 | O README está na pasta de fora e responde às cinco perguntas, com um exemplo copiado da tela. | | |
| V4 | O repositório `monitor-de-turno` está no GitHub, privado, com os commits das quatro etapas: pelo menos 8. | | |
| V5 | O `git status` mostra `up to date with 'origin/main'` e `working tree clean`. A cópia clonada executa. | | |
| V6 | Não há senha nem dado de pessoa real no código e no README. O docente foi convidado, e eu saí da minha conta. | | |

---

## AT06 — Complementar: a tela do programa no README

- **Contextualização:** na loja de jogos, ninguém baixa um jogo sem ver uma imagem dele. O README também aceita imagem.
- **Objetivo:** colocar no README uma captura da tela do Monitor.
- **Tempo estimado:** 15 min.
- **Recursos:** Visual Studio; Terminal; o repositório da AT05; Material Teórico, seção 9.
- **Conhecimentos envolvidos:** 7.1.1 Github (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** a AT05 terminada e conferida.
- **Entregáveis:** o README com a imagem, no GitHub; as respostas.
- **Critérios de avaliação:** formativa, sem nota. A imagem aparece no site, com um texto que a descreve.
- **Evidências esperadas:** a página do repositório.

#### Enunciado

1. Na pasta de fora do projeto, ao lado do `README.md`, crie a pasta `img`.
2. Execute o Monitor e escolha 4. Tecle **Windows + Shift + S**, marque **só a tabela** e salve a imagem como `tela.png`, dentro de `img`.
3. Olhe a imagem antes de enviar: aparece o seu nome completo, um caminho de pasta com o seu usuário ou outra janela? Se aparecer, capture de novo.
4. No README, depois do exemplo, escreva esta linha:

```text
![A tabela do turno na tela do programa](img/tela.png)
```

5. Clique em **Versão prévia**. A imagem apareceu?
6. `git status` mostra o README modificado e uma pasta nova. Qual? \_\_\_\_\_\_\_\_\_\_
7. Grave com a mensagem `Tela do programa no README`, envie e confira no site.
8. **Pergunta:** para quem serve o texto entre colchetes? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT07 — Apoio: roteiro da AT05 com as telas esperadas

- **Contextualização:** se você travou na AT05, siga este roteiro com o docente. As telas são de uma execução real, com uma aluna fictícia. No lugar do nome da conta, aparece `SEU-USUARIO`.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 65 min, no lugar do enunciado da AT05 (os testes e a lista de conferência são os mesmos).
- **Recursos:** as telas abaixo; o projeto `Exemplo_LerNivel`, aberto ao lado.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (V1 a V6).
- **Evidências esperadas:** as mesmas da AT05.

**Passo 1 — Conferir a casa.** Faça a Parte A da AT05.

#### Passo 2 — Os dois métodos que perguntam

No fim do programa, junto dos outros métodos:

```csharp
// int LerQuantidade()
// {
//     lidas = 0   (ainda não vale)
//     while: lidas menor que 1 ou maior que MaximoDeLeituras?
//     {
//         perguntar: Quantas leituras, de 1 a 8?
//         if: o texto NÃO virou número? (int.TryParse, com out lidas)
//             lidas volta para 0
//     }
//     return: lidas
// }

// double LerTemperatura(recebe o numero da leitura)
// {
//     temperatura = -1   (ainda não vale)
//     while: temperatura menor que 0 ou maior que TemperaturaMaxima?
//     {
//         perguntar: Temperatura 1, de 0 a 150 °C:
//         if: o texto NÃO virou número? (double.TryParse, com out temperatura)
//             temperatura volta para -1
//     }
//     return: temperatura
// }
```

A opção 1 fica curta. Escreva, no lugar destes comentários:

```csharp
// quantidade recebe a resposta de LerQuantidade
// o vetor novo, que você já tem
// for: cada lugar do vetor
//     temperaturas[i] recebe a resposta de LerTemperatura, com i + 1
// a mensagem "Leituras registradas.", que você já tem
```

A tela, com letras no caminho:

```text
Opção: 1
Quantas leituras, de 1 a 8? oito
Quantas leituras, de 1 a 8? 2
Temperatura 1, de 0 a 150 °C: 68
Temperatura 2, de 0 a 150 °C: quente
Temperatura 2, de 0 a 150 °C: 72,5
Leituras registradas.
```

Grave:

```text
> git add .
> git commit -m "Etapa 4: leituras sem parar com letras"
[master 7cc6111] Etapa 4: leituras sem parar com letras
 1 file changed, 40 insertions(+), 19 deletions(-)
```

#### Passo 3 — O README, frase por frase

Complete e coloque no modelo:

| Parte | Comece assim |
|---|---|
| A frase | "Ajuda a \_\_\_\_\_\_\_\_\_\_\_\_\_\_ a acompanhar a \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ das prensas" |
| O que ele faz | "Lê o arquivo…", "Mostra a média e…", "Avisa a linha…", "Grava o relatório…" |
| Como executar | "Baixe o projeto…", "Abra o arquivo \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ no Visual Studio", "Execute com Ctrl + F5 e escolha a opção \_\_\_\_" |
| Os dados | "A Metalúrgica Horizonte e as leituras são \_\_\_\_\_\_\_\_\_\_\_\_\_\_" |

O lugar certo do arquivo:

![O README fica na pasta de fora, ao lado do arquivo slnx](../img/onde_fica_o_readme.png)

```text
> git status
On branch master
Untracked files:
  (use "git add <file>..." to include in what will be committed)
	README.md

nothing added to commit but untracked files present (use "git add" to track)
> git add .
> git commit -m "Etapa 4: README do Monitor de Turno"
[master 8d97eba] Etapa 4: README do Monitor de Turno
 1 file changed, 42 insertions(+)
 create mode 100644 README.md
```

#### Passo 4 — Do computador para o GitHub

Depois de criar o repositório no site (item 2 da Parte D):

```text
> git remote add origin https://github.com/SEU-USUARIO/monitor-de-turno.git
> git remote -v
origin  https://github.com/SEU-USUARIO/monitor-de-turno.git (fetch)
origin  https://github.com/SEU-USUARIO/monitor-de-turno.git (push)
> git branch -M main
> git push -u origin main
branch 'main' set up to track 'origin/main'.
To https://github.com/SEU-USUARIO/monitor-de-turno.git
 * [new branch]      main -> main
> git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

O `git push` também mostra linhas de contagem, como `Enumerating objects` e `Writing objects`. São normais.

A página do repositório, com o começo do README:

<img src="../../Ferramentas/img/gh_04_com_readme.png" alt="A página do repositório: os arquivos em cima e o README embaixo" width="430">

**Passo 5 — Convidar, clonar e sair.** Faça as Partes E e F da AT05. A resposta do clone:

```text
> git clone https://github.com/SEU-USUARIO/monitor-de-turno.git
Cloning into 'monitor-de-turno'...
```

Os códigos dos commits e os números de linhas são diferentes em cada computador.

---

<div style="break-before: page"></div>

## Semáforo da aula

Nome: ______________________________

Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei dizer a diferença entre `git commit` e `git push`. | | | |
| 2. Sei criar um repositório no GitHub e enviar um projeto. | | | |
| 3. Sei escrever um README que responde às cinco perguntas. | | | |
| 4. Sei dizer o que não pode ir para a nuvem. | | | |
| 5. Meu Monitor de Turno está no GitHub, com README e o histórico inteiro. | | | |
