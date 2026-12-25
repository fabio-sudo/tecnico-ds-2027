# Guia do docente — tutorial para aplicar a Aula 8 (BE-A008) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_008.md`;
> - lista V1 a V8, ficha da dupla e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_008.md`;
> - guias das ferramentas, os mesmos de Lógica: Visual Studio, seções 9, 10, 21 e 23; Git, seções 23, 27 e 38; draw.io, seções 6 a 10;
> - prender o triângulo no draw.io: Material Teórico, seção 11;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (49 slides).
>
> **Sobre as telas.** As imagens do Visual Studio e do draw.io são capturas reais de 25/12/2026. As saídas do console e do Git aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 24 | 1-7 | **Atividade 1** — O guerreiro e o mago | O problema do código copiado | Papel; **Visual Studio** | Achar o que se repete e o defeito do mago |
| E2 | 26 | 8-13 | **Atividade 2** — É um ou tem? | O teste da frase; os nomes | **Placas de papel** | Explicar a placa com a frase |
| E3 | 44 | 14-21 | **Atividade 3** — Os personagens do jogo | Classe base, classe derivada, `base`, `abstract` | **Visual Studio** | O arqueiro escrito sem ajuda |
| — | 15 | 22 | Intervalo | — | — | — |
| E4 | 30 | 23-29 | **Atividade 4** — Os jogos escolares; demonstração | Do diagrama para o código; o triângulo | **Visual Studio**; **draw.io** | Duas classes e três ligações presas |
| E5 | 85 | 30-45 | **Atividade 5** — A oficina recebe os tornos, em dupla | A herança no projeto de verdade | **Visual Studio**; **draw.io**; **Terminal**; **GitHub** | Sete equipamentos na tela e commits das duas pessoas |
| E6 | 16 | 46-49 | Fechamento | Resumo; semáforo da aula e da dupla | Projetor; papel | Sair da conta antes de sair da sala |

Soma: 24 + 26 + 44 + 30 + 85 + 16 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Uma frase para repetir o dia todo:** "todo ___ é um ___?".

**O caminho da aula.** Cada ideia aparece no papel, no treino e só depois na oficina:

| Etapa | O que entra de novo | Onde volta no desafio |
|---|---|---|
| AT01 | A mesma regra em dois lugares | Por que não copiar a prensa para fazer o torno |
| AT02 | "É um" e "tem" | Parte A: o que é de todo equipamento |
| AT03 | As duas peças; `abstract`; a lista que cabe todos | Partes A, B e C |
| AT04 | Do diagrama para o código; o triângulo | Parte C: a `Torno`; Parte D: o diagrama |

**O que não entra hoje:** cada classe responder do seu jeito (`virtual`, `override`), método abstrato e interface, que são da Aula 9. Se perguntarem por `protected` ou por duas bases, o Gabarito, seção 8, tem a resposta curta e testada.

---

## 2. Antes da aula

### Um dia antes

A Aula 8 é no dia seguinte ao da Aula 7 no cronograma. Imprima e teste **antes das duas**.

- [ ] Contar os vermelhos das frases 1 a 3 do semáforo da Aula 7 e escolher a pergunta da abertura (Critérios, seção 2).
- [ ] Ler o que cada pessoa escreveu em "na próxima aula, eu vou mudar" e devolver as folhas para a turma ler na preparação da AT05.
- [ ] Fazer a AT03, a AT04 e a AT05 num computador do laboratório, do começo ao fim (PEN-05). **Faça o Renomear com Ctrl + R, Ctrl + R:** o resultado foi testado, mas o atalho pode mudar conforme o perfil de teclado.
- [ ] Imprimir `../Atividades/Placas_AT02.pdf`, 2 páginas A4 por grupo de quatro. Cada folha se corta ao meio: são três placas e um cartão com as regras.
- [ ] Imprimir, por aluno: a AT01, a AT02, a AT03, a AT04 e o fechamento. Por dupla: a AT05. Separe algumas cópias da AT06 e da AT07.
- [ ] Compactar `Codigo_Fonte` e a pasta `Atividades/drawio` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas** estão só lá. Entregue o `Material_Teorico.pdf` **depois da AT02** e o `Apresentacao.pdf` **depois da aula**: os dois mostram a ideia da dinâmica.

<img src="../Atividades/img/placas_at02.png" alt="A primeira folha das placas da AT02, para cortar ao meio: É UM e TEM" width="430">

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: copiar `AT01_GuerreiroEMago`, `AT03_OsPersonagens`, `AT04_JogosEscolares` e `Exemplo_RedeSocial` para uma pasta sua, abrir o Visual Studio e aumentar a fonte (**Ctrl** e a roda do mouse).
- [ ] Abrir `AT04_JogosEscolares.drawio` no draw.io, em outra aba.
- [ ] Deixar `PontoDePartida_Aula7/SA1_CadastroDaOficina` num pen drive ou na pasta da rede, para a dupla que está sem projeto.
- [ ] Deixar `Gabaritos/Codigo/Turno_X` e `Turno_Y` numa pasta sua, **fechados**.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT03, a AT04 e a AT05 | 2h | 30 min |
| Imprimir e cortar as placas; imprimir o caderno | 15 min | 5 min |
| Depois da aula: semáforo, ficha da dupla e registro | cerca de 3 min por dupla | o mesmo |

---

## 3. Passo a passo da aula

### E1 — O mago com vida negativa (24 min · slides 1 a 7)

1. **O caminho de hoje (2 min · slides 1 e 2).** Leitura rápida. Os tornos chegaram, e o programa ainda não sabe disso.
2. **A frase com mais vermelhos (4 min · slide 3).** Uma pergunta, uma resposta curta. Anote no quadro quem ainda tem convite, envio ou diagrama da Aula 7 para terminar: isso se resolve na preparação da AT05.

#### Atividade 1 — O guerreiro e o mago (AT01 · 16 min · slides 4 a 6)

| | |
|---|---|
| **O que vai ser ensinado** | Nada novo: ler duas classes e achar o que se repete |
| **Ferramenta** | Papel por 8 minutos; depois, o Visual Studio |
| **O que esperar do aluno** | As linhas circuladas e a vida prevista antes de executar |

1. **Papel (8 min · slide 5).** **Não vale nota.** Silêncio. Passe pelas mesas sem corrigir.
2. **Tela (4 min · slide 6).** Cada um abre `AT01_GuerreiroEMago` e executa. A turma vai rir do Milo com -30. Deixe.
3. **Conversa (4 min).** Conte as mãos e use a tabela da seção 3 dos Critérios.

| Pergunta | Resposta | O erro mais comum |
|---|---|---|
| 1 | `Nome`, `Vida`, as linhas do construtor e `ReceberDano` | Achar que os dois `ReceberDano` são iguais |
| 3 | Bruna, 0; Milo, -30 | Dar 0 para os dois |
| 4 | Falta o `if`, na `Mago` | "O jogo está errado", sem dizer onde |
| 5 | Dez | "Um", de quem já pensa como programador. Peça para guardar |

**Não deixe consertar o mago.** Alguém vai querer copiar o `if` para lá. Diga: "e quando chegarem o arqueiro, o curandeiro e o ladrão?". O conserto da AT03 é melhor.

**A ponte (2 min · slide 7).** Agora mostre o desenho com o que se repete marcado: a mesma regra em dois lugares. Uma foi consertada, a outra não.

<img src="../img/duas_classes.png" alt="As classes Guerreiro e Mago lado a lado, com Nome, Vida e ReceberDano marcados nas duas" width="500">

### E2 — É um ou tem? (26 min · slides 8 a 13)

#### Atividade 2 — É um ou tem? (AT02 · 18 min · slides 8 a 10)

| | |
|---|---|
| **O que vai ser ensinado** | Uma frase que decide se uma classe pode herdar de outra |
| **Ferramenta** | Três placas de papel por grupo. Sem computador |
| **O que esperar do aluno** | Levantar a placa e explicar com "todo ___ é um ___" |

1. **Grupos e regras (2 min · slides 8 e 9).** Quatro pessoas. A cada frase, uma pessoa diferente levanta a placa.
2. **As frases (12 min · slide 10).** Leia a frase com um "humm" no lugar da lacuna. Conte 20 segundos e diga "já!". Chame **um** grupo para explicar, de preferência um que levantou uma placa diferente. São cerca de 70 segundos por frase.
3. **Fechamento (4 min).** Cada um escreve a frase própria. Ouça três.

| Frase | O que costuma acontecer | O que perguntar |
|---|---|---|
| 4, moto e motor | "A moto é um motor com rodas" | "Você estaciona um motor?" |
| 5, animal e gato | Metade levanta É UM | "**Todo** animal é um gato? E o cachorro?" |
| 8, mago e guerreiro | "Os dois lutam" | "Todo mago é um guerreiro? Quem é o quê dos dois?" |
| 9, ordem e serviços | Silêncio: é da aula de ontem | "Que losango a gente pôs?" |

**A resposta das frases.** É um: 1, 3, 7 e 10. Tem: 2, 4, 6 e 9. Nenhum: 5 e 8.

**As duas que valem a aula: 5 e 8.** A 5 mostra que a frase tem um lado certo. A 8 mostra que ser parecido não basta: o que os dois têm em comum mora em outra classe.

#### Os nomes (8 min · slides 11 a 13)

1. **O teste da frase (2 min · slide 11).** Três exemplos com o time. O terceiro liga com ontem: o time **tem** jogadores.
2. **Os nomes (3 min · slide 12).** O que é comum sobe para uma classe só: a **classe base**. As outras aproveitam: são as **derivadas**. O nome disso é **herança**. Quem conhece "classe mãe" e "classe filha" pode usar.
3. **As duas peças (3 min · slide 13).** Escreva 1 e 2 no canto do quadro e deixe até o fim da aula: `: Personagem`, depois do nome da classe; `: base(nome)`, depois do construtor.

### E3 — Os personagens do jogo (44 min · slides 14 a 21)

#### Atividade 3 — Os personagens do jogo (AT03 · 38 min, mais 6 de conversa · slides 14 a 21)

| | |
|---|---|
| **O que vai ser ensinado** | Separar o que é comum e escrever classes derivadas |
| **Ferramenta** | Visual Studio, com o projeto `AT03_OsPersonagens` |
| **O que esperar do aluno** | Ler o erro planejado, prever a vida do Milo e escrever o `Arqueiro` sem ajuda |

1. **Passo 1, a base (8 min · slide 15).** Escreva junto. A palavra do passo é **recortar** (Ctrl + X). Quem copia deixa duas cópias, e o problema volta. Enquanto a base não estiver ligada, o projeto não compila: avise.
2. **Passo 2, o erro planejado (5 min · slide 16).** Só a primeira peça. Todos executam e leem. "O que a mensagem pede?" O **nome**. "Quem precisa dele?" O personagem.

<img src="../img/vs_sem_base.png" alt="O Visual Studio com a classe Guerreiro : Personagem e o erro CS7036 na Lista de Erros" width="540">

3. **Passo 3, a segunda peça (3 min, mais 3 de desenho · slide 17).** Execute: a linha da Bruna é a mesma. Mostre o desenho: a base preenche a parte dela, e o guerreiro completa.

<img src="../img/nasce_em_duas_etapas.png" alt="O objeto nasce em duas etapas: primeiro a parte da base, depois a parte da derivada" width="540">

4. **Passo 4, o mago (4 min, mais 3 de conversa · slide 18).** Peça a previsão **no papel**. Execute: **0**. "Quem consertou o `Mago`?" Ninguém. É o momento da aula: espere a turma perceber sozinha.

    Se alguém continua com **-30**, não apagou a cópia antiga. O Visual Studio mostra três avisos `CS0108`. Projete a tela dessa pessoa, se ela quiser: é o melhor erro do dia.

5. **Passo 5, o arqueiro (8 min · slide 19).** **Não ajude nos primeiros 4 minutos.** Conte quantos conseguem: é a sua melhor pista para o desafio. A pergunta no fim: "quantas vezes você escreveu a regra do dano?".
6. **Passo 6, `abstract` (5 min · slide 20).** Primeiro deixe funcionar: aparece "Alguém: 100 de vida". "Que personagem é esse?" Depois, a palavra. O erro agora é **o que a gente quer**.

<img src="../img/vs_abstrata.png" alt="O Visual Studio com new Personagem sublinhado e o erro CS0144 na Lista de Erros" width="540">

7. **Passos 7 e 8, a lista (5 min · slide 21).** Três tipos na mesma lista. No passo 8, o `Mana` não aparece: nem todo personagem tem.

#### Erros que vão aparecer

| O que aparece | Causa | Pergunta |
|---|---|---|
| CS7036 | Faltou a segunda peça | "O que o personagem precisa para nascer?" |
| CS0272, na derivada | Ficou uma linha que grava num dado da base | "Quem é o dono desse dado agora?" |
| Aviso CS0108 | O mesmo nome nas duas classes | "Você recortou ou copiou?" |
| CS1729, `"Personagem" não contém um construtor` | A base ficou sem construtor | "Quem recebe o nome lá em cima?" |
| CS1061, `Vida` ou `Nome` | Faltou `: Personagem`, ou recortou e não colou | "Leia a primeira linha da classe em voz alta" |

### Intervalo (15 min · slide 22)

### E4 — O triângulo (30 min · slides 23 a 29)

**O triângulo (2 min · slide 23).** Leia **de baixo para cima**: "o Guerreiro **é um** Personagem". O triângulo encosta na base. Não tem número: a pergunta não é "quantos?".

<img src="../img/diagrama_personagens.png" alt="Personagem, abstrata, com Guerreiro, Mago e Arqueiro ligados pelo triângulo vazio" width="460">

#### Atividade 4 — Os jogos escolares (AT04 · 25 min · slides 24 a 27)

| | |
|---|---|
| **O que vai ser ensinado** | Escrever a classe a partir do diagrama e prender o triângulo |
| **Ferramenta** | Visual Studio, com o projeto `AT04_JogosEscolares`; draw.io, com `AT04_JogosEscolares.drawio` |
| **O que esperar do aluno** | A `Nadador` sem ajuda; o triângulo do lado certo |

1. **Parte A (14 min · slide 25).** Avise: "são **11** erros, e todos somem quando as duas classes ficarem prontas". Faça a `Corredor` com a turma, perguntando: "de onde vem o nome? para onde ele vai?". A `Nadador` é deles.

    A pergunta 2 é a que prende: o construtor recebe dois valores e passa **um**. O outro fica.

2. **Parte B (11 min · slides 26 e 27).** Prenda o primeiro triângulo no projetor, devagar, dizendo cada gesto:

| Gesto | O que fazer | Onde a turma erra |
|---|---|---|
| 1 | Clicar **em cima da linha** do triângulo: aparecem as bolinhas azuis | Clicar no vazio, e mover a página |
| 2 | Arrastar a bolinha **do triângulo** até o nome `Atleta` | Começar pela outra ponta e prender ao contrário |
| 3 | Arrastar a outra bolinha até o nome `Corredor` | Soltar antes de a borda ficar azul |
| 4 | Testar: mover a caixa pelo nome. A linha vai junto | Não testar |

<img src="../Atividades/img/tela_02_prender_na_base.png" alt="A ponta do triângulo sobre a caixa Atleta, com a borda azul" width="330">

<img src="../Atividades/img/tela_04_primeira_heranca.png" alt="O triângulo preso entre Corredor e Atleta" width="330">

O segundo triângulo e o losango são do aluno. O losango vazio é de ontem: a delegação **tem** atletas. **Ctrl + Z** desfaz qualquer gesto.

**Demonstração — A rede social (3 min · slides 28 e 29).** Abra o `Exemplo_RedeSocial` e execute. Abra a `Publicacoes/Video.cs`: "onde estão as duas peças? Quem confere a duração? Por que não é a base?". Depois, a turma lê os quatro sinais do slide 29 em voz alta: é um, guarda um, guarda vários que já existiam, guarda vários e cria cada um.

```text
Duda: foto "Treino de sábado"
Rafa: vídeo de 12 s
MURAL
- Duda: 2 curtida(s)
- Rafa: 1 curtida(s)
```

### E5 — A oficina recebe os tornos, em dupla (85 min · slides 30 a 45)

#### Antes do desafio (9 min · slides 30 a 34)

1. **Os tornos chegaram (2 min · slides 30 e 31).** Prensa se confere pela temperatura; torno, pela rotação. É a segunda de seis aulas da SA2.
2. **Do treino para a oficina (2 min · slide 32).** A turma completa a coluna da oficina antes de você ler. **Não mostre o que sobe para a base:** é o item 1 da Parte A.
3. **Mudar sem quebrar (3 min · slide 33).** Três regras: um passo por vez, execute, confira a tela. Mostre o **Ctrl + R, Ctrl + R** no seu projeto, com um nome qualquer.
4. **Os papéis invertem (2 min · slide 34).** Hoje a **Pessoa 2** digita as Partes A e B; a **Pessoa 1**, as Partes C e D. As duas começam com `git pull`.

#### Atividade 5 — A oficina recebe os tornos (AT05 · 76 min · slides 35 a 45)

| | |
|---|---|
| **O que vai ser ensinado** | Separar o que é comum num programa que já funciona e incluir um tipo novo |
| **Ferramenta** | Visual Studio, draw.io, Terminal e GitHub |
| **O que esperar do aluno** | A mesma tela no fim da Parte A; os tornos na C; quatro testes; o diagrama versão 3 |

| Quando | Parte | O que fazer |
|---|---|---|
| 0 a 6 min | Preparação: `git pull`, executar e dizer o que vai mudar | Quem tem convite ou envio de ontem para terminar resolve agora. Sem internet: **plano B** (abaixo) |
| 6 a 28 min | A — a máquina vira prensa (slides 36 e 37) | A tabela no papel vem **antes** do código. É a AT03 de novo. Quem não tiver criado a `Equipamento` aos 18 min recebe a AT07 |
| 28 a 38 min | B — a ordem aceita qualquer equipamento (slide 38) | Dois lugares para trocar o tipo e dois nomes para renomear. Commit e `git push` da Pessoa 2 |
| 38 a 60 min | C — os tornos (slides 39 a 42) | **Troca de computador.** A Pessoa 1 começa com `git pull`. A `Prensa` aberta ao lado é o modelo |
| 60 a 76 min | D — o diagrama, versão 3 (slide 43) | Mais apagar do que digitar. Quem não terminar traz na Aula 9 |

**Comece a conferir (slide 44) aos 45 min,** pela dupla mais adiantada. São cerca de 4 min por dupla. Pergunte sempre a quem **não** digitou aquela parte.

**A tabela da Parte A** é o coração do dia. A linha que divide a turma é o `CalcularSituacao`: "todo equipamento tem uma situação". É verdade, e a conta de cada um é diferente. Hoje ele fica na `Prensa`. Diga: "guardem essa ideia, ela é a aula que vem".

**O Renomear.** Clicam no nome da classe, **Ctrl + R, Ctrl + R**, digitam `Prensa` e teclam **Enter**. Se o arquivo continuar com o nome antigo, clicam nele com o botão direito, no Gerenciador de Soluções, e escolhem **Renomear**.

**Entre recortar e ligar, o projeto não compila.** São muitos erros, e é o esperado. Quem executa no meio se assusta. Avise antes: "só executem depois das duas peças".

**O recorte some se alguém copiar outra coisa no meio.** Oriente: recorta, muda de arquivo, cola. Só depois o próximo pedaço. **Ctrl + Z** salva.

**A classe `Equipamento` vai na pasta `Maquinas`.** Assim nenhum `using` muda. O nome da pasta ficou antigo, e tudo bem: pasta é só a gaveta.

**A pergunta do item 6 da Parte C** é o ponto alto: a ordem 105 é de um torno, e ninguém mexeu na `OrdemDeServico`. "Quem escreveu essa classe conhecia o torno?"

**Os testes T1 e T3 não compilam.** Alguns alunos acham que erraram o teste. Mostre: o compilador recusou uma ideia errada antes de o programa existir. É a recusa mais barata que há.

**O torno acima do limite.** O TORNO-02 aparece `ACIMA DO LIMITE`. Uma conversa de um minuto: o programa avisa, e quem decide parar a máquina é uma pessoa, com o procedimento da empresa.

#### Plano B, sem internet ou sem conta (PEN-10)

A dupla trabalha num computador só, o que tiver a versão da Aula 7. Para o histórico mostrar as duas pessoas, quem senta para digitar põe o próprio nome **neste repositório**, antes do commit:

```text
> git config user.name "Nome de quem digita"
> git config user.email "email-de-quem-digita@example.com"
```

O envio fica para o começo da Aula 9.

**Trio:** a terceira pessoa digita a Parte D, no computador dela, depois de um `git pull`.

**Dupla sem projeto:** entregue o `PontoDePartida_Aula7`. Antes da Parte A: `git init`, `dotnet new gitignore`, um commit do que recebeu e o primeiro envio (Guia do Git, seções 21 e 22).

**Dupla que não terminou a Aula 7:** entregue também o `PontoDePartida_Aula7`, numa pasta nova. O que falta da Aula 7 vira estudo, com o caderno dela.

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Não sei se isso sobe" | "O torno tem isso?" |
| "Apareceram vinte erros" | "Você já pôs os dois-pontos na `Prensa`?" |
| "Os nomes das prensas sumiram da tela" | "Leia o aviso amarelo. Onde está escrito o `Nome`?" |
| "A mensagem pede o `nome`" | "Quem passa o nome para cima?" |
| "O construtor do torno recebe três coisas, e a base, duas" | "Qual das três é só do torno?" |
| "A ordem não aceita o torno" | "Que tipo está escrito nos parênteses dela?" |
| "Quero mostrar a situação na lista de cima" | "Todo equipamento sabe responder isso hoje?" |
| "O colega enviou, e aqui não mudou nada" | "O que a gente digita para trazer?" |
| "`[rejected]`" | "Tem alguma coisa lá que falta aqui?" |

**O envio recusado.** `git pull --no-edit` e depois `git push`. Guia do Git, seção 38.

O histórico esperado, com duas pessoas fictícias:

```text
> git log --oneline
1e71f57 Diagrama de classes, versão 3
44a0815 Os tornos entram no cadastro
031811c Prensa herda de Equipamento, e a ordem aceita qualquer equipamento
dc14f7e Diagrama de classes, versão 2
```

**A ficha da dupla (BE-CS03).** Enquanto circula, anote **fatos**, sem nível. Hoje há um fato novo para procurar: a pessoa fez o que prometeu ontem? (Critérios, seção 6).

**Quem não vai terminar.** As Partes A e B prontas já são a herança inteira. A Parte C pode ser feita com a AT07. A Parte D fica para a Aula 9.

**Quem terminar antes** faz a AT06, individualmente (slide 45). O extra do item 6 é uma pequena prova da Aula 12: um tipo novo, sem mexer no que existe.

### E6 — Fechamento (16 min · slides 46 a 49)

1. **O que fica de hoje (4 min · slide 46).** A turma completa cada linha antes de você ler.
2. **O semáforo da aula e da dupla (6 min · slide 47).** Individual, no papel, **sem mostrar para o colega**. As frases 4 a 6 são as de ontem; no fim, cada um diz se mudou o que prometeu. Recolha.
3. **Próxima aula (3 min · slide 48).** O `CalcularSituacao` está na `Prensa` e na `Torno`. O supervisor quer percorrer a lista de equipamentos e pedir "faça a sua inspeção", e cada um responde do seu jeito. Como? É a Aula 9. Lembre quem ficou com o diagrama para terminar.
4. **Antes de sair (3 min · slide 49).** Todos os commits enviados? Conta fechada no navegador **e** no Windows (Guia do Git, seção 27).

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O **Ctrl + R, Ctrl + R** não faz nada | O perfil de teclado é outro, ou o cursor não está no nome | Botão direito no nome e **Renomear** |
| O arquivo continua `Maquina.cs` | A opção de mudar o arquivo não estava marcada | Gerenciador de Soluções: botão direito no arquivo e **Renomear** |
| O Visual Studio pergunta se quer continuar com a última compilação | Há um erro no código | Responder **Não** e ler a **Lista de Erros** |
| A tela não mudou depois de um erro | A última versão boa foi executada | O mesmo: ler a **Lista de Erros** |
| O `git pull` diz que há mudanças locais que seriam perdidas | A pessoa mexeu no projeto em casa e não gravou | `git add .`, `git commit` e depois `git pull --no-edit`. Se der conflito, Guia do Git, seções 41 e 42 |
| O commit saiu com o nome de outra pessoa | O `user.name` do computador é de quem usou antes | `git config user.name "..."`, **dentro** da pasta do projeto. Vale do próximo commit em diante |
| A ligação do draw.io não gruda | Soltou antes de a borda ficar azul | Repetir, soltando em cima do **nome** da caixa |
| A linha do triângulo deu uma volta estranha | O draw.io escolhe o caminho sozinho | Mover a caixa um pouco para o lado |
| **Delete** apagou a caixa inteira | A caixa estava escolhida, e não a linha dela | **Ctrl + Z**. Clicar **uma vez a mais** em cima da linha, até a borda azul ficar só nela |
| Os acentos do bloco copiado saíram trocados | O arquivo foi aberto num programa antigo | Abrir de novo com o Bloco de Notas |
| O computador não abre o GitHub | Rede da escola ou bloqueio | Plano B |

---

## 5. Registro depois da aula

- Anote na tabela dos Critérios, seção 9: quais itens V1 a V8 ficaram "sim" em cada dupla e se o diagrama ficou para a Aula 9.
- Leia a folha de ontem e a de hoje da mesma pessoa. Quem marcou "ainda não" duas vezes na mesma frase merece uma conversa em separado.
- Conte os vermelhos das frases 1 a 3: a Aula 9 começa pela frase com mais vermelhos.
- Anote quantos escreveram o `Arqueiro` sozinhos.
- Anote os tempos reais das Partes A e C da AT05: são os que mais podem variar.
- Guarde as placas: elas servem para a Aula 9, quando entra a frase "sabe fazer".
