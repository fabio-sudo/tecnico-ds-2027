# Gabarito — Aula 20 (LOG-A020) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**, de 24/12/2026:
>
> - os programas foram compilados e executados com o .NET SDK 10.0.100 (`_fontes/codigo_a020.py testar`): 19 programas, com os erros mais prováveis;
> - os comandos do Git foram executados com o Git 2.51.2, com três cópias do repositório. Os códigos dos commits são diferentes em cada computador;
> - o caminho no site não foi repetido. É o mesmo das Aulas 18 e 19.
>
> Um parecer completo: pasta `Parecer_Exemplo`. Programas resolvidos: pasta `Codigo`. Lista D1 a D5, rubricas e casos de dúvida: `../../Avaliacao/Criterios_e_Instrumentos_Aula_020.md`.

---

## 1. AT01 — Onde o time treina?

#### Parte A — O texto feito com pressa

| Peça | Está no texto? | Comentário |
|---|---|---|
| 1. Fatos | **Não** | "Deu tudo errado" não diz o quê, nem quando |
| 2. As mesmas perguntas | **Não** | Só fala do ginásio. Não há outra opção com preço ou horário |
| 3. Recomendação com o porquê | **Pela metade** | Recomenda o ginásio. O porquê é "todo mundo sabe". Aceite "sim" ou "não", com o motivo |
| 4. O que se perde | **Não** | — |
| 5. Fontes | **Não** | "Todo mundo sabe" não é fonte |

A frase que procura um culpado: "**O Davi marcou os treinos na escola e deu tudo errado.**" Com um fato: "Em abril, a chuva cancelou 3 dos 8 treinos na quadra da escola."

#### Parte B — O parecer de uma página

1. Na ordem do texto: O problema **1**; As três quadras **2**; O que recomendamos **3**; O que o time perde **4**; De onde vieram os dados **5**.
2. Precisa de um lugar **onde a chuva não cancele o treino**, por até R$ 150. O dado: o ginásio **é coberto** (e custa R$ 120).
3. Os dois problemas:

| | Onde está | Como corrigir |
|---|---|---|
| O número que não bate | "Ele custa **R$ 100** por mês", na recomendação. A tabela diz **R$ 120** [2] | Conferir no cartaz do ginásio e deixar o mesmo número nos dois lugares |
| O dado sem fonte | "terça e quinta, 18h", na coluna da quadra da escola | Pôr o número da fonte [1], se a secretaria informou; se não, perguntar |

4. **Não.** Com R$ 100 ou R$ 120, o ginásio cabe nos R$ 150. Corrige-se porque **quem acha um número errado deixa de confiar nos outros**.

#### Parte C — E na empresa?

| No time | Na Metalúrgica Horizonte |
|---|---|
| Três quadras | Três serviços: GitHub, Bitbucket e Azure Repos |
| "A chuva cancelou 3 dos 8 treinos" | "Na sexta-feira, três correções sumiram do programa da linha" |
| R$ 150 por mês | A exigência da carta do cenário: sete pessoas sem pagar, a ligação com o Jira ou a revisão obrigatória |

---

## 2. AT02 — A minha segunda parte do parecer

#### Parte A — Combinem antes

| Carta | O que ela exige | O serviço que os dados favorecem | O dado que decide |
|---|---|---|---|
| 1 | Sete pessoas, privado, sem dinheiro | GitHub | Sem limite de colaboradores no plano gratuito |
| 2 | Ver no Jira qual mudança resolveu cada tarefa | Bitbucket | É da mesma empresa do Jira |
| 3 | O próprio site impedir a mudança sem aprovação, sem dinheiro | Azure Repos | A política "Exigir um número mínimo de revisores" |

São os dados da pesquisa da Aula 17 (Gabarito da Aula 17, seção 5), conferida em 24/12/2026. **Os números podem ter mudado**: abra as três páginas de preço na véspera.

**Outra escolha pode estar certa**, com argumento e fonte. Os casos estão no Gabarito da Aula 17, seção 5.

#### Parte B — Um parecer completo (carta 1)

A pasta `Parecer_Exemplo` tem os sete arquivos. A parte central:

| Critério | GitHub | Bitbucket | Azure Repos |
|---|---|---|---|
| Pessoas no plano gratuito, com repositório privado | Sem limite de colaboradores [1] | Até 5 [2] | As 5 primeiras [3] |
| Como é a revisão | *Pull request*: discute, examina e aprova [4] | *Pull request*: comenta e aprova [5] | *Pull request*: comenta e vota [6] |
| Com que ferramentas combina | Tarefas e testes no próprio site [7] | Jira, da mesma empresa [8] | Azure Boards e Pipelines [9] |
| O que o nosso cenário pede: 7 pessoas sem pagar | Sim [1] | Não: paga a partir da sexta [2] | Não: paga a partir da sexta [3] |

> **Recomendamos o GitHub.** Porque, segundo a fonte [1], o plano gratuito não limita o número de colaboradores em repositórios privados. Porque nós já fizemos nele o caminho completo: *branch*, revisão, conflito e junção. A empresa perde a revisão obrigatória pelo site: a regra precisa estar escrita no acordo da equipe. Se a equipe ficasse com até cinco pessoas e usasse o Jira, a resposta mudaria.

**O que a turma costuma errar:**

| Erro | Pergunta |
|---|---|
| Casa vazia na tabela | "Você procurou e não achou, ou não procurou?" No primeiro caso: "não encontrado na página, em (data)" |
| Um serviço com três elogios, e os outros com nenhum | "Qual é a pergunta desta linha? E a resposta dos outros dois?" |
| A recomendação não usa a tabela | "Que linha da tabela prova isso?" |
| "Não perde nada" | "Então por que existem os outros dois serviços?" |
| Fonte só com o endereço | "De quando é este dado?" |
| Copiou um parágrafo do site | "Diga com as suas palavras, em uma frase. A fonte vai ao lado" |

#### Parte C — passo 3

O `git push` funcionou sem `-u origin` porque a *branch* **já está ligada à da nuvem** desde a Aula 19. O `-u` só é preciso na primeira vez.

```text
> git switch parecer-1
Switched to branch 'parecer-1'
Your branch is up to date with 'origin/parecer-1'.
> git add .
> git commit -m "Parecer: compara os três serviços"
[parecer-1 acdb2ee] Parecer: compara os três serviços
> git push
   23fe52f..acdb2ee  parecer-1 -> parecer-1
```

**Se a *branch* não está no computador:**

| Situação | O que aparece | O que fazer |
|---|---|---|
| Está só na nuvem | `fatal: invalid reference: parecer-1` | `git switch main`, `git pull` e `git switch parecer-1`: o Git traz a da nuvem |
| Nunca existiu | O mesmo erro, mesmo depois do `git pull` | `git switch -c parecer-1`. No envio, `git push -u origin parecer-1` |
| Criou com `-c` uma *branch* que já existe na nuvem | `rejected` no `git push` | Copiar os arquivos para fora, `git switch main`, `git branch -D parecer-1`, `git switch parecer-1` e trazer os arquivos de volta |

#### Grupo de quatro

Na Aula 19, a quarta pessoa começou `4_fontes.md`, na *branch* `parecer-4`. Hoje ela é a dona das fontes, e a pessoa 3 fica só com a capa:

```text
> git switch parecer-4
> git mv parecer/4_fontes.md parecer/6_fontes.md
> git commit -m "Parecer: fontes"
```

Foi testado. Na revisão, a roda vira 1 → 2 → 3 → 4 → 1.

---

## 3. AT03 — Revisar e juntar o parecer

#### Um *pull request* que atende

- **Título:** `Parecer: compara os três serviços`
- **Descrição:** "**O que mudou:** a parte 4, com a tabela dos três serviços, e a resposta à pergunta do docente na parte 1. **Por quê:** a direção quer comparar antes de decidir. **Como conferi:** abri as três páginas de preço hoje. Os números são os mesmos do Quadro."

#### Dois comentários que ajudam

- O que está bom: "A frase 'só um dos três aceita sete sem pagar' liga a tabela ao cenário. Entendi sem ler o resto."
- Com as três partes: "**Vi:** na linha da revisão, o Azure Repos está sem o número da fonte. **Por quê:** quem lê não consegue conferir. **Sugestão:** pôr o [6], que já está na lista."

#### Parte D

1. **Não** deu conflito: cada pessoa mexeu só nos próprios arquivos.
2. **Sete** arquivos: as seis partes e o `README.md`.

```text
> git switch main
> git pull
Fast-forward
 parecer/1_o_que_aconteceu.md       | 14 ++++++++++++++
 parecer/2_o_que_a_empresa_mudou.md | 16 ++++++++++++++++
 parecer/3_o_que_nos_vivemos.md     | 15 +++++++++++++++
 parecer/4_comparacao.md            | 16 ++++++++++++++++
 parecer/5_recomendacao.md          | 20 ++++++++++++++++++++
 parecer/6_fontes.md                | 17 +++++++++++++++++
 parecer/README.md                  | 18 ++++++++++++++++++
> git branch -d parecer-1
Deleted branch parecer-1 (was acdb2ee).
```

3. A capa aparece **embaixo** da lista de arquivos da pasta. Um *link* que não abre quase sempre tem o nome do arquivo escrito diferente: maiúscula, espaço ou acento.
4. É aqui que aparece a contradição mais comum: a capa foi escrita **antes** de o trio fechar a recomendação.

**Deu conflito?** Duas pessoas criaram o mesmo arquivo, quase sempre o `README.md`. Resolvam com os quatro passos da Aula 19.

---

## 4. AT04 — O painel

#### Um roteiro (carta 1)

1. O nosso cenário é uma equipe que vai passar de três para sete pessoas, sem dinheiro.
2. Comparamos os três por número de pessoas, revisão e ferramentas que combinam.
3. Recomendamos o GitHub, porque é o único em que sete pessoas cabem no plano gratuito com repositório privado.
4. Com isso, a empresa perde a revisão obrigatória pelo site. Ela vai depender do acordo.

#### Perguntas que partem do que foi dito

- "Vocês disseram que a revisão depende do acordo. Quem confere se o acordo foi cumprido?"
- "Vocês escolheram pelo Jira. E se a empresa trocar o Jira por outra ferramenta?"
- "Três pessoas cabem no gratuito. O que acontece na sexta?"

#### No fim

1. Os dois podem estar certos porque **o cenário não é o mesmo**. A tabela é parecida; a exigência é que muda.

**O resumo da mediação** (MSEP p. 123), em três frases: os três serviços guardam repositórios Git e trabalham com *pull request*; o que muda é o limite de pessoas, o que o site obriga e com quem ele combina; **a ferramenta não substitui o acordo**.

---

## 5. AT05 — O acordo de trabalho

#### Parte A

| Combinado | Resposta |
|---|---|
| "Todo mundo na quadra às 18h50..." | **C** |
| "Jogar com vontade." | **V** |
| "Não sumir no meio da partida." | **V** |
| "Quem recebe um pedido de revisão responde até o fim do dia seguinte." | **C** |
| "Ter cuidado com os conflitos." | **V** |

Uma frase reescrita: "Quem precisa sair da partida avisa no grupo antes de começar a fase."

#### Partes B e C

Um acordo completo está em `Parecer_Exemplo/acordo_de_trabalho.md`. O combinado 4 é o que resume a Aula 19: **as duas pessoas que mudaram a linha resolvem juntas, no mesmo dia, e executam os casos de teste**.

**Quando o acordo está fraco:** "todos", "sempre", "rápido" e "cuidado" são as palavras que denunciam. Pergunte: "como vocês vão saber que isto não foi cumprido?".

---

## 6. AT06 — O Campeonato da escola

**À mão:** Falcões **7** pontos (3 + 1 + 3); Lobos **5** (1 + 1 + 3). Tubarões 3 e Corujas 1.

#### As quatro fases

```csharp
double Aproveitamento(int pontos, int jogos)
{
    int possiveis = jogos * PontosDaVitoria;
    return pontos * 100.0 / possiveis;
}
```

```csharp
int PontosDoJogo(int golsFeitos, int golsSofridos)
{
    if (golsFeitos > golsSofridos)
    {
        return PontosDaVitoria;
    }

    if (golsFeitos == golsSofridos)
    {
        return PontosDoEmpate;
    }

    return 0;
}
```

```csharp
int PontosDoTime(string time)
{
    int pontos = 0;   // acumulador

    for (int i = 1; i < linhas.Length; i++)
    {
        string[] campos = linhas[i].Split(';');
        int golsMandante = Convert.ToInt32(campos[1]);
        int golsVisitante = Convert.ToInt32(campos[3]);

        if (campos[0] == time)
        {
            pontos = pontos + PontosDoJogo(golsMandante, golsVisitante);
        }

        if (campos[2] == time)
        {
            pontos = pontos + PontosDoJogo(golsVisitante, golsMandante);
        }
    }

    return pontos;
}
```

```csharp
void MostrarLider()
{
    string lider = times[0];
    int maior = PontosDoTime(times[0]);

    for (int i = 1; i < times.Length; i++)
    {
        int pontos = PontosDoTime(times[i]);

        if (pontos > maior)
        {
            maior = pontos;
            lider = times[i];
        }
    }

    Console.WriteLine($"Líder: {lider}, com {maior} pontos");
}
```

A chamada `MostrarLider();` vai logo depois de `MostrarTabela();`, no começo do arquivo.

```text
CAMPEONATO DA ESCOLA
Fase 1 - aproveitamento: confere
Fase 2 - pontos de um jogo: confere
Fase 3 - pontos do time: confere
Time        Pontos  Aproveitamento
Corujas          1          11,1 %
Falcões          7          77,8 %
Lobos            5          55,6 %
Tubarões         3          33,3 %
Líder: Falcões, com 7 pontos
```

#### O que cada erro mostra

| Erro | O que aparece | Pergunta |
|---|---|---|
| `pontos / possiveis * 100` (inteiros) | Fase 1 `ainda não`; na tabela, **0,0 %** para todos | "Quanto é 4 dividido por 9, em `int`?" |
| O empate esquecido | Fase 2 `ainda não`; Falcões 6, Lobos 3, Corujas 0 | "Falcões 1, Lobos 1: quanto cada um ganha?" |
| `>=` no lugar de `>` | Fase 2 `ainda não`; Falcões e Lobos com 9 e 100,0 % | "Quem ganha 3 pontos num 0 a 0?" |
| Só o mandante | Fase 3 `ainda não`; Falcões 4, Lobos 1, Corujas 0 | "Em quantos jogos o Lobos jogou fora?" |
| Gols do visitante trocados | Fase 3 `ainda não`; Tubarões na frente, com 6 | "Quando o time é visitante, quais gols são os dele?" |
| Laço a partir de 0 | O programa para: `FormatException`, `'gols' was not in a correct format` | "O que há na linha 0 do arquivo?" |

**Dois avisos no começo são normais** (`CS0219`): as constantes `PontosDaVitoria` e `PontosDoEmpate` ainda não são usadas. O primeiro some na fase 1, e o segundo, na fase 2. Se o do empate **continua** depois da fase 2, o empate foi esquecido ou o número 1 foi escrito solto.

**O Falcões não é o primeiro da lista de propósito.** Quem esquece de trocar o nome do líder mostra "Corujas".

```text
> git switch -c mostra-lider
> git add .
> git commit -m "Mostra o líder"
> git switch main
> git merge mostra-lider
Updating 0f08b80..0a50bdb
Fast-forward
> git log --oneline
0a50bdb Mostra o líder
0f08b80 Soma os pontos do time
87f8bfc Calcula os pontos de um jogo
06d2bd5 Calcula o aproveitamento
c70ecdf Campeonato: ponto de partida
```

**Terminou tudo?** Um desafio sem gabarito: mostrar a tabela **em ordem de pontos**. Ou, a sério: acrescentar um jogo ao `jogos.csv` e descobrir por que o aproveitamento fica errado (a constante `JogosPorTime` vale 3 para todos).

---

## 7. AT07 e a verificação do Material Teórico

**AT07.** As respostas são as da seção 2. O apoio está nas frases, e não no conteúdo: não complete os dados pelo aluno.

**Material Teórico, seção 16:**

1. A opinião pede que se acredite. O parecer deixa conferir.
2. Fatos, comparação, recomendação, o que se perde e fontes.
3. Não. São duas perguntas diferentes: preço para um, revisão para o outro.
4. "Não encontrado na página, em (data)".
5. Porque a página muda.
6. Porque mostra que as outras opções foram pensadas, e quem decide sabe o que esperar.
7. "Quem recebe um pedido responde até o fim do dia seguinte."
8. Não necessariamente: o cenário pode ser outro.

---

## 8. Recuperação da SA4 — A cantina do time

#### Parte 1 (CR01)

Use a lista P1 a P5 (Critérios da Aula 18). Uma seção `Como executar` que atende:

```text
## Como executar

1. Abra `MonitorDoTrio.slnx` no Visual Studio.
2. Aperte Ctrl + F5.
3. A tela mostra as leituras do turno e a quantidade de alertas.
```

**O comentário do docente** precisa pedir alguma coisa pequena e real. Exemplo: "**Vi** que o passo 3 não diz o que deve aparecer no fim. **Por quê:** quem nunca viu não sabe se deu certo. **Sugestão:** copiar a última linha da tela."

#### Parte 2 (CR02)

```text
> git clone estoque_da_cantina.bundle
Cloning into 'estoque_da_cantina'...
> git switch aviso-ok
> git merge main
Auto-merging Estoque/Program.cs
CONFLICT (content): Merge conflict in Estoque/Program.cs
Automatic merge failed; fix conflicts and then commit the result.
```

O fim do método, resolvido:

```csharp
    if (quantidade <= LimiteParaRepor)
    {
        return "REPOR";
    }

    if (quantidade <= LimiteParaPedir)
    {
        return "PEDIR";
    }

    return "OK";
```

| Copos | Certo | Só o lado de cima (`OK`) | Só o lado de baixo (`PEDIR`) | `PEDIR` antes de `REPOR` |
|---|---|---|---|---|
| 4 | REPOR | REPOR | REPOR | **PEDIR** |
| 10 | REPOR | REPOR | REPOR | **PEDIR** |
| 11 | PEDIR | **OK** | PEDIR | PEDIR |
| 20 | PEDIR | **OK** | PEDIR | PEDIR |
| 21 | OK | OK | **normal** | OK |

Ficar só com o lado de cima deixa um **aviso** (`CS0219`: a constante `LimiteParaPedir` não é usada). Os outros dois erros compilam **sem nenhum aviso**: só os casos mostram.

```text
*   1c3ce58 Junta a main: PEDIR e OK
|\
| * fc68d6e Avisa a hora de pedir
* | 9db2ded Mostra OK no lugar de normal
|/
* 702b467 Estoque da cantina
```

#### Parte 3 (CR03)

Use a lista D1 a D5. O cenário pede: quatro pessoas, sem dinheiro, privado, ligado ao **Azure Boards**. Os dados favorecem o **Azure Repos**: as cinco primeiras pessoas são gratuitas, e o Azure Boards é do mesmo Azure DevOps. O que se perde: a partir da sexta pessoa, o clube paga; e quem só conhece o GitHub precisa aprender outro site.

**GitHub também é aceito**, se o aluno disser que o clube perde a ligação com as tarefas, ou que não conferiu se ela existe. Copiar a recomendação da carta 1 sem falar do Azure Boards mostra que o cenário não foi lido. D1 a D4 podem estar em "sim"; use o D5 para perguntar.

#### Parte 4 (CR04)

| O que há para achar | Linhas | Por quê | Sugestão |
|---|---|---|---|
| Nomes de uma letra: `a`, `b`, `x`, `y` | 2, 3, 5, 12 | Ninguém sabe o que guardam | `coposDaNina`, `coposDoLeo`, `totalDaNina`, `totalDoLeo` |
| Números soltos: 8.40, 20 e 0.9 | 5 a 8 e 12 a 15 | Se o preço mudar, é preciso trocar em dois lugares | Constantes `PrecoDoAcai`, `ValorParaDesconto` e `ParteAPagar` |
| O mesmo bloco, duas vezes | 5 a 10 e 12 a 17 | A terceira pessoa vira a terceira cópia | Um método `TotalComDesconto(int copos)` |

**O que está bom:** o comentário da linha 1 diz para que serve; a saída mostra o nome e o preço com duas casas; a conta está certa nos dois casos.

Para o nível, use a rubrica da Aula 18: dois problemas com sugestão que dá para aplicar é nível 3. Com o que pode dar errado em cada um, e o motivo do que está bom, é nível 4. A versão limpa está em `Codigo/Recuperacao_NotaDoLanche_limpa` e mostra a mesma tela.

#### Parte 5 (CR05)

| A mensagem | Uma resposta possível |
|---|---|
| "Quem foi que mexeu no meu método?" | "O método `Classificar` mudou desde ontem. Quem mexeu pode me contar o que queria?" |
| "Esse código tá horrível, refaz." | "Na linha 5, não entendi o que `x` guarda. Que tal `totalDaNina`?" |
| "Já juntei. Você demorou muito." | "Precisei juntar hoje por causa da urgência. Pode revisar amanhã e me dizer se algo ficou errado?" |

**O nível não muda por causa de uma folha.** Ela mostra que o aluno sabe como dizer. O nível é o que se repete: registre a conversa e o que será observado na próxima atividade em equipe. Combine com o docente da próxima unidade, se a escola permitir.
