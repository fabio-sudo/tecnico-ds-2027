# LOG-A015 — Versionamento em nuvem: publicando no GitHub

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 24/12/2026 · **Validação:** aprovada pelo docente responsável em 24/12/2026 ("Aprovo as quatro"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
>
> **Base:**
>
> - Plano de ensino de LOG v0.2, aprovado em 15/12/2026.
> - LOG-SA3, aprovada em 15/12/2026.
> - Aulas 1 a 14 aprovadas (de 17/12 a 24/12/2026).
>
> **Formato:** o mesmo molde das aulas anteriores, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula começa por uma pergunta: "se este computador quebrar hoje, onde está o projeto?";
> - a nuvem aparece primeiro como o **save do jogo**, no papel, e só depois no Terminal;
> - o README aparece primeiro num **jogo de cartas**, a caça ao README;
> - o caminho inteiro é feito duas vezes: com o docente, no **placar de vôlei**, e sozinho, no Monitor de Turno;
> - as telas do GitHub são reais, de um repositório privado de teste.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A015 |
| Número da aula | 15 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 17/05/2027 (segunda-feira) no cronograma mestre (ENC-0072). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 56,25 h de 75 h (75 %) |
| Tema | Versionamento em nuvem: publicando no GitHub |
| Situação de aprendizagem | LOG-SA3 — Monitor de turno: histórico de leituras das prensas. **Aula 7 de 8 da SA** (Aulas 9 a 16): primeira parte da **Etapa 4**, que termina na Aula 16 (LOG-SA3, seções 10 e 13). |
| Pré-requisitos | Aula 14: a opção 4 completa, os métodos e o `TryParse`. Aulas 5, 9 e 10: `git init`, `.gitignore`, `git config`, `git add` e `git commit`. **Uma conta no GitHub, criada pelo próprio aluno, com o e-mail confirmado** (LOG-SA3, recursos). |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | GitHub, no navegador; Git para Windows, com o Git Credential Manager, e Terminal do Windows (PowerShell); Visual Studio 2026 Community com o .NET 10; as cartas da caça ao README, um jogo para cada dupla; os quadros dos grupos; caderno impresso; a folha do portfólio da SA3. **Precisa de internet**, com acesso a `github.com`. A confirmação com a TI está pendente (PEN-05), e a das contas dos alunos também (PEN-10). Há um plano para a aula sem internet no Guia do Docente, seção 4. |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **explicar** a diferença entre o repositório local e o remoto, e entre `git commit` e `git push`;
- **criar** um repositório privado no GitHub, **ligar** ao projeto e **enviar** o histórico;
- **escrever** um README que diz o que o programa faz, como executar, o que digitar, o que aparece e quem fez;
- **escrever** um método que pergunta de novo até receber um valor válido;
- **reconhecer** o que não pode ir para a nuvem e **dar crédito** ao código de outra pessoa;
- **entregar** a primeira parte da Etapa 4: o Monitor de Turno no GitHub, com README e o histórico das quatro etapas.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB14 | Criar repositórios Git locais e remotos para controle de versionamento | PC p. 30 | É a primeira aula com o repositório **remoto**: criar, ligar, enviar, conferir, convidar e clonar. A AT03 faz o caminho com o docente, e a AT05, sozinho |
| LOG-CB11 | Aplicar técnicas de código limpo (*clean code*) | PC p. 30 | Dois métodos novos, que perguntam até valer, e duas constantes no lugar do 8 e do 150 |

São as duas capacidades da linha LOG-A015 do plano de ensino aprovado. São retomadas, sem conteúdo novo:

- LOG-CB03 e LOG-CB08 (PC p. 29): o `while` que recusa e o `if`;
- LOG-CB12 — Manipular os diferentes tipos de dados na elaboração de programas (PC p. 30): texto que vira ou não vira número;
- LOG-CB13 (PC p. 30): abrir e editar o README no Visual Studio.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 7 | Versionamento em nuvem | PC p. 30 | Desenvolvido: repositório remoto, envio, cópia e visibilidade |
| 7.1 | Serviços | PC p. 30 | Introdução: o que é um serviço de repositórios. Bitbucket e Azure Repos são só citados; a comparação é da Aula 17 |
| 7.1.1 | Github | PC p. 30 | Desenvolvido: criar repositório, README, histórico no site, colaborador |

Retomado: 3.8 Técnicas de código limpo (*clean code*) (PC p. 30).

**Fora do recorte de hoje:** branches além da principal, *pull request* e conflito (Aulas 18 e 19); `git pull` e `git fetch`; chaves SSH; publicar site ou aplicação (GitHub Pages); escolher licença.

### Capacidades socioemocionais

**LOG-CS04 — Demonstrar autonomia** (PC p. 30), capacidade socioemocional da SA3.

- Critério gradual LOG-SA3-CR06: "Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis)."
- **Hoje: sétima observação, sem nível.** O aluno repete sozinho, na AT05, o caminho que fez com o docente na AT03. O nível é registrado na Aula 16.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Cidadania e Ética | "Pode ir para a nuvem?" (AT04, Parte D): senha, dado pessoal, foto sem autorização e trabalho de outra pessoa. O crédito a quem fez (E7; Material Teórico, seções 13 e 14) |
| Leitura e Comunicação | Ler um README e achar o que falta; escrever para alguém que nunca viu o projeto; testar o texto com um colega |
| Raciocínio Lógico e Análise de Dados | Acompanhar, momento a momento, o que está no computador e o que está na nuvem (AT01) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| O site do GitHub e as respostas do Git estão em inglês | Quem não lê inglês | A tabela com a tradução dos botões está no Material Teórico, seção 5, e a das mensagens, no Guia do Git, seção 28. Deixar a página impressa ao lado |
| Digitar endereço e comando sem errar | Dislexia, coordenação motora | Copiar o endereço com o botão da página e colar no Terminal; usar o link que já preenche o formulário |
| AT02: ler as cartas em 3 minutos | Ritmo de leitura | Um lê em voz alta e o outro escreve; ampliar as cartas; responder a três das cinco perguntas |
| AT05, Parte C: escrever o README | Dificuldade com a escrita | Usar as frases começadas da AT07; ditar para um colega; o corretor do navegador ajuda na ortografia |
| Letra pequena no projetor e no site | Baixa visão | Entregar o PDF dos slides antes; aumentar o zoom da página (Ctrl + sinal de mais) |
| A conta no GitHub | O aluno não tem e-mail ou não pode criar a conta | Combinar antes com a coordenação (PEN-10). Enquanto isso, o aluno usa a pasta que faz o papel da nuvem (Guia do Docente, seção 4) |
| AT05: 65 minutos de trabalho individual | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo; combinar a Parte F para o início da Aula 16 |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Não perder o projeto quando o computador quebra é **segurança**. Não parar com uma letra é **robustez**.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - Hoje entram, juntos, a **documentação de sistemas** (o README), o **versionamento**, o **repositório** e a **rastreabilidade** (o histórico no site).
- **Objetivo da UC** (PC p. 29): "desenvolver algoritmos, por meio de lógica de programação e versionamento, para resolução de problemas".
- **Na indústria:** cópia de segurança, rastreabilidade, documentação e portfólio (Material Teórico, seção 17).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 29-30 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Projeto: etapas, entregas e prazos espaçados, acompanhamento | MSEP p. 118 |
| Exposição dialogada, atividade prática, trabalho em grupo | MSEP p. 121 |
| Gameficação: a caça ao README (AT02) | MSEP p. 123 |
| Funções da avaliação (formativa) | MSEP p. 125 |
| Instrumentos: ficha de observação, portfólio, autoavaliação | MSEP p. 127, 128 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157-158 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E4 e E5.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+15 | 15 | Devolutiva do semáforo e da Etapa 3 (5); "se este computador quebrar hoje?" (3); o quadro da SA3 (4); pasta `LOG\Aula15` (3) | Feedback coletivo; exposição dialogada |
| E2 | T+15 a T+40 | 25 | O save na nuvem; Git e GitHub; commit e push (8); demonstração: um commit sobe (5); AT01, o save do jogo (10); conferência (2) | Exposição dialogada com demonstração; atividade prática |
| E3 | T+40 a T+65 | 25 | O README e as cinco perguntas (5); AT02, a caça ao README (18); o Markdown (2) | Exposição dialogada; **gameficação** (trabalho em grupo) |
| E4 | T+65 a T+105 | 40 | AT03, o placar de vôlei vai para o GitHub (40) | Atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+105 a T+135 | 30 | AT04: a letra que para, o método que pergunta até valer, mais um envio (20); "pode ir para a nuvem?" (10) | Atividade prática guiada; discussão em dupla |
| E6 | T+135 a T+210 | 75 | O que a supervisão quer (3); o README de exemplo (7); AT05, o Monitor de Turno publicado (65) | Projeto; atividade prática individual com mediação (desafio) |
| E7 | T+210 a T+225 | 15 | O código dos outros (4); quadro (4); semáforo (4); próxima aula, a apresentação (3) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 15 + 25 + 25 + 40 + 30 + 75 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- nuvem, README, envio e o que não se publica, nos treinos (E2 a E5): 120 min;
- projeto: o Monitor vai para o GitHub (E6): 75 min;
- retomada e fechamento (E1 e E7): 30 min.

### E1 — Se este computador quebrar hoje (T+0 a T+15, 15 min)

- **Docente:**
    - devolve as folhas do portfólio com a devolutiva da Etapa 3 e retoma a frase do semáforo da Aula 14 com mais vermelhos (5 min);
    - pergunta: "se este computador quebrar hoje, onde está o projeto de vocês?" (3 min);
    - pede que os grupos criem no quadro os cartões da Etapa 4: código limpo, README, publicação e apresentação (4 min);
    - pede a pasta `LOG\Aula15` com os arquivos da aula; confere quem já entrou na conta do GitHub (3 min).
- **Alunos:** leem a devolutiva; respondem à pergunta; atualizam o quadro; copiam os arquivos e entram na conta.
- **Recursos:** slides 1 a 7; semáforo e folhas da Aula 14; quadros da SA3; `Material_do_Docente/PontoDePartida_Aula14`.
- **Resultado esperado:** a turma percebe que projeto e histórico estão num lugar só; todos têm um Monitor que grava o relatório e uma conta que abre.

### E2 — O save na nuvem (T+15 a T+40, 25 min)

- **Docente:**
    - compara o save do console e o da nuvem com o repositório local e o remoto; separa Git de GitHub (8 min);
    - **demonstra**: mostra no site um repositório com 1 commit, faz o `git push` do segundo e atualiza a página (5 min);
    - conduz a **AT01** (10 min: Parte A 5, Parte B 2, Parte C 3) e confere com a turma (2 min).
- **Alunos:** contam os commits de cada lugar, momento a momento, e dizem o que se perde quando o computador quebra.
- **Recursos:** slides 8 a 14; caderno (AT01); o repositório de demonstração do docente (Guia do Docente, seção 2); Material Teórico, seções 2 a 4.
- **Resultado esperado:** a maioria responde que a Lia perdeu o commit "Recorde", porque faltou o `git push`.

### E3 — Jogo: a caça ao README (T+40 a T+65, 25 min)

- **Docente:** mostra a página de um projeto com README e as cinco perguntas de quem chega (5 min); forma as duplas, entrega as cartas e explica as regras (3 min); conduz quatro rodadas de 3 minutos, conferindo os pontos no fim de cada uma (12 min); fecha com as três perguntas (3 min); mostra como os sinais do Markdown viram página (2 min).
- **Alunos:** procuram as respostas nas cartas, dizem o que não está escrito e completam uma carta.
- **Recursos:** slides 15 a 22; `Atividades/Cartas_Caca_ao_README_AT02.pdf`; caderno (AT02); Material Teórico, seções 8 e 9.
- **Resultado esperado:** a maioria das duplas escreve "não está escrito" nas cartas B, C e D, em vez de adivinhar.

### E4 — O placar vai para o GitHub (T+65 a T+105, 40 min)

- **Docente:** conduz a **AT03** fazendo junto, com a tela projetada: criar o repositório (6 min); o repositório no computador (8 min); ligar, enviar e entrar na conta (10 min); ver no site (4 min); o README (12 min).
- **Alunos:** fazem a AT03 passo a passo e conferem cada resposta do Git antes de seguir.
- **Recursos:** slides 23 a 33; `Codigo_Fonte/AT03_PlacarDeVolei`; `Codigo_Fonte/Modelo_README`; Material Teórico, seções 5 a 11; Guia do Git, seções 21 a 24; Guia do Visual Studio, seção 22.
- **Resultado esperado:** o repositório `placar-de-volei` no site, privado, com 2 commits e o README montado.

### Intervalo (15 min, não letivo)

O slide 34 fica na tela.

### E5 — Uma melhoria e mais um envio (T+105 a T+135, 30 min)

- **Docente:** conduz a **AT04**: a letra que para o programa (4 min); o método `LerPontos` (9 min); o commit e o push, escritos pelo aluno (7 min); a conversa "pode ir para a nuvem?" (10 min: 5 em dupla e 5 com a turma).
- **Alunos:** escrevem o método, testam com uma letra, gravam e enviam; decidem o que pode ir para o repositório e dizem por quê.
- **Recursos:** slides 35 a 41; o projeto da AT03; caderno (AT04); Material Teórico, seções 11 a 14.
- **Resultado esperado:** o site mostra 3 commits; a turma conclui que apagar a senha não resolve, porque o histórico guarda.

### E6 — O Monitor de Turno publicado (T+135 a T+210, 75 min)

- **Docente:**
    - mostra o que a supervisão pediu (3 min);
    - apresenta o README do placar e a correspondência com o Monitor (7 min);
    - acompanha a **AT05**: indica a AT07 a quem travar, aceita os convites e confere V1 a V6 (65 min: Parte A 8, Parte B 17, Parte C 15, Parte D 12, Parte E 5, Parte F 8).
- **Alunos:** escrevem `LerQuantidade` e `LerTemperatura`; escrevem o README e testam com um colega; criam o repositório, ligam e enviam; convidam o docente; clonam, executam a cópia e saem da conta; preenchem a folha do portfólio.
- **Recursos:** slides 42 a 52; `Codigo_Fonte/Exemplo_LerNivel`; `Codigo_Fonte/Modelo_README`; Material Teórico, seções 5 a 15; Guia do Git, seções 21 a 28; `Portfolio_SA3`; AT06; AT07.
- **Resultado esperado:** a maioria tem o repositório `monitor-de-turno` no GitHub, com README e pelo menos 8 commits. Quem parar na Parte C já tem tudo gravado no computador e envia no início da Aula 16.

### E7 — Fechamento (T+210 a T+225, 15 min)

- **Docente:**
    - conduz a conversa: "usei um pedaço de código de um site; preciso dizer?" (4 min);
    - pede que os grupos atualizem o quadro (4 min);
    - aplica o semáforo, recolhe as folhas do portfólio e confere se todos saíram da conta (4 min);
    - apresenta a Aula 16: a apresentação de 5 minutos e a rubrica (3 min).
- **Alunos:** respondem à pergunta; movem os cartões; marcam o semáforo.
- **Recursos:** slides 53 a 56; quadros; caderno (semáforo).
- **Resultado esperado:** a turma diz que o crédito é obrigatório; ninguém deixa a conta aberta no computador.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 19 seções curtas:

1. retomada;
2. o save do jogo: repositório local e remoto, Git e GitHub;
3. o commit guarda, o push envia;
4. o caminho de volta: o clone;
5. o repositório no GitHub, com a tradução dos botões;
6. ligar o computador ao GitHub;
7. enviar, e a janela do login;
8. o README e as cinco perguntas;
9. Markdown;
10. onde fica o README;
11. o ciclo de todo dia;
12. um método que pergunta até valer;
13. o que não vai para a nuvem;
14. o código dos outros;
15. sair da conta no computador da escola;
16. erros comuns, com os testes reais;
17. indústria;
18. resumo e palavras novas;
19. verificação.

**Guias das ferramentas (seções novas, acrescentadas sem mudar as anteriores):**

- `../Ferramentas/Guia_Git.md`, seções 21 a 28: a conta e o repositório, ligar e enviar, o ciclo com o push, ver no site, clonar, convidar, sair da conta e as mensagens;
- `../Ferramentas/Guia_Visual_Studio.md`, seção 22: escrever o README.

**Apresentação:** `Apresentacao.pptx`, 56 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem as respostas das atividades nem o código e o README prontos da AT05: isso fica nas anotações e no gabarito.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Navegador com a conta do docente no GitHub; Terminal; Git para Windows. |
| Como criar o projeto | O docente prepara antes um repositório privado, `demonstracao-da-nuvem`, com o `Exemplo_LerNivel`: o primeiro commit enviado e o segundo só no computador (Guia do Docente, seção 2). |
| Passo a passo | Guia do Docente, seção 3, E2 ("Demonstração — Um commit sobe"). |
| Código-fonte completo | `Codigo_Fonte/Exemplo_LerNivel/Program.cs`, no Material Teórico, seção 12. |
| Explicação do código | O método pergunta de novo enquanto o valor não serve. O código não é o assunto da demonstração: o que importa é ver o commit chegar ao site. |
| Resultado esperado | Antes do push, a página mostra 1 commit. Depois, 2. |
| Exemplos de entrada e saída | Abaixo: a sequência de comandos e as respostas reais do mesmo ciclo. |
| Possíveis erros e correção | Envio recusado, endereço errado, falta de commit e outros: Material Teórico, seção 16; Guia do Git, seção 28; Gabarito, seção 8. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

O ciclo da demonstração, com as respostas de um envio real (projeto do Monitor):

```text
> git status
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

nothing to commit, working tree clean
> git push
To https://github.com/SEU-USUARIO/monitor-de-turno.git
   7cc6111..8d97eba  main -> main
> git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

**Validação técnica (24/12/2026):**

- 15 programas foram testados com o .NET SDK 10.0.100: o exemplo, o ponto de partida, as soluções e 10 versões com erro. Os 5 que servem de exemplo e de solução compilam com 0 erros e fazem o previsto. Das 10 versões com erro, 5 não compilam, de propósito.
- O roteiro de Git da AT03, da AT04 e da AT05 foi executado com o Git 2.51.2, com uma pasta no papel da nuvem.
- **O envio para o GitHub foi feito de verdade**, com autorização do docente, num repositório privado de teste: o primeiro push, o commit do README, o segundo push, a imagem no README (AT06), o clone e o endereço errado. As respostas estão em `_fontes/dados/a015_github.json`, com o nome da conta trocado.
- As dez mensagens de erro do Git foram provocadas em testes.
- O comando de sair da conta foi testado com uma conta inventada, sem ligação com o site.

**Não testado:**

- a criação da conta e a confirmação do e-mail;
- a página de autorização no navegador, depois da janela **Connect to GitHub** (a janela foi vista e fotografada; ninguém entrou por ela);
- o convite ao docente: a página foi fotografada, e nenhum convite foi enviado;
- a edição Community do Visual Studio e o painel da **Versão prévia**.

**Pendente (PEN-05):** conferir no laboratório, **antes da aula**, o acesso a `github.com`, a janela do login e a saída da conta. Combinar com a coordenação o uso das contas pessoais dos alunos (PEN-10).

## F. Atividades

`Atividades/Atividades_Aula_015.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação: o save do jogo (papel) | 10 min |
| AT02 | Fixação com gameficação: caça ao README (duplas, com as cartas) | 18 min |
| AT03 | Prática guiada: o placar de vôlei vai para o GitHub (Terminal, site e Visual Studio) | 40 min |
| AT04 | Prática guiada: uma melhoria e mais um envio; o que pode ir para a nuvem | 30 min |
| AT05 | **Desafio profissional da SA3:** o Monitor de Turno publicado, com README | 65 min |
| AT06 | Complementar, para quem terminar a AT05 antes: a tela do programa no README | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com as telas esperadas | 65 min, no lugar do enunciado da AT05 |

Anexos:

- a pasta `Codigo_Fonte/` (o exemplo, o ponto de partida e o modelo do README);
- `Atividades/Cartas_Caca_ao_README_AT02.pdf`, com as 4 cartas em 2 páginas, um jogo por dupla;
- as tabelas da AT01 a AT05, o registro de decisões e a página do semáforo, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_015.md`. A avaliação é **formativa, no portfólio**, como está na linha LOG-A015 do plano de ensino. O resultado final de cada critério da SA3 é registrado na Aula 16.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Repositório remoto com README e commits (LOG-CB14), **LOG-SA3-CR05** | Formativa, **primeira conferência** no portfólio (MSEP p. 128); o registro final é na Aula 16 | Lista V1 a V6 (MSEP p. 129-133), itens V3 e V4 | A página do repositório; o `git log` |
| O histórico completo e a cópia que executa (LOG-CB14) | Formativa | Lista V1 a V6, item V5 | O `git status`; a cópia clonada executando |
| Código limpo (LOG-CB11), preparação do **LOG-SA3-CR04** | Formativa, **sem nível hoje** | Lista V1 a V6, itens V1 e V2 | Os dois métodos; a explicação do aluno |
| O que não se publica | Formativa | Lista V1 a V6, item V6; tabela da AT04, Parte D | O repositório sem dado pessoal; a conta fechada |
| Caça ao README (LOG-CB14) | Formativa, gameficação (MSEP p. 123) | O registro das cartas; o resultado do jogo não vira nota | As respostas e o que falta em cada carta |
| Autonomia (LOG-CS04), LOG-SA3-CR06 | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127) | O caminho repetido sem o docente; o registro de decisões |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página do semáforo no caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 24/12/2026)

1. **Repositórios privados, com o docente convidado.** O nome e o e-mail do aluno vão em cada commit. Tornar público é decisão do aluno (e da família, se for menor), com a orientação da escola.
2. **Cada aluno usa a própria conta**, como está nos recursos da LOG-SA3. O docente não pede nem anota senha.
3. **A conta é criada antes da aula.** Muitas contas novas na mesma rede podem ser recusadas pelo site.
4. **O README é escrito no computador e enviado com um commit**, e nunca criado no site. Assim o aluno não encontra um histórico diferente antes da Aula 18.
5. **HTTPS com a janela do Git, sem chave SSH e sem token.** É o caminho com menos passos no Windows.
6. **O caminho é feito duas vezes:** primeiro num projeto de treino, com nome próprio (`placar-de-volei`), depois no projeto da SA3.
7. **Os comandos aparecem por inteiro na AT03 e são escritos pelo aluno na AT05.**
8. **A opção 1 deixa de parar com letras**, como ficou combinado na Aula 14 (decisão 8). São dois métodos no mesmo molde do exemplo.
9. **A prova final é um clone que executa**, em outra pasta do mesmo computador.
10. **Todos saem da conta no fim da aula** (item V6). A credencial guardada no Windows é um risco no laboratório.
11. **LOG-SA3-CR05 é conferido hoje e registrado na Aula 16**, depois do último commit da Etapa 4.
12. **Nada é publicado como aplicação ou site.** O repositório guarda o código e o texto.
13. **O resultado da AT02 não vira nota nem menção. LOG-CS04 sem nível hoje.**

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (contas, repositório de demonstração, cartas, ponto de partida);
    - o passo a passo de cada atividade, com as telas do GitHub;
    - os erros que vão aparecer e como ajudar sem dar a resposta;
    - o plano para a aula sem internet, os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_015.md` — respostas de todas as atividades, com as saídas reais e as versões com erro testadas.
- `Gabaritos/Codigo/` — as soluções da AT04 e da AT05 (`SA3_MonitorDeTurno_aula15`).
- `Gabaritos/README/` — os dois README de exemplo, o do placar e o do Monitor.
- `PontoDePartida_Aula14` — o Monitor que grava o relatório, para quem chegar sem ele.
- `../Avaliacao/` — critérios e instrumentos da aula (lista V1 a V6, Etapa 4 do portfólio, observação da autonomia, registro).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha LOG-A015 do plano de ensino aprovado: LOG-CB14 e LOG-CB11 (PC p. 30); socioemocional LOG-CS04 (PC p. 30); 7, 7.1 e 7.1.1 (PC p. 30). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Projeto (p. 118), estratégias (p. 121), gameficação (p. 123), avaliação (p. 125, 127-133), portfólio (p. 128), plano de aula (p. 143), mediação (p. 152), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 30). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: contas que não abrem e internet lenta na E4, com a turma inteira no site. O README e os commits não dependem da internet: quem ficar sem acesso segue e envia depois. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 2 exemplos resolvidos, 8 seções novas no Guia do Git e 1 no do Visual Studio. |
| Existem exemplos práticos? | Sim: o save do jogo, o placar de vôlei e o nível do jogo. Os programas foram executados. |
| Existem atividades contextualizadas? | Sim: jogo de cartas, placar de vôlei e o Monitor de Turno da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 24/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a primeira conferência do LOG-SA3-CR05, com a lista V1 a V6; a preparação do CR04; a observação do CR06. |
| Existem instrumentos de avaliação? | Sim: lista de verificação, folha do portfólio, registro do jogo, ficha de observação, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 24/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: a ideia vem no papel antes do Terminal; o caminho é feito com o docente antes de ser repetido; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: o repositório local das Aulas 5 e 9; o `while` que recusa da Aula 9; o `TryParse`, os métodos e as constantes da Aula 14; o histórico das três etapas. |
| Está registrada no cronograma? | Sim, LOG-A015 no cronograma mestre (ENC-0072, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 24/12/2026 | Primeira versão completa, enviada para validação. Feita no molde das aulas anteriores, por orientação do docente. |
| v0.1 | 24/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo as quatro", para as Aulas 12 a 15), com as decisões da seção G. |
