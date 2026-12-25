# BE-A007 — Objetos que se juntam: composição, agregação e listas

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 25/12/2026 · **Validação:** aprovada pelo docente responsável em 25/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA2, aprovada em 24/12/2026.
> - BE-A001 a BE-A006 v0.1, aprovadas em 25/12/2026.
> - Aulas de Lógica (LOG), aprovadas: o vetor (Aula 11), o trabalho em dupla no GitHub (Aulas 18 e 19).
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula começa por um problema que o aluno já viveu num jogo: a **mochila cheia**;
> - agregação e composição aparecem primeiro em **nove cartas de papel**, com uma pergunta só: "e se o todo sumir?";
> - treino com **time de futebol, partida e gols**; depois, a oficina;
> - um conceito por vez: a lista que cresce, o objeto que guarda vários, quem faz o `new` e, por último, o losango no diagrama.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A007 |
| Número da aula | 7 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 10/06/2027 (quinta-feira) no cronograma mestre (ENC-0089). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). No mesmo cronograma, a Aula 8 é no **dia seguinte**. |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 26,25 h das 195 h presenciais da UC |
| Tema | Objetos que se juntam: composição, agregação e listas |
| Situação de aprendizagem | BE-SA2 — Uma oficina, muitos equipamentos. **Aula 1 de 6 da SA** (Aula 7 da UC): Etapa 1, "Ligar ordens, serviços, equipes e técnicos" (BE-SA2, seção 13). **Em dupla.** |
| Pré-requisitos | O cadastro entregue na Aula 6, com o diagrama. Back-End, Aulas 1 a 5: construtor, `{ get; private set; }`, recusa com `throw`, pastas e `using`, a caixa e a seta. Lógica: vetor (Aula 11), acumulador (Aulas 9 e 10), repositório com outra pessoa (Aulas 18 e 19). |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; draw.io; Git para Windows e Terminal do Windows (PowerShell); GitHub, no navegador; as cartas e o tabuleiro da AT02, um conjunto para cada quatro alunos; caderno impresso. **A AT05 usa internet** para o convite, a cópia e o envio, e há um plano B. A confirmação dos softwares e do acesso com a TI está pendente (PEN-05), e a das contas do GitHub também (PEN-10). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **criar** uma `List<T>`, pôr itens com `Add`, contar com `Count` e passar por todos com `foreach`;
- **escrever** uma classe que guarda uma lista de outros objetos: o dado, a lista vazia no construtor e o método que adiciona;
- **separar** agregação e composição com a pergunta "e se o todo sumir?";
- **mostrar** no código onde está a diferença: quem faz o `new` da parte;
- **representar** as duas ligações no diagrama de classes, com o losango do lado certo;
- **ligar**, em dupla, a ordem aos seus serviços e a equipe aos seus técnicos, num repositório só.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | PC p. 48 | Objetos que guardam listas de outros objetos: time e jogadores, partida e gols, ordem e serviços, equipe e técnicos |
| BE-CT02 | Elaborar diagramas de classe | PC p. 48 | O losango vazio e o cheio na AT04; o diagrama da oficina, versão 2, na AT05 |

São as capacidades da linha BE-A007 do plano de ensino aprovado.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 4.8 | Relacionamentos de objetos | PC p. 50 | Aprofundado: um objeto que guarda **vários**. A associação veio na Aula 5; a herança (4.8.1) vem na Aula 8 |
| 4.8.2 | Agregação | PC p. 50 | Desenvolvido: o conceito, o código e o losango vazio |
| 4.8.3 | Composição | PC p. 50 | Desenvolvido: o conceito, o código e o losango cheio |

**A lista (`List<T>`)** é a ferramenta que a linha do plano pede para os dois relacionamentos. O diagrama de classes (5.1, PC p. 50), aberto na Aula 5, é retomado.

**Fora do recorte de hoje:** a herança (Aula 8); as consultas na lista, com LINQ (Aula 10); retirar um item (`Remove`) e a posição `[ ]`, que só aparecem se alguém perguntar; `private` na própria lista e `IReadOnlyList`.

### Capacidades socioemocionais

O plano de ensino aprovado não traz capacidade socioemocional na linha BE-A007. A capacidade da SA2 é **BE-CS03 — Demonstrar inteligência emocional** (PC p. 49), e a dupla se forma hoje. Por isso, há uma **primeira observação, sem nível**: o combinado escrito, a troca de teclado e o semáforo da dupla.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Cidadania e Ética | O combinado da dupla e a divisão do teclado (AT05); guardar o **ramal** do técnico, e não o celular pessoal, como na conversa da LGPD da Aula 1 (AT05, Parte C) |
| Raciocínio Lógico e Análise de Dados | Separar as nove cartas com uma pergunta só (AT02); prever antes de executar (AT03, passo 7) |
| Leitura e Comunicação | Defender a posição de uma carta com um motivo (AT02); avisar "enviei" (AT05) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: ler a carta em voz alta e defender uma opinião | Fala, audição ou timidez | A pessoa põe a carta no tabuleiro e aponta o motivo na tabela; o grupo lê para ela |
| AT02: cartas pequenas | Baixa visão | Imprimir as cartas e o tabuleiro em A3 |
| AT02: distinguir os dois lados do tabuleiro | Daltonismo | Os lados têm nome e losango; nada depende só da cor |
| AT04, Parte B: prender a ligação com o mouse | Coordenação motora | Aumentar o zoom do draw.io ou trabalhar com um colega que arrasta enquanto a pessoa diz onde |
| AT05: dois computadores e muitas etapas | Atenção ou memória de trabalho | Deixar a figura do ciclo da dupla impressa ao lado; riscar cada passo feito |
| AT05: trabalhar em dupla | Dificuldade de interação | Combinar a dupla antes, em conversa reservada; papéis escritos; trio com papel de leitura, se for melhor |
| Letra pequena no projetor | Baixa visão | Entregar o PDF dos slides antes |
| AT05: 72 minutos de trabalho | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo; terminar a Parte D até a Aula 8 |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Um telefone guardado num lugar só é **integridade**. A ordem que recusa um serviço depois de concluída é **robustez**.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - **Documentação de sistemas:** o diagrama acompanha o código. **Repositório:** duas pessoas no mesmo projeto.
- **Na indústria:** pedido e itens, nota e produtos, ordem e serviços (Material Teórico, seção 16).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 48-51 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Situação-problema e estratégia desafiadora | MSEP p. 116 e 137 |
| Dinâmica de grupo, exposição dialogada, atividade prática | MSEP p. 121 |
| Funções da avaliação (diagnóstica e formativa) | MSEP p. 125 |
| Instrumentos: ficha de observação e autoavaliação | MSEP p. 127 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Diagnóstico e mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E4 e E5.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+25 | 25 | O caminho de hoje (2); devolutiva da SA1 (8); AT01, Parte A, a mochila cheia (12); o mesmo problema na oficina (3) | Exposição dialogada; atividade prática; avaliação diagnóstica |
| E2 | T+25 a T+45 | 20 | A lista que cresce (3); AT01, Parte B (15); a posição que não existe (2) | Exposição dialogada; atividade prática guiada |
| E3 | T+45 a T+69 | 24 | Formar os grupos (2); AT02, e se o todo sumir? (22) | **Dinâmica de grupo**; exposição dialogada |
| E4 | T+69 a T+99 | 30 | As três peças (3); AT03, o time e o elenco (25); a mesma ficha em duas listas (2) | Exposição dialogada; atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+99 a T+131 | 32 | Quem faz o `new` (2); AT04, Parte A, a partida e os gols (12); o losango (4); AT04, Parte B, no draw.io (14) | Exposição dialogada; atividade prática guiada |
| E6 | T+131 a T+211 | 80 | A SA2 e a oficina que cresceu (3); a dupla e o ciclo (3); do treino para a oficina (2); AT05 (72) | **Situação-problema**; atividade prática em dupla com mediação (desafio) |
| E7 | T+211 a T+225 | 14 | Resumo (3); semáforo da aula e da dupla (5); próxima aula (3); sair da conta (3) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 25 + 20 + 24 + 30 + 32 + 80 + 14 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- devolutiva e retomada (E1): 25 min;
- lista, dinâmica e os dois treinos (E2 a E5): 106 min;
- desafio em dupla (E6): 80 min;
- fechamento (E7): 14 min.

### E1 — A mochila cheia (T+0 a T+25, 25 min)

- **Docente:**
    - mostra o caminho do dia (2 min);
    - devolve a autoavaliação e a devolutiva escrita da SA1, uma folha por aluno, sem comentar resultado em voz alta, e diz como ler (8 min);
    - aplica a **AT01, Parte A** (12 min: papel 7, tela 5), conta as mãos e decide o que retomar;
    - leva o problema para a oficina: "e se chegar mais uma máquina?" (3 min).
- **Alunos:** leem a própria devolutiva e sublinham **um** ajuste; respondem sem executar; tentam pôr a chave na mochila; acham o mesmo problema no cadastro.
- **Recursos:** slides 1 a 7; as devolutivas da Aula 6 (Critérios da Aula 6, registro); caderno (AT01); `Codigo_Fonte/AT01_MochilaCheia`; Material Teórico, seção 1.
- **Resultado esperado:** a turma diz que o vetor não cresce e que aumentar o número só adia o problema. Quem tem recuperação sabe, em particular, o que vai fazer e quando.

### E2 — A lista que cresce (T+25 a T+45, 20 min)

- **Docente:** compara o vetor e a lista e lê o `foreach` em voz alta (3 min); conduz a **AT01, Parte B**, escrevendo junto (15 min); mostra a posição que não existe, na tela do Visual Studio (2 min).
- **Alunos:** fazem as quatro trocas; põem a chave e mais dois itens na mochila.
- **Recursos:** slides 8 a 12; `Codigo_Fonte/AT01_MochilaCheia`; Material Teórico, seções 2 a 4.
- **Resultado esperado:** a tela mostra `Itens: 4`, e o aluno aumenta a mochila mexendo num lugar só.

### E3 — E se o todo sumir? (T+45 a T+69, 24 min)

- **Docente:** forma os grupos (2 min); acompanha as cartas sem dar a resposta (9 min); corrige com a turma, uma carta por vez (8 min); só então dá os nomes: **agregação** e **composição** (5 min).
- **Alunos:** leem a carta, respondem antes do grupo, defendem com um motivo e preenchem a tabela.
- **Recursos:** slides 13 a 17; `Atividades/Cartas_e_Tabuleiro_AT02.pdf`; caderno (AT02); Material Teórico, seção 8.
- **Resultado esperado:** os grupos separam A, C, E e F (somem junto) de B, D, G e H (continuam) e percebem que a I depende da regra. Explicam E e H: o mesmo todo pode ter os dois tipos de ligação.

### E4 — O time e o elenco (T+69 a T+99, 30 min)

- **Docente:** mostra as três peças da classe que guarda vários (3 min); conduz a **AT03** (25 min: peças 10, programa 8, prever e testar 7); no meio dela, depois da previsão, mostra a mesma ficha em duas listas (2 min).
- **Alunos:** escrevem o dado, a lista no construtor e o método; convocam a Bia para os dois times; preveem em quantos a lesão aparece; veem o que acontece sem a peça 2.
- **Recursos:** slides 18 a 25; `Codigo_Fonte/AT03_TimeDaEscola`; Material Teórico, seções 5 a 9 e 15.
- **Resultado esperado:** a Bia aparece machucada nos **dois** times, com uma linha só. A turma diz que o time guarda jogadores que já existiam: agregação.

### Intervalo (15 min, não letivo)

O slide 26 fica na tela.

### E5 — A partida e os gols (T+99 a T+131, 32 min)

- **Docente:** compara os dois `Add` (2 min); acompanha a **AT04, Parte A** (12 min); mostra onde fica o losango e lê as três ligações (4 min); prende a primeira ligação no projetor e acompanha a **Parte B** (14 min).
- **Alunos:** escrevem as peças 1 e 2 sozinhos e a 3 com o `new` dentro; registram três gols; prendem as três ligações no diagrama e leem em voz alta.
- **Recursos:** slides 27 a 34; `Codigo_Fonte/AT04_Campeonato`; `Atividades/drawio/AT04_Campeonato.drawio`; Material Teórico, seções 9 a 13.
- **Resultado esperado:** a tela com `Gols: 3` e o diagrama com o losango cheio na `Partida`, o vazio no `Time` e a seta simples do `Gol` para o `Jogador`.

### E6 — A oficina, em dupla (T+131 a T+211, 80 min)

- **Docente:**
    - abre a SA2 e o que ela pede em seis aulas (3 min); mostra o ciclo da dupla e os papéis (3 min); liga o treino à oficina e faz o combinado do `Add` (2 min);
    - acompanha a **AT05**, indica a AT07 a quem travar e confere V1 a V8 (72 min: preparação 10, Parte A 8, Parte B 22, Parte C 16, Parte D 16).
- **Alunos:** escolhem um dos dois cadastros; convidam e clonam; escrevem o combinado; juntam as cinco máquinas numa lista; criam `Servico`, `Tecnico` e `Equipe`; testam T1 a T4; atualizam o diagrama; gravam e enviam, cada pessoa a sua parte.
- **Recursos:** slides 35 a 49; o repositório da dupla; `Codigo_Fonte/AT05_BlocosParaCopiar.txt`; `Atividades/drawio/AT05_Oficina_v2.drawio`; `Material_do_Docente/PontoDePartida_Aula6`; Material Teórico, seções 5 a 15; Guia do Git, seções 23, 25, 26 e 38; AT06; AT07.
- **Resultado esperado:** a maioria mostra as três tabelas na tela e os commits das duas pessoas. Quem parar na Parte C leva o diagrama para terminar até a Aula 8.

### E7 — Fechamento (T+211 a T+225, 14 min)

- **Docente:** faz o resumo com a turma completando (3 min); aplica o semáforo da aula e da dupla e recolhe (5 min); apresenta a Aula 8 (3 min); lembra de sair da conta do GitHub (3 min).
- **Alunos:** completam o resumo; marcam o semáforo, individualmente; saem da conta no computador da escola.
- **Recursos:** slides 50 a 53; caderno (fechamento); Material Teórico, seção 17; Guia do Git, seção 27.
- **Resultado esperado:** a turma explica o losango cheio e o vazio com uma frase cada. Nenhuma conta fica aberta no laboratório.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 18 seções curtas:

1. onde paramos: a mochila cheia;
2. a lista que cresce;
3. para cada item;
4. a posição que não existe;
5. um objeto que guarda vários;
6. esqueci de criar a lista;
7. a mesma ficha em duas listas;
8. a pergunta que separa: e se o todo sumir?;
9. no código: quem faz o `new`;
10. no diagrama: o losango;
11. exemplo resolvido: o grupo da turma;
12. a porta dos fundos da lista;
13. no draw.io: prender a ligação;
14. duas pessoas, um repositório;
15. erros comuns, com os testes reais;
16. indústria;
17. resumo e palavras novas;
18. verificação.

As saídas do console são as das execuções reais. As duas telas do Visual Studio e as três do draw.io são capturas reais.

**Apresentação:** `Apresentacao.pptx`, 53 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides, **depois da aula**.
- Os slides **não** trazem as respostas das cartas nem o código pronto da AT05: isso fica nas anotações e no gabarito.

**Guias das ferramentas:** os mesmos de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança. O gesto novo, prender a ligação com losango, está na seção 13 do Material Teórico.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10; draw.io. |
| Como criar o projeto | O projeto já vem pronto: `Codigo_Fonte/Exemplo_GrupoDaTurma`. O docente copia a pasta para o computador do projetor e abre (Guia do Visual Studio, seção 10). O diagrama está em `Diagramas`. |
| Passo a passo | Tutorial do docente, seção 3, E5 ("Demonstração — O grupo da turma"). |
| Código-fonte completo | Na pasta do projeto: `Conversas/Grupo.cs`, `Pessoa.cs`, `Mensagem.cs` e `Program.cs`. |
| Explicação do código | O grupo guarda **pessoas**, que já existiam, e **mensagens**, que nascem nele. São duas listas na mesma classe, com ligações diferentes. |
| Resultado esperado | A turma aponta o `new` dentro do `Enviar` e diz por que o `Entrar` não tem um. |
| Exemplos de entrada e saída | O programa não pede nada pelo teclado. A tela está abaixo. |
| Possíveis erros e correção | Apague a linha `Pessoas = new List<Pessoa>();`: o programa para no `Entrar`, com `NullReferenceException`. Os outros erros da aula estão no Material Teórico, seção 15, e no Gabarito, seção 8. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

Os dois métodos que mostram a diferença:

```csharp
public void Entrar(Pessoa pessoa)
{
    Pessoas.Add(pessoa);   // agregação: a pessoa chega pronta
}

public void Enviar(Pessoa autor, string texto)
{
    Mensagens.Add(new Mensagem(autor, texto));   // composição: a mensagem nasce aqui
}
```

Execução real:

```text
Turma de DS: 2 pessoa(s), 2 mensagem(ns)
- Duda: Alguém fez o diagrama?
- Rafa: Fiz, mando já.
Futebol de sábado: 1 pessoa(s), 0 mensagem(ns)
```

**Validação técnica:**

- 42 programas da aula foram testados com o .NET SDK 10.0.100 em 25/12/2026: o exemplo, os pontos de partida, os passos das atividades, as partes da AT05 nos dois cartões da prova (X e Y), os testes T1 a T4, as soluções, os programas do Material Teórico e as versões com erro.
- 33 compilaram e se comportaram como previsto, inclusive os que param com a recusa, de propósito. Os outros 9 não compilam, também de propósito: são as mensagens que o aluno vai ver e o ponto de partida da AT06.
- O roteiro de Git da dupla (cópia, três envios de duas pessoas, `git pull` e o envio recusado sem o `git pull`) foi executado com o Git 2.51.2 (`_fontes/codigo_be_a007.py testar`), com **duas pastas e um repositório no próprio computador**.
- Os três gestos da AT04 (ponta, losango e conferência) foram feitos no draw.io, no navegador, no arquivo do aluno: as três ligações ficaram presas.
- Os diagramas saem do mesmo código que foi testado (`_fontes/drawio_be_a007.py`), e as telas do material foram comparadas, linha por linha, com as execuções (`_fontes/confere_textos_be.py`).
- `NullReferenceException` e `ArgumentOutOfRangeException` foram vistos no Visual Studio, em 25/12/2026.

**Não testado:**

- a edição Community do Visual Studio (as telas são da Enterprise);
- o convite e o aceite, porque faltou uma segunda conta (o mesmo ponto ficou em aberto na Aula 18 de Lógica): **ensaie com um colega na véspera**;
- o envio **deste** projeto ao GitHub com as contas de dois alunos. O `clone`, o `push` e o `pull` com o GitHub de verdade foram testados com uma conta, nas Aulas 18 e 19 de Lógica;
- os tempos com uma turma real;
- a impressão e o recorte das cartas.

**Pendente (PEN-05 e PEN-10):** conferir no laboratório o Visual Studio com o .NET 10, o draw.io, o Git, o acesso ao GitHub e as contas dos alunos, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_007.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação e retomada: a mochila cheia (papel e Visual Studio) | 27 min |
| AT02 | Em equipe: a dinâmica "E se o todo sumir?" (cartas e tabuleiro) | 22 min |
| AT03 | Prática guiada: o time e o elenco (Visual Studio) | 25 min |
| AT04 | Prática guiada: a partida e os gols (Visual Studio e draw.io) | 26 min |
| AT05 | **Desafio profissional da SA2, em dupla:** a ordem com serviços e a equipe com técnicos (Visual Studio, draw.io, Terminal e GitHub) | 72 min |
| AT06 | Complementar, para quem terminar a AT05 antes: as séries para assistir, do diagrama ao código | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com o código para completar | 72 min, no lugar do enunciado da AT05 |

Não há atividade não presencial entregue hoje. A BE-NP1b fica entre as Aulas 9 e 11 (BE-SA2, seção 4).

Anexos:

- a pasta `Codigo_Fonte/` (1 exemplo, 4 pontos de partida e os três blocos para copiar e colar);
- a pasta `Atividades/drawio/` (3 diagramas de partida e as peças de ligação);
- `Atividades/Cartas_e_Tabuleiro_AT02.pdf`, 2 páginas: as nove cartas e o tabuleiro;
- as tabelas da AT01 à AT05, o combinado da dupla e a página de fechamento, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_007.md`. A avaliação é **formativa**, como está na linha BE-A007 do plano de ensino. O resultado de cada critério da SA2 é registrado na Aula 12.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| O que ficou do vetor | Diagnóstica, sem nota (MSEP p. 125 e 152) | Folha da AT01, Parte A, e contagem das mãos | As respostas escritas antes de executar |
| Agregação e composição, o conceito (BE-CT02) | Formativa | Tabela da AT02 | As nove cartas com o porquê |
| As ligações no código (BE-CT01) | Formativa | Lista V1 a V8, itens V1 a V6 (MSEP p. 129-133) | A tela com três tabelas; os testes T1 a T4; o código |
| O diagrama, **primeira verificação** do BE-SA2-CR03 (BE-CT02), sem a herança, que vem na Aula 8 | Formativa | Lista V1 a V8, item V7 | `Diagramas/Diagrama_de_Classes.drawio` e a imagem |
| O trabalho da dupla, **primeira observação** do BE-SA2-CR05 (BE-CS03) | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127), item V8 e semáforo da dupla | O combinado escrito; os commits das duas pessoas |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página de fechamento do caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 25/12/2026)

1. **A lista entra antes dos relacionamentos,** com a mochila de um personagem. O nome `List` só aparece depois que o vetor falha.
2. **`foreach` é ensinado hoje,** porque é o jeito natural de passar por uma lista. O `for` continua valendo.
3. **Uma pergunta só separa agregação e composição:** "e se o todo sumir, a parte continua?". A carta da mochila fica sem resposta certa, para a turma ver que a regra do programa decide.
4. **No código, a diferença é quem faz o `new`.** Na agregação, o objeto chega pronto; na composição, a classe recebe os dados e cria. É um sinal que o aluno enxerga e que o docente confere.
5. **O combinado da turma: o `Add` da lista de uma classe só aparece dentro dela.** O `private set` não protege o conteúdo da lista. Esconder a lista de verdade traria dois conceitos a mais no mesmo dia.
6. **A dupla usa um repositório só: o cadastro de um dos dois,** com o mesmo nome de projeto da SA1. O outro continua na conta do dono. Mudar o nome custaria tempo e não ensina nada novo hoje.
7. **A Pessoa 1 digita as Partes A e B (30 min) e a Pessoa 2, as Partes C e D (32 min),** cada uma no seu computador. Há uma troca só, e ninguém grava ao mesmo tempo: não é aula de conflito.
8. **O dado `Tecnico` da ordem continua um texto,** com o nome que vem da ficha (`carla.Nome`). Guardar a ficha na ordem aberta pediria tratar o "ainda não tem técnico", que é outro assunto.
9. **Os textos que montam a tela são entregues prontos,** em três blocos. O trabalho do dia são as classes, e não o alinhamento das colunas.
10. **O diagrama pode ser terminado até a Aula 8.** As caixas e as ligações já vêm na página; a dupla preenche e prende.
11. **Os serviços, os minutos, os ramais e as equipes são fictícios** e foram criados para esta aula. A BE-SA2 não traz esses valores.
12. **Nenhum critério da SA2 é fechado hoje,** e a inteligência emocional (BE-CS03) fica sem nível.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (cartas, duplas, arquivos, teste no laboratório);
    - o passo a passo de cada atividade;
    - a demonstração e os erros que vão aparecer;
    - o plano B sem internet, os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_007.md` — respostas de todas as atividades, com as saídas reais, os testes T1 a T4 e as versões com erro.
- `Gabaritos/Codigo/` — as soluções da AT01, da AT03, da AT04 e da AT06; em `Turno_X` e `Turno_Y`, a oficina da AT05 para quem veio do cartão X ou do Y, com o diagrama versão 2.
- `Gabaritos/drawio/` — os diagramas prontos da AT04 e da AT05.
- `PontoDePartida_Aula6/SA1_CadastroDaOficina` — o cadastro como ficou na Aula 6 (cartão X), para a dupla que está sem projeto.
- `../Avaliacao/` — critérios e instrumentos da aula.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A007 do plano de ensino aprovado: BE-CT01 e BE-CT02 (PC p. 48); 4.8, 4.8.2 e 4.8.3 (PC p. 50). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Situação-problema (p. 116), estratégias (p. 121), avaliação (p. 125, 127 e 129-133), estratégia desafiadora (p. 137), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 50). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: o convite e a cópia do repositório (10 min) e a Parte B da AT05 (22 min). A AT07 traz o código para completar, e a Parte D pode ser terminada até a Aula 8. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 3 programas de exemplo, 7 figuras, 2 telas do Visual Studio e 3 do draw.io. |
| Existem exemplos práticos? | Sim: mochila de jogo, time, partida, grupo de mensagens, séries e biblioteca. Todos executados. |
| Existem atividades contextualizadas? | Sim: o jogo, o campeonato e a oficina da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a primeira verificação do BE-SA2-CR03 e a primeira observação do CR04 e do CR05, com a lista V1 a V8. |
| Existem instrumentos de avaliação? | Sim: folha da retomada com tabela de decisão, lista de verificação, testes, ficha de observação da dupla, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 25/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: a ideia aparece em papel antes do código; dois treinos com a mesma forma do desafio; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: a máquina do colega, da prova, entra no cadastro; o telefone da Carla ganha um lugar; o diagrama da Aula 5 ganha a versão 2. |
| Está registrada no cronograma? | Sim, BE-A007 no cronograma mestre (ENC-0089, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 25/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 25/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
