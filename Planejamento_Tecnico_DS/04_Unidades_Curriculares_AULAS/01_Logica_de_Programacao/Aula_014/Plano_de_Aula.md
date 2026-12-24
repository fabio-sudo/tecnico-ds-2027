# LOG-A014 — Gerando o relatório e limpando o código — Etapa 3

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 24/12/2026 · **Validação:** aprovada pelo docente responsável em 24/12/2026 ("Aprovo as quatro"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
>
> **Base:**
>
> - Plano de ensino de LOG v0.2, aprovado em 15/12/2026.
> - LOG-SA3, aprovada em 15/12/2026.
> - Aulas 1 a 13 aprovadas (de 17/12 a 24/12/2026).
>
> **Formato:** o mesmo molde das aulas anteriores, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula começa pela pergunta que ficou aberta: "e se a supervisão quiser guardar?";
> - o método aparece primeiro num **jogo de cartas**, a caixa misteriosa, e só depois no código;
> - treino com **súmula de jogo, placar de videogame e corrida**; depois, o relatório das prensas;
> - o código limpo são **três regras**, as mesmas do critério da SA3;
> - a linha com defeito é provocada de propósito: o programa para, e a turma conserta.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A014 |
| Número da aula | 14 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 10/05/2027 (segunda-feira) no cronograma mestre (ENC-0067). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 52,5 h de 75 h (70 %) |
| Tema | Gerando o relatório e limpando o código — Etapa 3 |
| Situação de aprendizagem | LOG-SA3 — Monitor de turno: histórico de leituras das prensas. **Aula 6 de 8 da SA** (Aulas 9 a 16): **entrega da Etapa 3** (LOG-SA3, seções 10 e 13). |
| Pré-requisitos | Aula 13: ler o CSV, cortar em campos, converter com a regra do ponto e perguntar se o arquivo existe. Aula 12: a matriz e o laço dentro do outro. Aula 11: o vetor. |
| Nível de complexidade | Alta (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; Bloco de Notas; Git para Windows e Terminal do Windows (PowerShell); as cartas da caixa misteriosa, um jogo para cada quatro alunos; os quadros dos grupos; caderno impresso; a folha do portfólio da SA3. **Não precisa de internet.** A confirmação dos softwares do laboratório com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **gravar** as linhas de um vetor num arquivo de texto e **localizar** o arquivo gravado;
- **montar** uma linha de texto dentro de um laço;
- **escrever** e **chamar** um método que recebe valores e devolve uma resposta;
- **reconhecer** e **corrigir**, num código, o nome que não diz nada, o número mágico e a conta repetida;
- **perguntar** se um texto vira número antes de converter, e **avisar** a linha com defeito sem parar o programa;
- **calcular** a média só com as leituras que chegaram;
- **entregar** a Etapa 3: o Monitor de Turno que lê o arquivo do coletor e grava o relatório.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB11 | Aplicar técnicas de código limpo (*clean code*) | PC p. 30 | Três regras: o nome diz o que é; número fixo ganha nome; método curto, com uma tarefa só. A AT03 limpa um código sujo, e a AT05 organiza o Monitor |
| LOG-CB09 | Utilizar lógica de programação para a resolução de problemas | PC p. 29 | O problema da linha com defeito: avisar, contar, seguir e não deixar a média mentir. A montagem do relatório no vetor |

São as duas capacidades da linha LOG-A014 do plano de ensino aprovado. São retomadas, sem conteúdo novo:

- LOG-CB10 — Utilizar vetores e matrizes na elaboração do programa (PC p. 30): o relatório é um vetor de textos, montado a partir da matriz;
- LOG-CB12 — Manipular os diferentes tipos de dados na elaboração de programas (PC p. 30): texto que vira ou não vira número;
- LOG-CB03 e LOG-CB08 (PC p. 29): os laços e o `if`;
- LOG-CB13 (PC p. 30): renomear e achar o arquivo gravado no Visual Studio;
- LOG-CB14 (PC p. 30): o sexto commit no repositório da SA3.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 3.8 | Técnicas de código limpo (*clean code*) | PC p. 30 | Desenvolvido: nomes, constante no lugar do número mágico, método curto com uma responsabilidade; revisão do código de um colega |
| 5.1 | Escrita | PC p. 30 | Desenvolvido: gravar as linhas de um vetor num arquivo de texto |
| 5 | Manipulação de arquivos | PC p. 30 | Continuação da Aula 13: a linha com defeito |

**Método não é um item da ementa de LOG.** Ele entra como **meio** para o código limpo, sem aprofundar parâmetros por referência, como está na LOG-SA3 (seção 17).

**Fora do recorte de hoje:** o `try/catch`; acrescentar linhas a um arquivo que já existe (`File.AppendAllLines` é só citado); parâmetros por referência; classes. A palavra `out` é explicada só no uso do `TryParse`: "o número fica guardado na variável depois do `out`".

### Capacidades socioemocionais

**LOG-CS04 — Demonstrar autonomia** (PC p. 30), capacidade socioemocional da SA3.

- Critério gradual LOG-SA3-CR06: "Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis)."
- **Hoje: sexta observação, sem nível.** O aluno usa o exemplo dos passos como modelo do desafio e decide sozinho se aceita a sugestão da revisão em pares.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Cidadania e Ética | A pergunta "tira a linha das ignoradas do relatório?" (AT05 e E7): ignorar um dado não é esconder que ele faltou (Material Teórico, seção 14) |
| Leitura e Comunicação | Dar nome às coisas do programa; escrever um relatório que outra pessoa vai ler; comentar o código de um colega com respeito, com um ponto forte e uma sugestão |
| Raciocínio Lógico e Análise de Dados | Desconfiar de uma média menor que o menor valor; decidir por quanto dividir quando falta um dado |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: falar, ouvir e responder em voz alta | Audição, fala ou timidez | As chamadas são escritas no registro e passadas de mão em mão; a dupla divide as tarefas |
| AT02: ler a carta com pouco tempo | Ritmo de leitura ou cálculo | Começar pelas cartas mais simples (A e C na Dupla 1; F e H na Dupla 2); fazer 4 rodadas de 3 minutos em vez de 6 de 2 |
| AT01 e AT02: papel | Coordenação motora ou baixa visão | Responder no computador; imprimir as cartas maiores, uma por folha |
| O atalho Ctrl + R, Ctrl + R | Coordenação motora | Usar o mouse: clicar com o botão direito no nome e escolher **Renomear** |
| As mensagens das exceções estão em inglês | Quem não lê inglês | A tradução está no Material Teórico, seções 9 e 15 |
| Letra pequena no projetor e no Visual Studio | Baixa visão | Entregar o PDF dos slides antes; aumentar o zoom do editor (Ctrl + roda do mouse) |
| AT05, Parte F: ter o código lido por outra pessoa | Ansiedade, dificuldade de receber crítica | Combinar a dupla antes; a ficha começa por um ponto forte; o dono decide se muda |
| AT05: 65 minutos de trabalho individual | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo; combinar a Parte C ou a D para o início da Aula 15 |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Seguir depois de uma linha com defeito é **robustez**. Dizer no relatório que faltou uma leitura é **integridade**.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - Hoje entram as **boas práticas** e os **padrões de desenvolvimento**, com o código limpo e a revisão em pares.
- **Objetivo da UC** (PC p. 29): "desenvolver algoritmos, por meio de lógica de programação e versionamento, para resolução de problemas".
- **Na indústria:** relatório de turno, dado faltando, revisão de código e manutenção (Material Teórico, seção 16).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 29-30 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Projeto: etapas, entregas e prazos espaçados, acompanhamento | MSEP p. 118 |
| Exposição dialogada, atividade prática, trabalho em grupo | MSEP p. 121 |
| Gameficação: a caixa misteriosa (AT02) | MSEP p. 123 |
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
| E1 | T+0 a T+15 | 15 | Devolutiva do semáforo (5); "e se a supervisão quiser guardar?" (3); o quadro da SA3 (4); pasta `LOG\Aula14` (3) | Feedback coletivo; exposição dialogada |
| E2 | T+15 a T+40 | 25 | Gravar: do vetor para o arquivo (5); AT01, a súmula do jogo (10); demonstração: da tela para o arquivo (10) | Exposição dialogada com demonstração; atividade prática |
| E3 | T+40 a T+65 | 25 | O método: uma tarefa com nome (7); AT02, a caixa misteriosa (18) | Exposição dialogada; **gameficação** (trabalho em grupo) |
| E4 | T+65 a T+105 | 40 | AT03, o placar sujo fica limpo, com as três regras do código limpo (40) | Atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+105 a T+135 | 30 | AT04, a largada queimada: o programa que para, a pergunta, a média que mente (22); demonstração da letra no menu (8) | Atividade prática guiada; demonstração |
| E6 | T+135 a T+210 | 75 | O que a supervisão quer (3); o exemplo do relatório dos passos (7); AT05, o relatório do turno (65) | Projeto; atividade prática individual com mediação (desafio); **revisão em pares** |
| E7 | T+210 a T+225 | 15 | "Tira essa linha do relatório?" (4); quadro (4); semáforo (4); próxima aula (3) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 15 + 25 + 25 + 40 + 30 + 75 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- escrita, método, código limpo e linha com defeito, nos treinos (E2 a E5): 120 min;
- projeto: o Monitor grava o relatório (E6): 75 min;
- retomada e fechamento (E1 e E7): 30 min.

### E1 — E se a supervisão quiser guardar? (T+0 a T+15, 15 min)

- **Docente:**
    - retoma a frase do semáforo da Aula 13 com mais vermelhos (5 min);
    - mostra a tabela da Aula 13, fecha o programa e pergunta: "e agora, onde está a tabela?" (3 min);
    - pede que os grupos atualizem o quadro: o que falta para entregar a Etapa 3? (4 min);
    - pede a pasta `LOG\Aula14` com os arquivos da aula; quem não terminou a Aula 13 recebe o ponto de partida (3 min).
- **Alunos:** respondem à pergunta; atualizam o quadro; criam a pasta, copiam os arquivos e conferem se a opção 4 do próprio Monitor lê o arquivo.
- **Recursos:** slides 1 a 7; semáforo recolhido na Aula 13; quadros da SA3; `Material_do_Docente/PontoDePartida_Aula13`.
- **Resultado esperado:** a turma percebe que a tela some e que falta gravar; todos têm um Monitor que lê o arquivo.

### E2 — Do vetor para o arquivo (T+15 a T+40, 25 min)

- **Docente:**
    - apresenta o `File.WriteAllLines`: cada lugar do vetor vira uma linha, e a gravação é por cima (3 min);
    - apresenta o texto que cresce, com a comparação com o acumulador de número (2 min);
    - conduz a **AT01**, a súmula do jogo (10 min: Parte A 4, Parte B 3, Parte C 3);
    - **demonstra** no Visual Studio, com o `Demonstracao_Sumula`: troca o que ia para a tela pelo vetor, mostra, grava e acha o arquivo (10 min).
- **Alunos:** escrevem no papel o arquivo que o programa vai gravar; acompanham o laço numa tabela; dizem o que acontece ao gravar duas vezes.
- **Recursos:** slides 8 a 16; caderno (AT01); `Material_do_Docente/Demonstracao_Sumula`; Material Teórico, seções 2 a 4; Guia do Visual Studio, seção 20.
- **Resultado esperado:** a maioria responde que nada aparece na tela na Parte A e que o arquivo da Parte C tem 2 linhas, com `Azul 2`.

### E3 — Jogo: a caixa misteriosa (T+40 a T+65, 25 min)

- **Docente:** mostra a mesma conta escrita três vezes e apresenta o método: nome, o que recebe, o que devolve (7 min); forma os grupos de quatro, entrega as cartas, explica as regras e faz o treino (3 min); marca as 6 rodadas de 2 minutos (12 min); fecha com as três perguntas (3 min).
- **Alunos:** fazem chamadas em voz alta, descobrem a regra da caixa e propõem um nome com verbo.
- **Recursos:** slides 17 a 23; `Atividades/Cartas_Caixa_Misteriosa_AT02.pdf`; caderno (AT02); Material Teórico, seções 5 e 6.
- **Resultado esperado:** a maioria das duplas registra pelo menos duas caixas com a regra certa e um nome que começa com verbo.

### E4 — O placar sujo fica limpo (T+65 a T+105, 40 min)

- **Docente:** apresenta as três regras do código limpo e conduz a **AT03** fazendo junto: ler o código sujo (5 min, com as regras); os nomes (7 min); a constante (5 min); o método que devolve (13 min); o método `void`, o arquivo e a mudança da regra (10 min).
- **Alunos:** fazem a AT03 passo a passo. Depois de **cada** mudança, executam e conferem se a tela continua igual.
- **Recursos:** slides 24 a 32; `Codigo_Fonte/AT03_PlacarDaFinal`; Guia do Visual Studio, seções 20 e 21; Material Teórico, seções 2 e 4 a 8.
- **Resultado esperado:** o mesmo placar do começo (950, 1150 e 1100), com uma conta só; o `placar.txt` com 4 linhas; a regra trocada para 900 num lugar só.

### Intervalo (15 min, não letivo)

O slide 33 fica na tela.

### E5 — A largada queimada (T+105 a T+135, 30 min)

- **Docente:** conduz a **AT04**: o programa que para (5 min); a pergunta antes de converter (9 min); a média que mente (8 min); a **demonstração** da letra no menu, com a tabela da Parte D (8 min).
- **Alunos:** leem a exceção; trocam a conversão pela pergunta; descobrem que a média é impossível e consertam a divisão; preenchem a tabela do menu.
- **Recursos:** slides 34 a 40; `Codigo_Fonte/AT04_LargadaQueimada`; `Material_do_Docente/Demonstracao_LetraNoMenu`; Material Teórico, seções 9 a 11.
- **Resultado esperado:** o programa chega ao fim, avisa a linha 3 e mostra a média de 13,6 s, e não 10,2 s.

### E6 — O relatório do turno (T+135 a T+210, 75 min)

- **Docente:**
    - mostra a tela esperada, com o arquivo com defeito (3 min);
    - apresenta o exemplo do relatório dos passos, o fluxograma e a correspondência com as prensas (7 min);
    - acompanha a **AT05**: indica a AT07 a quem travar, organiza a troca de lugares da revisão em pares e confere V1 a V6 (65 min: Parte A 7, Parte B 12, Parte C 13, Parte D 12, Parte E 6, Parte F 15).
- **Alunos:** avisam a linha com defeito; criam a constante e os métodos; montam e gravam o relatório; fazem os cinco testes; leem o código de um colega; gravam o commit e preenchem a folha do portfólio.
- **Recursos:** slides 41 a 50; `Codigo_Fonte/Exemplo_RelatorioDePassos`; `Codigo_Fonte/Arquivos_CSV`; Material Teórico, seções 6 a 15; Guia do Visual Studio, seção 20; Guia do Git, seção 20; `Portfolio_SA3`; AT06; AT07.
- **Resultado esperado:** a maioria entrega a Etapa 3, com os cinco testes certos, o relatório gravado e pelo menos 6 commits. Quem parar na Parte B já tem o programa que não para com a linha com defeito.

### E7 — Fechamento (T+210 a T+225, 15 min)

- **Docente:**
    - conduz a conversa: "tira a linha das ignoradas do relatório, vai dar pergunta" (4 min);
    - pede que os grupos atualizem o quadro (4 min);
    - aplica o semáforo e recolhe as folhas do portfólio (4 min);
    - apresenta a Aula 15: o projeto no GitHub, com uma página de apresentação (3 min).
- **Alunos:** respondem à pergunta; movem os cartões; marcam o semáforo.
- **Recursos:** slides 51 a 54; quadros; caderno (semáforo).
- **Resultado esperado:** a turma diz por que o relatório precisa contar o que faltou; o semáforo e as folhas recolhidos.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 18 seções curtas:

1. retomada;
2. gravar: do vetor para o arquivo;
3. o texto que cresce;
4. onde o arquivo aparece;
5. a mesma conta, três vezes;
6. o método: uma tarefa com nome;
7. o método que só faz (`void`);
8. código limpo: três regras;
9. a linha com defeito: perguntar antes de converter;
10. a média que mente;
11. a letra no menu;
12. tudo junto, com o exemplo resolvido do relatório dos passos;
13. o relatório do turno;
14. o relatório precisa dizer a verdade;
15. erros comuns, com os testes reais;
16. indústria;
17. resumo e palavras novas;
18. verificação.

O fluxograma é um arquivo real do draw.io, exportado como imagem. As saídas do console são as das execuções reais.

**Guia da ferramenta (seções novas, acrescentadas sem mudar as anteriores):**

- `../Ferramentas/Guia_Visual_Studio.md`, seção 20: achar o arquivo que o programa gravou;
- `../Ferramentas/Guia_Visual_Studio.md`, seção 21: renomear em todo o programa e extrair um método.

**Apresentação:** `Apresentacao.pptx`, 54 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem as respostas das atividades nem o código pronto da AT05: isso fica nas anotações e no gabarito.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10; Bloco de Notas. |
| Como criar o projeto | Os dois projetos já vêm prontos: `Material_do_Docente/Demonstracao_Sumula` (E2) e `Material_do_Docente/Demonstracao_LetraNoMenu` (E5). O docente copia as pastas para `LOG\Demonstracao` e abre os projetos (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 3, E2 ("Demonstração — Da tela para o arquivo") e E5 ("Demonstração — A letra no menu"). |
| Código-fonte completo | Abaixo, o da primeira. Os dois prontos estão em `Gabaritos/Codigo/Demonstracao_Sumula_pronta` e `Demonstracao_LetraNoMenu_pronta`. |
| Explicação do código | O que era escrito na tela, pedaço por pedaço, passa a crescer dentro de uma variável de texto. Cada linha pronta vai para um lugar do vetor. No fim, o mesmo vetor é mostrado e gravado. |
| Resultado esperado | A mesma tela, com uma linha a mais: o aviso da gravação. O arquivo `sumula.txt` com as três linhas. |
| Exemplos de entrada e saída | Abaixo: as execuções reais. |
| Possíveis erros e correção | Gravar dentro do laço (fica só a última linha); vetor menor que o relatório (`IndexOutOfRangeException`); vetor maior (linhas vazias no fim); pasta que não existe (`DirectoryNotFoundException`). Todos testados: Material Teórico, seção 15; Gabarito, seção 8. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

Código do ponto de partida (`Demonstracao_Sumula/Program.cs`), sem os dados:

```csharp
Console.WriteLine("SÚMULA DO JOGO");

for (int time = 0; time < 2; time++)
{
    Console.Write($"{times[time],-6}");

    for (int set = 0; set < 3; set++)
    {
        Console.Write($"{sets[time, set],4}");
    }

    Console.WriteLine();
}
```

Depois da demonstração (`Demonstracao_Sumula_pronta`), com os mesmos dados:

```csharp
string[] sumula = new string[3];   // título e dois times
sumula[0] = "SÚMULA DO JOGO";

for (int time = 0; time < 2; time++)
{
    string linha = $"{times[time],-6}";   // acumulador de texto

    for (int set = 0; set < 3; set++)
    {
        linha = linha + $"{sets[time, set],4}";
    }

    sumula[time + 1] = linha;
}

for (int i = 0; i < sumula.Length; i++)
{
    Console.WriteLine(sumula[i]);
}

File.WriteAllLines("sumula.txt", sumula);
Console.WriteLine("Súmula gravada em sumula.txt.");
```

Execução real. O arquivo tem as três primeiras linhas:

```text
SÚMULA DO JOGO
Azul    25  23  27
Verde   20  25  25
Súmula gravada em sumula.txt.
```

**Validação técnica:**

- 69 programas da aula foram testados com o .NET SDK 10.0.100 em 24/12/2026: os exemplos, os pontos de partida, as demonstrações, os programas da AT01, as oito caixas da AT02, os passos da AT03 e da AT04, as partes da AT05, as soluções e as versões com erro, que estão no Gabarito.
- 56 compilaram com 0 erros e se comportaram como previsto: 9 deles param no meio, de propósito, em pelo menos um dos testes, para mostrar a exceção. Os outros 13 não compilam, também de propósito: são as mensagens que o aluno vai ver (CS0103, CS0127, CS0128, CS0131, CS0161, CS0266, CS1503, CS7036 e outras).
- O conteúdo dos arquivos gravados foi conferido pelo teste, e não só a tela.
- O roteiro de Git da AT05 (o sexto commit) foi executado com o Git 2.51.2 (`_fontes/codigo_a014.py testar`).
- A exceção da AT04 foi vista na depuração do Visual Studio (a janela Variáveis Locais está no Guia do Docente).

**Não testado:**

- a edição Community do Visual Studio (a tela é da Enterprise);
- as **janelas** do Visual Studio citadas nas seções 20 e 21 do Guia: **Mostrar Todos os Arquivos**, a caixa de renomear e a de extrair método. Os passos seguem a documentação da Microsoft, e não há telas capturadas delas. A tela do editor com os programas desta aula também não foi capturada.

**Pendente (PEN-05):** conferir no laboratório essas janelas e os atalhos, **antes da aula**. O atalho pode ser diferente conforme o perfil de teclado escolhido na instalação.

## F. Atividades

`Atividades/Atividades_Aula_014.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação: a súmula do jogo (papel) | 10 min |
| AT02 | Fixação com gameficação: a caixa misteriosa (duas duplas, com as cartas) | 18 min |
| AT03 | Prática guiada: o placar sujo fica limpo (Visual Studio) | 40 min |
| AT04 | Prática guiada: a largada queimada (Visual Studio e papel) | 30 min |
| AT05 | **Desafio profissional da SA3:** o relatório do turno, com revisão em pares (Visual Studio e Terminal) | 65 min |
| AT06 | Complementar, para quem terminar a AT05 antes: a linha passa na inspeção? | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com as telas esperadas | 65 min, no lugar do enunciado da AT05 |

Anexos:

- a pasta `Codigo_Fonte/` (6 exemplos, os pontos de partida da AT03 e da AT04 e os arquivos CSV);
- a pasta `Atividades/drawio/` (o fluxograma da linha com defeito);
- `Atividades/Cartas_Caixa_Misteriosa_AT02.pdf`, com as 8 cartas, uma página para cada dupla;
- as tabelas da AT01 a AT05, a ficha da revisão em pares, o registro de decisões e a página do semáforo, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_014.md`. A avaliação é **formativa, no portfólio (Etapa 3)**, como está na linha LOG-A014 do plano de ensino. O resultado final de cada critério da SA3 é registrado na Aula 16.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Leitura, relatório, arquivo ausente e linha inválida (LOG-CB12, CB09), **LOG-SA3-CR03** | Formativa, **conferida hoje** no portfólio (MSEP p. 128) | Lista V1 a V6 (MSEP p. 129-133), itens V1, V3 e V4 | O programa executando os testes 1 a 5; o `relatorio_turno.txt` |
| Média certa com dado faltando (LOG-CB09) | Formativa | Lista V1 a V6, item V2 | P-07 com média 68,3 |
| Código limpo (LOG-CB11), preparação do **LOG-SA3-CR04** | Formativa, **sem nível hoje** | Lista V1 a V6, item V5; ficha da revisão em pares | O código; a explicação do aluno; a ficha preenchida por um colega |
| Versionamento (LOG-CB14), preparação do LOG-SA3-CR05 | Formativa | Lista V1 a V6, item V6 | `git log --oneline` com pelo menos 6 commits; `git status` |
| Caixa misteriosa (LOG-CB11, CB09) | Formativa, gameficação (MSEP p. 123) | O registro das rodadas; o resultado do jogo não vira nota | As chamadas, a regra e o nome proposto |
| Autonomia (LOG-CS04), LOG-SA3-CR06 | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127) | O uso do exemplo como modelo; o registro de decisões |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página do semáforo no caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 24/12/2026)

1. **`TryParse`, e não `try/catch`.** É a mesma ideia do `File.Exists` da Aula 13: perguntar antes. O aluno usa um `if`, que já conhece.
2. **Os métodos ficam no fim do `Program.cs`, sem classe e sem `static`.** É o que o modelo de console atual permite, e o programa do aluno continua num arquivo só.
3. **Código limpo em três regras**, as mesmas do critério LOG-SA3-CR04: nomes significativos, sem número mágico, métodos curtos com uma responsabilidade.
4. **A leitura que falta aparece como `0,0` na tabela**, com o aviso na última linha. Uma temperatura de 0,0 °C numa prensa em produção não acontece no nosso cenário fictício. A alternativa, um segundo vetor para marcar o que chegou, seria mais um conceito.
5. **O relatório é gravado na pasta do programa**, `bin\Debug\net10.0`. Ele não entra no commit, porque é um resultado, e não o código.
6. **O relatório é gravado por cima a cada vez.** Guardar um arquivo por turno, com a data no nome, seria um bom próximo passo, fora do recorte.
7. **A média errada é provocada antes de ser consertada** (AT04, Parte C, e AT05, Parte B). O aluno vê que "não parar" não basta.
8. **Letras digitadas na opção 1**, nas temperaturas, continuam parando o programa. O critério CR03 fala do arquivo. Fica como melhoria da Etapa 4 (Aula 15), com um método `LerTemperatura`.
9. **LOG-SA3-CR03 é "atende" com V1, V3 e V4.** O V2 entra na devolutiva: uma média errada não muda o CR03, mas é o primeiro ajuste pedido.
10. **LOG-SA3-CR04 fica sem nível hoje.** A folha recebe uma observação, e o nível é registrado na Aula 16, depois da Etapa 4.
11. **A revisão em pares não vale nota** e não muda a avaliação do dono do código.
12. **O resultado da AT02 não vira nota nem menção. LOG-CS04 sem nível hoje.**

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (cartas, quadros, ponto de partida);
    - o passo a passo de cada atividade;
    - as duas demonstrações ao vivo e os erros que vão aparecer;
    - os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_014.md` — respostas de todas as atividades, com as saídas reais, as oito caixas do jogo e as versões com erro testadas.
- `Gabaritos/Codigo/` — as soluções da AT02 à AT06 (`SA3_MonitorDeTurno_aula14` é a da AT05) e as duas demonstrações prontas.
- `Gabaritos/drawio/` e `Gabaritos/img/` — o fluxograma da AT05 e a tela da exceção da AT04.
- `Demonstracao_Sumula` e `Demonstracao_LetraNoMenu` — os projetos das demonstrações da E2 e da E5.
- `PontoDePartida_Aula13` — o Monitor que lê o arquivo, para quem chegar sem ele.
- `../Avaliacao/` — critérios e instrumentos da aula (lista V1 a V6, Etapa 3 do portfólio, observação da autonomia, registro).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha LOG-A014 do plano de ensino aprovado: LOG-CB11 (PC p. 30) e LOG-CB09 (PC p. 29); socioemocional LOG-CS04 (PC p. 30); 3.8 e 5.1 (PC p. 30). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Projeto (p. 118), estratégias (p. 121), gameficação (p. 123), avaliação (p. 125, 127-133), portfólio (p. 128), plano de aula (p. 143), mediação (p. 152), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 29-30). |
| O tempo das atividades é realista? | Em princípio sim. Risco: a AT05, com seis partes em 65 min. A Parte B já entrega o programa que não para. A Parte D pode ser terminada no início da Aula 15. A AT07 traz as telas esperadas. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 6 exemplos resolvidos e as duas seções novas do Guia do Visual Studio. |
| Existem exemplos práticos? | Sim: súmula, pontos do campeonato e escalação (esporte); passos do grupo; distâncias da corrida. Todos executados. |
| Existem atividades contextualizadas? | Sim: jogo de cartas, final de videogame, corrida e o Monitor de Turno da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 24/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: o LOG-SA3-CR03, conferido com a lista V1 a V6; a preparação do CR04 e do CR05; a observação do CR06. |
| Existem instrumentos de avaliação? | Sim: lista de verificação, folha do portfólio, ficha da revisão em pares, registro do jogo, ficha de observação, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 24/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: o método aparece num jogo antes do código; um exemplo resolvido com a mesma forma do desafio; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: o acumulador da Aula 10; o vetor da Aula 11; a tabela das prensas da Aula 12; o arquivo do coletor da Aula 13, com os mesmos números. |
| Está registrada no cronograma? | Sim, LOG-A014 no cronograma mestre (ENC-0067, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 24/12/2026 | Primeira versão completa, enviada para validação. Feita no molde das aulas anteriores, por orientação do docente. |
| v0.1 | 24/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo as quatro", para as Aulas 12 a 15), com as decisões da seção G. |
