# Gabarito — Aula 18 (LOG-A018) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**, de 24/12/2026:
>
> - os programas foram compilados e executados com o .NET SDK 10.0.100 (`_fontes/codigo_a018.py testar`): 26 programas, dos quais 19 são variações;
> - os comandos do Git foram executados com o Git 2.51.2. Os códigos dos commits são diferentes em cada computador;
> - o caminho no site foi feito num repositório **privado** de teste, com seis *pull requests* abertos, revisados e juntados. Uma conta só fez os dois papéis, e por isso **a opção Approve não foi testada**.
>
> Soluções prontas: pasta `Codigo`. Lista P1 a P5, rubrica e casos de dúvida: `../../Avaliacao/Criterios_e_Instrumentos_Aula_018.md`.

---

## 1. AT01 — A jogada de treino

#### Parte A

| Passo | Resposta |
|---|---|
| 2 | O asterisco está ao lado de `treino-escanteio`. |
| 4 | `treino-escanteio`. O Git diz em que *branch* gravou. |
| 5 | O palpite certo é **bola curta**. Muita gente marca "segundo poste". É a surpresa da atividade. |
| 6 | `Escanteio: bola curta` |
| 7 | **Não.** Ela está na *branch* `treino-escanteio`. O Git trocou o conteúdo do arquivo quando a *branch* mudou. |

```text
> git switch -c treino-escanteio
Switched to a new branch 'treino-escanteio'
> git branch
  main
* treino-escanteio
> git add .
> git commit -m "Treina o escanteio no segundo poste"
[treino-escanteio bfdbfff] Treina o escanteio no segundo poste
 1 file changed, 1 insertion(+), 1 deletion(-)
> git switch main
Switched to branch 'main'
```

#### Parte B

3. A linha do escanteio: agora diz `bola no segundo poste`.
5. **Sim.** Apagar a *branch* apaga só o nome. O commit já está na `main`.

```text
> git merge treino-escanteio
Updating fe3fcd6..bfdbfff
Fast-forward
 plano_de_jogo.txt | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
> git branch -d treino-escanteio
Deleted branch treino-escanteio (was bfdbfff).
> git log --oneline
bfdbfff Treina o escanteio no segundo poste
fe3fcd6 Plano de jogo da final
```

**Fast-forward** quer dizer que a `main` não tinha nada novo: bastou avançar.

#### Parte C

2. `Lateral: Leo`. O treino da Bia ficou na *branch*.
3. O commit `Treina a Bia na lateral`, que não está em nenhum outro lugar.

```text
> git branch -d treino-lateral
error: the branch 'treino-lateral' is not fully merged
hint: If you are sure you want to delete it, run 'git branch -D treino-lateral'
> git branch -D treino-lateral
Deleted branch treino-lateral (was 13e761d).
```

5. Exemplo: "as três correções e o título novo existiriam ao mesmo tempo, cada um na sua *branch*. A cópia de sexta não apagaria nada. Ainda faltaria alguém juntar tudo com cuidado."

#### Quando dá diferente

| O que aconteceu | Por quê | Saída |
|---|---|---|
| O arquivo não mudou no `git switch main` | Faltou salvar no Bloco de Notas ou faltou o commit. A mudança veio junto: aparece `M  plano_de_jogo.txt` | Voltar à *branch*, salvar, `git add .`, `git commit` |
| O Bloco de Notas mostra o texto antigo | Ele estava aberto na hora da troca | Fechar **sem salvar** e abrir de novo. Se salvar, o texto antigo entra na *branch* errada |
| `fatal: invalid reference: mian` | Nome digitado errado | `git branch` mostra os nomes |
| `fatal: a branch named '...' already exists` | Usou `-c` para voltar | `git switch NOME`, sem `-c` |
| `merge` disse `Already up to date.` | Juntou estando na própria *branch* | `git switch main` primeiro |

---

## 2. AT02 — O repositório do trio

#### Parte A, a leitura

| Pergunta | Resposta |
|---|---|
| Que método mostra o título? | `MostrarTitulo` |
| Qual é o limite do alerta, e onde ele está escrito? | 70 °C, na constante `TemperaturaDeAlerta`, no começo do arquivo |
| O que o README pede antes de juntar uma mudança? | Um *pull request* e a revisão de outra pessoa do trio |

O `git status` da pessoa 1 mostra `.gitignore`, `MonitorDoTrio.slnx`, `MonitorDoTrio/` e `README.md`. Se aparecer `bin/` ou `obj/`, faltou o `dotnet new gitignore`.

#### A tela do ponto de partida

```text
==========================================
  MONITOR DO TRIO - Linha de prensas
==========================================
P-03  hora 1  62,0 °C  normal
P-07  hora 1  66,5 °C  normal
P-09  hora 1  64,0 °C  normal
P-03  hora 2  63,5 °C  normal
P-07  hora 2  69,5 °C  normal
P-09  hora 2  68,0 °C  normal
P-03  hora 3  64,0 °C  normal
P-07  hora 3  72,0 °C  ALERTA
P-09  hora 3  70,0 °C  ALERTA
P-03  hora 4  66,0 °C  normal
P-07  hora 4  74,5 °C  ALERTA
P-09  hora 4  71,5 °C  ALERTA
Alertas no turno: 4
```

#### Parte C

```text
> git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

---

## 3. AT03 — A minha melhoria e o meu *pull request*

#### Parte A

| | O que a tela vai ganhar | *Branch* | Em que método |
|---|---|---|---|
| Pessoa 1 | Quantas leituras chegaram, de quantas eram esperadas | `melhoria-titulo` | `MostrarTitulo` |
| Pessoa 2 | Quanto falta para o alerta, em cada leitura normal | `melhoria-leituras` | `MostrarLeituras` |
| Pessoa 3 | A maior temperatura do turno e a prensa dela | `melhoria-resumo` | `MostrarResumo` |

Duas pessoas no mesmo método? **Não.** É por isso que hoje não há conflito. Ninguém mexe em `Classificar`: ele fica para a Aula 19.

#### Partes B e C

- Passo 4 da Parte B: **Sim**, só linhas com `+`.
- Passo 2 da Parte C: **Não** foi recusado. A *branch* é só dele, e na nuvem ninguém mexeu nela. Na Aula 17, os dois enviavam para a **mesma** `main`.
- Passo 3 da Parte C: **Não.** A `main` só muda quando o *pull request* for juntado.

```text
> git push -u origin melhoria-titulo
 * [new branch]      melhoria-titulo -> melhoria-titulo
branch 'melhoria-titulo' set up to track 'origin/melhoria-titulo'.
```

#### Parte D, exemplos que atendem

| | Título | O que mudou | Como testei |
|---|---|---|---|
| 1 | Mostra quantas leituras chegaram | O título mostra quantas leituras chegaram, de quantas eram esperadas. | Executei: apareceu "Leituras recebidas: 12 de 12". Apaguei uma linha do arquivo e apareceu "11 de 12". |
| 2 | Mostra quanto falta para o alerta | Cada leitura normal mostra quanto falta para o alerta. | Executei: a P-07 na hora 2 mostra 69,5 °C e "faltam 0,5 °C". |
| 3 | Mostra a maior temperatura do turno | O resumo mostra a maior temperatura do turno e de qual prensa ela é. | Executei: "Maior do turno: 74,5 °C, na P-07". Conferi no arquivo. |

O **por que** de cada um está no arquivo da melhoria, em "Para que serve". Peça com as palavras do aluno.

**Não atende:** título "mudanças" ou "Update Program.cs"; teste "funcionou".

---

## 4. AT04 — O VAR do código

#### Parte A

| Monte | Letras | Por quê |
|---|---|---|
| **Ajuda** | **A, C, F, G** | Dizem o que viram. A e C dão o nome ou a constante. G pergunta e já aponta a saída |
| **Vago** | **E, H** | "Arruma isso." Arrumar o quê? "Legal." O que é legal? |
| **Fala da pessoa ou ofende** | **B, D** | B ofende o trabalho; D fala de quem escreveu ("você nunca") |

1. O **F**. Ele diz que caso foi testado (25 a 24) e que a regra dos dois pontos funciona. Quem escreveu fica sabendo que aquela parte está conferida.
2. Exemplos:
    - E, na linha 6: "O 2 está solto. Quem não conhece vôlei não sabe que é a vantagem mínima. Que tal `const int VantagemMinima = 2;`?";
    - H: "Legal: com 25 a 22 apareceu a vitória, e a conta da vantagem numa variável deixou o `if` curto."

**Dúvida comum:** o B pode cair em "vago", porque também não diz o que fazer. Aceite, se o trio perceber que ele ofende. A pergunta: "o que você faria depois de receber este?".

#### Parte B

| O que apontar | Vi | Por quê | Sugestão |
|---|---|---|---|
| O nome `x` | `x` na linha 3 | Não diz o que guarda. Só se entende lendo a conta | `porcentagem` |
| O `120` | 120 solto na conta | É a vida máxima. Se o personagem subir de nível, alguém precisa saber que é aqui | `const int VidaMaxima = 120;` |
| O `30` do `if` | 30 solto na comparação | Confunde com a vida, que também é 30. Um é ponto, o outro é por cento | `const int PorcentagemDeAviso = 30;` |

O que está bom, por exemplo: a mensagem é clara para quem joga; a conta multiplica antes de dividir, e por isso não perde a porcentagem.

Os dois códigos revisados estão em `Codigo/AT04_Set_revisado` e `Codigo/AT04_Vida_revisada`. A tela não muda: `O Azul venceu o set!` e `Vida: 25%`, `Procure um kit médico!`.

---

## 5. AT05 — Revisar, responder e juntar

#### O que há para achar em cada rascunho

| Rascunho | Problema 1 | Problema 2 | Por que importa |
|---|---|---|---|
| **1 — título** | `x` não diz o que guarda → `recebidas` | O `12` solto → `const int LeiturasDoTurno = 12;` | Se entrar uma prensa nova, serão 16 leituras |
| **2 — leituras** | O `70` solto, **duas vezes**. Já existe `TemperaturaDeAlerta` | `d` não diz o que guarda → `margem` | Veja abaixo: com o limite em 65, o programa mostra uma conta errada |
| **3 — resumo** | `m` e `p` não dizem o que guardam → `maior`, `prensa` | `MostrarResumo` faz **duas tarefas** → um método `MostrarMaior()` | Quem procurar a maior temperatura não vai achar pelo nome do método |

O problema do rascunho 2 é o mais sério. Mude a constante para 65 e execute:

```text
P-07  hora 1  66,5 °C  ALERTA (faltam 3,5 °C)
```

É um alerta que diz que ainda falta. **Um número solto que já tem nome vira um erro no dia em que o limite muda.** Com `TemperaturaDeAlerta` nos dois lugares, isso não acontece.

#### Uma revisão que chega ao nível 4 (rascunho 1)

<img src="img/revisao_do_titulo.png" alt="A revisão real do rascunho 1: um comentário geral e dois comentários em linhas, um sobre o nome x e outro sobre o 12 solto" width="520">

A resposta de quem escreveu, depois de corrigir:

<img src="img/resposta_do_titulo.png" alt="As respostas: Concordo, mudei para recebidas; e Boa, criei a constante LeiturasDoTurno" width="520">

#### Outros comentários que atendem

- Rascunho 2: "O 70 já tem nome neste arquivo: `TemperaturaDeAlerta`. Se o limite mudar, esta linha fica para trás."
- Rascunho 2: "`d` não diz o que guarda, e o 70 aparece de novo. Que tal `double margem = TemperaturaDeAlerta - temperatura;`?"
- Rascunho 3: "`m` e `p` não dizem o que guardam. Que tal `maior` e `prensa`?"
- Rascunho 3: "O `MostrarResumo` agora conta os alertas e também procura a maior: são duas tarefas. Que tal um método `MostrarMaior()` só para isto?"

O rascunho 3 dá mais trabalho para corrigir. Se faltar tempo, a pessoa 3 troca os nomes e **responde por escrito** que o método novo fica para um próximo *pull request*. Isso atende P4 e P5.

#### A sugestão pronta do GitHub, no rascunho 2

<img src="img/sugestao_nas_leituras.png" alt="A sugestão real no rascunho 2: a linha com 70 em vermelho e a linha com TemperaturaDeAlerta em verde" width="520">

#### Parte D

1. O palpite certo: **só a sua** melhoria, se ainda estiver na sua *branch*; ou **nenhuma**, se já voltou para a `main` sem o `git pull`.
3. As três.
4. **Uma.** As outras vieram com o `git pull`, da `main` da nuvem, onde os três *pull requests* foram juntados.
7. **Nenhuma** sumiu. Exemplo do que foi diferente: "cada um trabalhou na sua *branch*, e as mudanças foram juntadas uma a uma, com outra pessoa conferindo".

```text
> git pull
Updating 12d08bb..66f3c1c
Fast-forward
 MonitorDoTrio/Program.cs | 31 +++++++++++++++++++++++++++++++
```

#### A tela final, com as três melhorias revisadas

```text
==========================================
  MONITOR DO TRIO - Linha de prensas
  Leituras recebidas: 12 de 12
==========================================
P-03  hora 1  62,0 °C  normal (faltam 8,0 °C)
P-07  hora 1  66,5 °C  normal (faltam 3,5 °C)
P-09  hora 1  64,0 °C  normal (faltam 6,0 °C)
P-03  hora 2  63,5 °C  normal (faltam 6,5 °C)
P-07  hora 2  69,5 °C  normal (faltam 0,5 °C)
P-09  hora 2  68,0 °C  normal (faltam 2,0 °C)
P-03  hora 3  64,0 °C  normal (faltam 6,0 °C)
P-07  hora 3  72,0 °C  ALERTA
P-09  hora 3  70,0 °C  ALERTA
P-03  hora 4  66,0 °C  normal (faltam 4,0 °C)
P-07  hora 4  74,5 °C  ALERTA
P-09  hora 4  71,5 °C  ALERTA
Alertas no turno: 4
Maior do turno: 74,5 °C, na P-07
```

É a mesma tela com os rascunhos e com a versão revisada: **a revisão melhora o código, e não muda o que o programa faz.** O código está em `Codigo/MonitorDoTrio_revisado`.

**A ordem não importa.** As três melhorias foram juntadas nas 6 ordens possíveis, com os rascunhos e com as versões revisadas, sem conflito.

#### Apareceu conflito. E agora?

Alguém mexeu fora do combinado: apagou uma linha do colega, colou no método errado ou mudou a formatação do arquivo inteiro. A saída mais curta hoje:

1. feche o *pull request*, em **Close pull request**, sem juntar;
2. no computador: `git switch main`, `git pull`, `git switch -c NOME-2`;
3. cole a melhoria de novo, no lugar certo, e abra outro *pull request*.

Resolver o conflito é o assunto da Aula 19. Guarde o caso: ele é um ótimo começo de aula.

---

## 6. O grupo de quatro pessoas

A quarta pessoa recebe `../Grupo_de_Quatro/melhoria_4.txt`, *branch* `melhoria-media`. O anel da revisão fica 1 → 2 → 3 → 4 → 1. As quatro foram juntadas nas 24 ordens possíveis, com os rascunhos e com as versões revisadas, sem conflito.

- **Para achar:** `s` → `soma`; o `12` solto → `linhas.Length - 1`, com nome.
- **Por que importa:** com uma leitura a menos no arquivo, o rascunho mostra `61,7 °C`; a versão certa, `67,3 °C`.
- Neste grupo, a AT06 não se aplica, porque a média já foi feita.

---

## 7. AT06 — A quarta melhoria

Solução em `Codigo/AT06_QuartaMelhoria`:

```csharp
void MostrarMedia()
{
    double soma = 0;   // acumulador

    for (int i = 1; i < linhas.Length; i++)
    {
        soma = soma + TemperaturaDaLinha(linhas[i]);
    }

    Console.WriteLine($"Média do turno: {soma / (linhas.Length - 1):F1} °C");
}
```

5. O próximo `git push` seria recusado, com `[rejected]` e `(fetch first)`: o site tem um commit que falta no computador. É o mesmo aviso da Aula 17.

**Erros comuns:** começar a *branch* sem voltar para a `main` (o *pull request* aparece com mudanças que não são dele); dividir por `linhas.Length` (mostra 62,4 °C, porque conta o cabeçalho); dividir por 12 (número solto).

---

## 8. AT07 — O caminho em passos menores

Não tem lacunas. A dúvida mais comum está no passo 5: se entre os colchetes aparecer `main`, o aluno pulou o passo 1. Se ainda não enviou, `git switch -c BRANCH` resolve (Guia do Git, seção 30).

---

## 9. Verificação do Material Teórico (seção 16)

1. As duas deixam tentar uma mudança sem mexer no que já funciona. Se der certo, ela entra no plano oficial.
2. Não. Está gravada na outra *branch*. Volte para lá com `git switch`.
3. `git switch -c NOME`.
4. Com `git branch`: o asterisco mostra a atual. O `git status` também diz.
5. Porque só você envia para ela. A nuvem não tem nada, nessa *branch*, que falte no seu computador.
6. O que mudou, por que e como foi testado.
7. Exemplo: "`x` não diz o que guarda. Só entendi lendo a linha de baixo. Que tal `recebidas`?"
8. Não. Corrija na mesma *branch*, grave e envie. O pedido se atualiza sozinho.
9. Ir para a `main` e trazer: `git switch main` e `git pull`.
10. Responde com o motivo, com respeito. Se os dois não se entenderem, conversa ou chama uma terceira pessoa.
