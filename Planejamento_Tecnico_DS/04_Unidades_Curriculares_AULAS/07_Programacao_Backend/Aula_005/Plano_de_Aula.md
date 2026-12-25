# BE-A005 — Diagrama de classes no draw.io

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 25/12/2026 · **Validação:** aprovada pelo docente responsável em 25/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA1, aprovada em 24/12/2026.
> - BE-A001 a BE-A004 v0.1, aprovadas em 25/12/2026.
> - Aulas 1 a 17 de Lógica (LOG), aprovadas. O draw.io vem da Aula 1 e o GitHub, da Aula 15.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula começa por uma história: alguém novo na equipe precisa abrir cinco arquivos para responder a uma pergunta simples;
> - o diagrama é montado primeiro com **tiras de papel**, e só depois no draw.io;
> - treino com **festival de música, gol de campeonato, missões de videogame e a fase do chefe**; depois, a oficina;
> - um conceito por vez: a caixa, os sinais, a lista e, por último, a seta;
> - **nenhuma linha de C\# nova**: o código é o da Aula 4, e a novidade é o desenho.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A005 |
| Número da aula | 5 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 03/06/2027 (quinta-feira) no cronograma mestre (ENC-0084). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). No mesmo cronograma, a Aula 6 é **no dia seguinte**, 04/06/2027. |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 18,75 h das 195 h presenciais da UC |
| Tema | Diagrama de classes no draw.io |
| Situação de aprendizagem | BE-SA1 — Da planilha ao objeto: o cadastro da oficina. **Aula 5 de 6 da SA**: Etapa 4, "Desenhar e conferir o diagrama de classes" (BE-SA1, seção 13). |
| Pré-requisitos | Back-End, Aulas 1 a 4: classe, construtor, métodos, `{ get; private set; }`, `const`, lista fechada, uma ficha dentro da outra. Lógica: draw.io (Aula 1) e GitHub (Aula 15). BE-NP1a: o desenho das duas classes. |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51) |
| Ferramentas | draw.io, no navegador; Visual Studio 2026 Community com o .NET 10, para ler o código; Git para Windows e Terminal do Windows (PowerShell); GitHub; as peças da dinâmica, um conjunto para cada quatro alunos; caderno impresso. **O draw.io no navegador usa internet da E4 à E7.** Plano B: o draw.io para computador, instalado antes pela TI. A confirmação dos softwares e do acesso com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **ler** um diagrama de classes e dizer o que cada classe guarda, o que sabe fazer e quem guarda quem;
- **traduzir** uma linha do código para uma linha do diagrama, com o sinal, o nome, o tipo e os parênteses;
- **desenhar** no draw.io as classes, as listas e a seta do próprio cadastro;
- **conferir** um diagrama com o código, linha por linha, e apontar o que está diferente;
- **guardar** o diagrama no projeto, com o arquivo editável, a imagem e o commit.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT02 | Elaborar diagramas de classe | PC p. 48 | O diagrama montado em papel (AT02), no treino (AT03), corrigido (AT04) e feito para a oficina (AT05) |
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | PC p. 48 | Reconhecer no código os dados, os métodos, a visibilidade e a ligação entre as classes |

São as capacidades da linha BE-A005 do plano de ensino aprovado.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 5 e 5.1 | Diagrama de classes | PC p. 50 | Desenvolvido: a caixa com três partes, os sinais, a lista e a seta |
| 4.8 | Relacionamentos de objetos | PC p. 50 | Introduzido: a **associação**, com o lado da seta e a leitura dos números `0..*` e `1` |

**Fora do recorte de hoje:** a composição e a agregação (4.8.2 e 4.8.3, na Aula 7); a herança (4.8.1, na Aula 8); escolher outros números para as pontas da seta; o diagrama gerado pelo Visual Studio; código novo.

### Capacidades socioemocionais

O plano de ensino aprovado não traz capacidade socioemocional na linha BE-A005. O pensamento analítico (BE-CS02), da SA1, continua sendo observado ao longo da SA; hoje não há instrumento próprio.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Saúde e Segurança do Trabalho | A conversa "Mapa velho, caminho errado" (E8): o desenho do painel elétrico que não foi atualizado |
| Leitura e Comunicação | Ler o código em voz alta para o grupo (AT02); apontar um erro do colega sem corrigir por ele (AT05, Parte C) |
| Raciocínio Lógico e Análise de Dados | Comparar dois documentos item por item e achar o que falta (AT04) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: recortar e mover tiras pequenas | Coordenação motora ou baixa visão | Levar as tiras já recortadas, impressas em A3 |
| AT02: ler o código em voz alta | Fala, audição ou timidez | O aluno confere as tiras ou cuida das intrusas |
| AT01: corrida entre duas pessoas | Ansiedade | Tirar o relógio: a dupla só compara onde estava cada resposta |
| AT03 a AT05: dois cliques e arrastar com o mouse | Coordenação motora | O ritmo do teclado (Enter, Ctrl + Enter, F2) dispensa o mouse nas linhas; o colega ou o docente prende a seta |
| Classes em azul e listas em laranja | Daltonismo | A palavra «enumeration» já diferencia; nada depende só da cor |
| Letra pequena no draw.io | Baixa visão | **Ctrl** e a roda do mouse aumentam o desenho; entregar o PDF dos slides antes |
| Olhar duas janelas ao mesmo tempo | Atenção ou memória de trabalho | Entregar impresso o código da classe que está sendo desenhada |
| AT05: 72 minutos de trabalho individual | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo, com as caixas quase prontas |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. O draw.io é uma ferramenta visual: para um aluno cego, combine antes com a equipe pedagógica outra forma de registrar o diagrama. A aula não tem atividade com risco físico. A AT02 usa tesoura.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - O diagrama segue uma linguagem padronizada, a UML, que outras equipes entendem.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - **Documentação de sistemas:** o diagrama. **Versionamento e repositório:** o desenho guardado no commit, junto com o código.
- **Na indústria:** quem chega a um projeto começa pela documentação (Material Teórico, seção 16).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 48-51 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Situação-problema e estratégia desafiadora | MSEP p. 116 e 137 |
| Dinâmica de grupo, demonstração, exposição dialogada, atividade prática | MSEP p. 121 |
| Funções da avaliação (diagnóstica e formativa) | MSEP p. 125 |
| Instrumentos: ficha de observação e autoavaliação | MSEP p. 127 e 129 |
| Critérios dicotômicos | MSEP p. 129-133 |
| Diagnóstico e mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E4 e E5.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+15 | 15 | O caminho de hoje e a frase do semáforo (2); cinco arquivos para uma pergunta (5); pasta `BE\Aula05` e o ajuste da Aula 4 (8) | Exposição dialogada |
| E2 | T+15 a T+30 | 15 | AT01, no código ou na página? (15) | Atividade prática; avaliação diagnóstica |
| E3 | T+30 a T+58 | 28 | AT02, monte o diagrama (17); as três partes e os sinais (5); o desenho da BE-NP1a (6) | **Dinâmica de grupo**; exposição dialogada |
| E4 | T+58 a T+100 | 42 | Do código para a caixa, o que fica de fora e a lista (10); AT03, Partes A e B (32) | **Demonstração**; atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+100 a T+120 | 20 | A seta e os números (5); AT03, Parte C (15) | Exposição dialogada; atividade prática guiada |
| E6 | T+120 a T+138 | 18 | AT04, ache os seis erros (18) | Atividade prática; **revisão em pares** |
| E7 | T+138 a T+210 | 72 | AT05, o diagrama da oficina (72) | **Situação-problema**; atividade prática individual com mediação (desafio); revisão em pares |
| E8 | T+210 a T+225 | 15 | Mapa velho, caminho errado (4); resumo (3); semáforo (4); próxima aula, a entrega (4) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 15 + 15 + 28 + 42 + 20 + 18 + 72 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- leitura e montagem em papel (E2 e E3): 43 min;
- treino no draw.io e revisão (E4 a E6): 80 min;
- desafio: o diagrama da oficina (E7): 72 min;
- abertura e fechamento (E1 e E8): 30 min.

### E1 — Cinco arquivos para uma pergunta (T+0 a T+15, 15 min)

- **Docente:**
    - mostra o caminho do dia e retoma a frase do semáforo da Aula 4 com mais vermelhos (2 min);
    - conta a chegada da pessoa nova e mostra os cinco arquivos ao lado de uma página só (5 min);
    - pede a pasta `BE\Aula05` e o projeto da oficina executando; acompanha o ajuste individual da Aula 4 e entrega o ponto de partida a quem precisa (8 min).
- **Alunos:** dizem em que arquivo procurariam cada resposta; abrem o próprio projeto e fazem o ajuste pedido.
- **Recursos:** slides 1 a 5; `Codigo_Fonte`; `Material_do_Docente/PontoDePartida_Aula4`.
- **Resultado esperado:** todos têm o cadastro da Aula 4 executando e sabem que hoje o código não muda.

### E2 — No código ou na página? (T+15 a T+30, 15 min)

- **Docente:** forma as duplas, dá a largada da **AT01** (corrida 6 min), confere com a turma (5 min) e conduz a conversa sobre o que cada um conta (4 min).
- **Alunos:** uma pessoa procura no Visual Studio; a outra, no diagrama impresso; as duas comparam respostas e tempos.
- **Recursos:** slides 6 a 9; caderno (AT01); `Codigo_Fonte/AT01_Festival`; Critérios, seção 2; Material Teórico, seções 1, 2 e 6.
- **Resultado esperado:** a turma lê um diagrama antes de aprender as regras e conclui que ele conta o que existe, e o código conta como funciona.

### E3 — Monte o diagrama (T+30 a T+58, 28 min)

- **Docente:** forma os grupos, distribui as peças e acompanha as mesas (12 min); confere no projetor (5 min); dá nome às três partes e aos sinais (5 min); passa pelos desenhos da BE-NP1a (6 min).
- **Alunos:** leem o código em voz alta, procuram a tira, colocam e conferem; explicam as quatro intrusas; transformam uma classe da BE-NP1a em caixa de diagrama.
- **Recursos:** slides 10 a 15; `Atividades/Pecas_Monte_o_Diagrama_AT02.pdf`; tesoura; caderno (AT02); Material Teórico, seções 3, 4, 8 e 9.
- **Resultado esperado:** o diagrama `Gol` e `Jogador` montado, com as intrusas de fora e a seta saindo do `Gol`.

### E4 — A caixa no draw.io (T+58 a T+100, 42 min)

- **Docente:** mostra a tradução do código para a caixa (4 min), o que fica de fora (3 min) e a lista (3 min); **demonstra** no draw.io cada passo da **AT03** e espera a turma fazer (Parte A 12 min, Parte B 20 min).
- **Alunos:** preenchem a classe `Personagem` junto com o docente; traduzem a `Missao` no papel e desenham sozinhos; preenchem a lista.
- **Recursos:** slides 16 a 26; draw.io; `Atividades/drawio/AT03_QuadroDeMissoes.drawio`; `Codigo_Fonte/AT03_QuadroDeMissoes`; Material Teórico, seções 5, 6, 7 e 11.
- **Resultado esperado:** as três caixas prontas e salvas. A turma pegou o ritmo: digita, Enter, Ctrl + Enter, F2.

### Intervalo (15 min, não letivo)

O slide 27 fica na tela.

### E5 — A seta (T+100 a T+120, 20 min)

- **Docente:** pergunta quem guarda quem e mostra a seta e os números (5 min); conduz a **Parte C** da AT03 (15 min: prender 6, testar e ler 4, salvar e exportar 5).
- **Alunos:** acham no código a linha que decide o lado; prendem a ponta e o começo; arrastam a caixa para testar; exportam o PNG.
- **Recursos:** slides 28 a 32; draw.io; Material Teórico, seções 8, 9, 12 e 13; Guia do draw.io, seções 7 e 9.
- **Resultado esperado:** o diagrama do quadro de missões pronto, com a seta presa e a imagem na pasta `BE\Aula05`.

### E6 — Ache os seis erros (T+120 a T+138, 18 min)

- **Docente:** apresenta a **AT04** e a regra da conferência: um lê o código, o outro aponta o desenho; acompanha as duplas (achar 10 min, corrigir 4) e fecha com a turma (4 min).
- **Alunos:** conferem item por item, preenchem a tabela e corrigem no draw.io.
- **Recursos:** slides 33 a 35; `Atividades/drawio/AT04_FaseDoChefe_para_conferir.drawio`; `Codigo_Fonte/AT04_FaseDoChefe`; Material Teórico, seção 15.
- **Resultado esperado:** os seis erros achados, um em cada item, e a conferência começando **pelo código**.

### E7 — O diagrama da oficina (T+138 a T+210, 72 min)

- **Docente:**
    - apresenta o pedido da oficina (dentro da Parte A);
    - acompanha a **AT05**, indica a AT07 a quem travar, confere D1 a D7 e dá a devolutiva da BE-NP1a (72 min: Parte A 20, Parte B 24, Parte C 16, Parte D 12).
- **Alunos:** contam os dados e os métodos; desenham a `Maquina`, a `OrdemDeServico` e as listas; prendem a seta; conferem o diagrama de um colega; corrigem; exportam, gravam o commit e enviam.
- **Recursos:** slides 36 a 44; o projeto `BE\SA1_CadastroDaOficina` do aluno; `Atividades/drawio/AT05_Oficina.drawio`; Material Teórico, seções 4 a 15; Guia do draw.io, seções 7 a 9; Guia do Git, seção 23; AT06; AT07.
- **Resultado esperado:** a maioria com D1 a D7 "sim". Quem parar na Parte B tem as classes desenhadas e prende a seta no começo da Aula 6.

### E8 — Fechamento (T+210 a T+225, 15 min)

- **Docente:** conduz a conversa sobre o desenho desatualizado (4 min); faz o resumo com a turma completando (3 min); aplica o semáforo e recolhe (4 min); apresenta a Aula 6, a entrega da SA1 (4 min).
- **Alunos:** dizem o que fazer quando o código muda; completam o resumo; marcam o semáforo; anotam o que trazer.
- **Recursos:** slides 45 a 48; caderno (semáforo); Material Teórico, seções 14, 16 e 17.
- **Resultado esperado:** a turma diz que o diagrama muda no mesmo dia que o código. Todos anotaram o que levar para a entrega.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 18 seções curtas:

1. onde paramos: cinco arquivos para uma pergunta;
2. a página se chama diagrama de classes;
3. a caixa tem três partes;
4. os sinais + e -;
5. do código para a caixa;
6. o que fica de fora;
7. a lista fechada no diagrama;
8. a seta: quem guarda quem;
9. os números da seta;
10. exemplo resolvido: o festival;
11. no draw.io: preencher uma caixa;
12. no draw.io: prender a seta;
13. guardar o diagrama junto com o código;
14. o diagrama e o código andam juntos;
15. erros comuns;
16. indústria;
17. resumo e palavras novas;
18. verificação, com a biblioteca.

As telas do draw.io são capturas reais de 25/12/2026.

**Apresentação:** `Apresentacao.pptx`, 48 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem as respostas das atividades nem o diagrama pronto da oficina: isso fica nas anotações e no gabarito.

**Guias das ferramentas:** os mesmos de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança. O passo a passo novo, preencher a caixa e prender a seta, está nas seções 11 e 12 do Material Teórico.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | draw.io, no navegador, e o Visual Studio 2026 com o .NET 10, para o código ficar ao lado. |
| Como criar o projeto | O projeto `Codigo_Fonte/AT03_QuadroDeMissoes` e o arquivo `Atividades/drawio/AT03_QuadroDeMissoes.drawio` já vêm prontos. No draw.io: **Arquivo > Abrir de > Dispositivo...**. |
| Passo a passo | Tutorial do docente, seção 3, E4 e E5. O docente faz um passo, a turma repete. |
| Código-fonte completo | `Codigo_Fonte/AT03_QuadroDeMissoes`: a classe `Personagem`, a classe `Missao` e a lista `StatusDaMissao`. |
| Explicação do código | A missão guarda um nome, a ficha de quem vai e o status. Ela sabe começar, concluir e descrever o status. Nada mudou desde a Aula 4. |
| Resultado esperado | O diagrama igual a `Material_do_Docente/Gabaritos/drawio/AT03_QuadroDeMissoes_solucao.drawio`. |
| Exemplos de entrada e saída | Entrada: uma linha do código. Saída: uma linha do diagrama, como na tabela abaixo. |
| Possíveis erros e correção | A linha que saiu da caixa, o número da seta fora do lugar, a palavra «enumeration» apagada: Material Teórico, seção 15, e Gabarito, seção 9. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

| Entrada: o código da classe `Personagem` | Saída: a linha do diagrama |
|---|---|
| `public string Nome { get; private set; }` | `+ Nome: string` |
| `public int Nivel { get; private set; }` | `+ Nivel: int` |
| `public Personagem(string nome, int nivel)` | `+ Personagem(nome: string, nivel: int)` |

O programa do quadro de missões, executado, para quem quiser mostrar que o código não mudou:

```text
Resgatar o gato   Lia    Concluída
Abrir o portão    Theo   Disponível
Achar o mapa      Kai    Em andamento
```

**Validação técnica:**

- 18 programas da aula foram testados com o .NET SDK 10.0.100 em 25/12/2026: os projetos das atividades, a solução da AT06, o código da biblioteca e as versões com erro. 10 compilaram e se comportaram como previsto, inclusive os dois que param com a recusa. Os outros 8 não compilam, de propósito.
- Os diagramas dos exemplos e dos gabaritos **nascem do código**: um programa lê as classes e escreve as linhas da caixa (`_fontes/drawio_be_a005.py`). Assim, os dois não divergem.
- Todos os gestos ensinados foram feitos na tela real do draw.io (app.diagrams.net, em português), num navegador controlado por programa: dois cliques, Enter, Ctrl + Enter, F2, Delete, prender a seta, mover e alargar a caixa. O diagrama da AT03 montado assim ficou **igual ao código**, sem nenhuma linha faltando.
- O roteiro de Git da AT05 (a pasta `Diagramas`, o commit e o envio) foi executado com o Git 2.51.2 (`_fontes/codigo_be_a005.py testar`). O envio foi feito para um repositório **no próprio computador**.

**Não testado:**

- as janelas **Salvar como...** e **Exportar...** até o arquivo cair na pasta. Os itens do menu **Arquivo** foram conferidos na tela; o caminho completo é o do Guia do draw.io, seções 7 e 9;
- o draw.io para computador, que é o plano B;
- a edição Community do Visual Studio;
- o envio **deste** projeto ao GitHub, com a conta de um aluno (o mesmo procedimento foi testado no GitHub na Aula 15 de Lógica);
- a impressão e o recorte das peças da AT02.

**Pendente (PEN-05):** conferir no laboratório se o endereço `app.diagrams.net` abre em todos os computadores, **antes da aula**. Se não abrir, pedir à TI a instalação do draw.io para computador.

## F. Atividades

`Atividades/Atividades_Aula_005.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação e retomada: no código ou na página? (Visual Studio e papel) | 15 min |
| AT02 | Em equipe: a dinâmica "Monte o diagrama" (peças de papel) | 23 min |
| AT03 | Prática guiada: o quadro de missões no draw.io | 47 min |
| AT04 | Revisão em duplas: ache os seis erros (draw.io e Visual Studio) | 18 min |
| AT05 | **Desafio profissional da SA1:** o diagrama da oficina (draw.io, Terminal e GitHub) | 72 min |
| AT06 | Complementar, para quem terminar a AT05 antes: do diagrama para o código | 20 min |
| AT07 | Apoio, para alunos com dificuldade: a oficina para completar | 72 min, no lugar do enunciado da AT05 |

A devolutiva da BE-NP1a é dada nesta aula (Critérios, seção 7).

Anexos:

- a pasta `Codigo_Fonte/` (4 projetos das atividades e 1 exemplo);
- a pasta `Atividades/drawio/` (7 arquivos: a folha de peças, o exemplo do festival, os inícios das atividades e o apoio);
- `Atividades/Pecas_Monte_o_Diagrama_AT02.pdf`, 3 páginas: o diagrama vazio, o código e as tiras;
- as tabelas da AT01 à AT05, a lista D1 a D7, o registro de decisões e a página do semáforo, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_005.md`. A avaliação é **formativa**, com a lista de verificação do diagrama, como está na linha BE-A005 do plano de ensino. O resultado de cada critério da SA1 é registrado na Aula 6.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| O que ficou da Aula 4 | Diagnóstica, sem nota (MSEP p. 125 e 152) | Folha da AT01 e observação | As cinco respostas e a frase do fim |
| O diagrama do cadastro (BE-CT02), **primeira verificação** do BE-SA1-CR03 | Formativa | Lista D1 a D7 (MSEP p. 129-133), itens D1 a D5 | O `.drawio` e o `.png` |
| A ligação entre as classes (BE-CT01, conhecimento 4.8) | Formativa | Lista D1 a D7, item D6 | A seta e a explicação do aluno |
| Traduzir do código para o diagrama (BE-CT02) | Formativa | Peças da AT02 e tabela da AT03 | As intrusas explicadas; as sete linhas traduzidas |
| Conferir um diagrama (BE-CT02) | Formativa, em pares | Tabela da AT04 e coluna "Colega" da AT05 | Os seis erros; os apontamentos do colega |
| Versionamento (retomada de Lógica) | Formativa | Lista D1 a D7, item D7 | `git log --oneline`; a pasta `Diagramas` no repositório privado |
| BE-NP1a | Formativa, com devolutiva hoje | Lista N1 a N6 (Critérios da Aula 3, seção 8) | O projeto e o desenho do aluno |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página do semáforo no caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 25/12/2026)

1. **O diagrama parte do código pronto.** A turma já programou as classes; hoje aprende a desenhar o que existe. O caminho contrário, do diagrama para o código, está na AT06, complementar.
2. **Peças prontas no arquivo de início.** O aluno preenche as caixas em vez de montar cada uma do zero. O tempo vai para a tradução, e não para o alinhamento.
3. **`+` e `-` apenas.** Os outros sinais da UML ficam para quando houver o que mostrar.
4. **O `private set` não aparece no diagrama.** O sinal `+` diz que o dado é público para ler. A trava da gravação continua sendo lida no código e testada na tabela de testes.
5. **O tipo depois do nome, também no que o método recebe.** É a forma da UML. Escrever `: void` não é cobrado nem é erro.
6. **A lista fechada não recebe seta.** O tipo do dado já diz qual é a lista, e o desenho fica limpo.
7. **O dado fica na caixa e a seta também é desenhada.** Alguns autores mostram só um dos dois. Aqui o desenho precisa ficar igual ao código, linha por linha, para a conferência ser simples.
8. **Os números da seta já vêm na peça,** `0..*` e `1`. A turma aprende a ler; escolher outros números fica para quando houver uma lista de objetos (Aula 7).
9. **O D6 (a seta) é formativo e não decide o CR03,** porque o texto do critério aprovado não fala de relacionamento.
10. **O arquivo editável e a imagem vão juntos para o repositório,** na pasta `Diagramas`. A imagem aparece no site do GitHub sem abrir o draw.io.
11. **A revisão é feita pelo colega antes do docente.** Está na linha do plano de ensino ("revisão em pares"). O colega aponta e não corrige.
12. **Nenhum critério da SA1 é fechado hoje.**

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (peças, arquivos, teste do draw.io no laboratório);
    - o passo a passo de cada atividade, com as telas;
    - os erros que vão aparecer e como ajudar sem dar a resposta;
    - os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_005.md` — respostas de todas as atividades, com os diagramas prontos e os erros testados.
- `Gabaritos/drawio/` — os diagramas das soluções da AT02 à AT05, para abrir no draw.io.
- `Gabaritos/Codigo/` — a solução da AT06.
- `PontoDePartida_Aula4/SA1_CadastroDaOficina` — o cadastro como ficou na Aula 4, para quem está sem o projeto.
- `../Avaliacao/` — critérios e instrumentos da aula (retomada, lista D1 a D7, devolutiva da BE-NP1a, registro).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A005 do plano de ensino aprovado: BE-CT01 e BE-CT02 (PC p. 48); 4.8, 5 e 5.1 (PC p. 50). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Situação-problema (p. 116), estratégias (p. 121), avaliação (p. 125, 127 e 129-133), estratégia desafiadora (p. 137), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 50). |
| O tempo das atividades é realista? | Em princípio sim. Risco: a Parte B da AT03 (a primeira caixa que o aluno preenche sozinho) e a Parte B da AT05 (a caixa mais comprida e duas listas, 24 min). A AT07 traz as caixas quase prontas. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 6 figuras, 2 diagramas de exemplo e 8 telas reais do draw.io. |
| Existem exemplos práticos? | Sim: festival de música, gol de campeonato, missões de videogame, fase do chefe e biblioteca. |
| Existem atividades contextualizadas? | Sim: os treinos e a oficina da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a primeira verificação do BE-SA1-CR03, com a lista D1 a D7. |
| Existem instrumentos de avaliação? | Sim: folha da retomada com tabela de decisão, lista de verificação do diagrama, revisão em pares, lista da BE-NP1a, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 25/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: papel antes da ferramenta; um gesto por vez no draw.io; nenhum C\# novo; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: desenha o projeto da Aula 4, dá nome à "ficha dentro da ficha" e usa o desenho da BE-NP1a. |
| Está registrada no cronograma? | Sim, BE-A005 no cronograma mestre (ENC-0084, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 25/12/2026 | Primeira versão completa, enviada para validação. Feita no molde das aulas aprovadas, por orientação do docente. |
| v0.1 | 25/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
