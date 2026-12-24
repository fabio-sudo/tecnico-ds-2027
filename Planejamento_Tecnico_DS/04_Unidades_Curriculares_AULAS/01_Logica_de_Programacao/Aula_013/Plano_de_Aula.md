# LOG-A013 — Lendo o arquivo do coletor (CSV) e gerenciando dependências

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 24/12/2026 · **Validação:** aprovada pelo docente responsável em 24/12/2026 ("Aprovo as quatro"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
>
> **Base:**
>
> - Plano de ensino de LOG v0.2, aprovado em 15/12/2026.
> - LOG-SA3, aprovada em 15/12/2026.
> - Aulas 1 a 12 aprovadas (de 17/12 a 24/12/2026).
>
> **Formato:** o mesmo molde das aulas anteriores, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula começa pela pergunta que ficou aberta: "e se o turno mudar?";
> - o arquivo é apresentado no papel, como **linhas cortadas em campos**, e depois num **bingo**;
> - treino com **videogame e corrida**; depois, o arquivo do coletor;
> - o **ponto que vira outro número** e o **arquivo que falta** são provocados de propósito;
> - o pacote do NuGet é uma demonstração curta do docente, como pede a SA3 (seção 17);
> - as contas continuam direto no programa. Os métodos são da Aula 14, como combinado na Aula 11.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A013 |
| Número da aula | 13 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 03/05/2027 (segunda-feira) no cronograma mestre (ENC-0062). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 48,75 h de 75 h (65 %) |
| Tema | Lendo o arquivo do coletor (CSV) e gerenciando dependências |
| Situação de aprendizagem | LOG-SA3 — Monitor de turno: histórico de leituras das prensas. **Aula 5 de 8 da SA** (Aulas 9 a 16): começo da Etapa 3, que é entregue na Aula 14 (LOG-SA3, seções 10 e 13). |
| Pré-requisitos | Aula 11: o vetor, a posição que começa em 0 e o `Length`. Aula 12: a matriz e o laço dentro do outro. Aula 4: converter o texto digitado em número. |
| Nível de complexidade | Alta (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; Bloco de Notas e Excel, para olhar o CSV; Git para Windows e Terminal do Windows (PowerShell); as cartelas do bingo, uma por dupla; os quadros dos grupos; caderno impresso; a folha do portfólio da SA3. Internet só para a demonstração do pacote, com plano B sem internet. A confirmação dos softwares do laboratório com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **reconhecer**, num arquivo CSV, o cabeçalho, as linhas, os campos e o separador;
- **ler** um arquivo de texto para um vetor e **cortar** cada linha em campos;
- **converter** os campos em número, com a regra certa para o ponto;
- **interpretar** as mensagens `FileNotFoundException` e `FormatException`;
- **avisar** quando o arquivo falta, sem que o programa pare;
- **explicar** o que é uma dependência e onde o projeto a registra;
- **mostrar** a tabela das prensas, no Monitor de Turno, a partir do arquivo do coletor.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB12 | Manipular os diferentes tipos de dados na elaboração de programas | PC p. 30 | O campo chega como texto e é convertido em `int` ou `double`, com a regra do ponto. O nome fica como texto |
| LOG-CB09 | Utilizar lógica de programação para a resolução de problemas | PC p. 29 | O problema "de quem é esta linha?": procurar o nome no vetor e achar o lugar na matriz. A decisão de perguntar antes de ler |
| LOG-CB13 | Utilizar o ambiente integrado de desenvolvimento (IDE) | PC p. 30 | O arquivo dentro do projeto, com a propriedade de cópia; a leitura da exceção; o pacote do NuGet |

São as três capacidades da linha LOG-A013 do plano de ensino aprovado. São retomadas, sem conteúdo novo:

- LOG-CB10 — Utilizar vetores e matrizes na elaboração do programa (PC p. 30): `linhas` e `campos` são vetores, e a tabela é a matriz da Aula 12;
- LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29): o `for` que percorre as linhas do arquivo;
- LOG-CB08 — Utilizar estruturas condicionais para executar instruções com base em uma condição (PC p. 29): o `if` do arquivo que existe;
- LOG-CB14 (PC p. 30): o quinto commit no repositório da SA3.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 5 | Manipulação de arquivos | PC p. 30 | Começa hoje, pela leitura |
| 5.2 | Leitura | PC p. 30 | Desenvolvido: ler as linhas, cortar em campos, converter, arquivo ausente |
| 4.2 | Gerenciamento de dependências | PC p. 30 | Introduzido: o que é um pacote, a versão, a licença, o registro no `.csproj`; demonstração com um pacote simples |

**Fora do recorte de hoje:** a escrita (item 5.1) e a **linha inválida** no arquivo, que são da Aula 14; o `try/catch`; os métodos criados pelo aluno. O criador do pacote e as falhas de segurança em pacotes são só citados.

### Capacidades socioemocionais

**LOG-CS04 — Demonstrar autonomia** (PC p. 30), capacidade socioemocional da SA3.

- Critério gradual LOG-SA3-CR06: "Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis)."
- **Hoje: quinta observação, sem nível.** O aluno lê o nome da exceção e procura a causa na tabela de erros do material, antes de chamar o docente. Faz sozinho o ajuste que recebeu na devolutiva da Etapa 2.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Cidadania e Ética | A pergunta "apaga essa linha, para o relatório ficar bonito?" (AT05 e E7): não se muda o registro para esconder um alerta. O cuidado com dado de pessoa e a licença e a autoria de um pacote (Material Teórico, seções 12 e 13) |
| Raciocínio Lógico e Análise de Dados | O arquivo como registro do turno; a conferência do valor da tela com o do arquivo |
| Leitura e Comunicação | A leitura de duas mensagens de erro; a mensagem do programa, que diz o que aconteceu e o que fazer |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: ouvir a chamada, escrever e marcar | Audição, coordenação motora ou ritmo de leitura | A chamada fica escrita no slide; a dupla divide as tarefas; o docente espera as duplas levantarem a mão antes da próxima |
| AT01 e AT02: papel | Coordenação motora ou baixa visão | Responder no computador; imprimir a cartela em A4 inteiro |
| Cores laranja e azul nas figuras | Daltonismo | Os números e os nomes estão escritos. A cor é só um reforço |
| Arquivo CSV lido por leitor de tela | Baixa visão ou cegueira | O CSV é texto simples: o Bloco de Notas é mais fácil que o Excel. O leitor de tela depende da escola |
| As mensagens das exceções estão em inglês | Quem não lê inglês | A tradução está no Material Teórico, seções 9 e 14, e nos slides |
| Letra pequena no projetor e no Visual Studio | Baixa visão | Entregar o PDF dos slides antes; aumentar o zoom do editor (Ctrl + roda do mouse) |
| AT05: 60 minutos de trabalho individual | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo; combinar a Parte D para o início da Aula 14 |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Avisar que o arquivo falta e voltar ao menu é **robustez**. Não mudar o arquivo do coletor é **integridade**.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - Hoje entram a **depuração** (duas exceções novas) e o **versionamento**, com o arquivo de dados no commit.
- **Objetivo da UC** (PC p. 29): "desenvolver algoritmos, por meio de lógica de programação e versionamento, para resolução de problemas".
- **Na indústria:** coletores, troca de arquivos entre sistemas, planilhas e Power BI, lista de pacotes permitidos (Material Teórico, seção 15).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 29-30 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Projeto: etapas, entregas e prazos espaçados, acompanhamento | MSEP p. 118 |
| Exposição dialogada, atividade prática, trabalho em grupo | MSEP p. 121 |
| Gameficação: o bingo do CSV (AT02) | MSEP p. 123 |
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
| E1 | T+0 a T+15 | 15 | Devolutiva da Etapa 2 e do semáforo (5); "e se o turno mudar?" (3); o quadro da SA3 (4); pasta `LOG\Aula13` e arquivos (3) | Feedback individual e coletivo; exposição dialogada |
| E2 | T+15 a T+45 | 30 | O arquivo por dentro: linhas e campos (8); AT01, a mochila do jogo (12); demonstração: o elenco sai do código (10) | Exposição dialogada com demonstração; atividade prática |
| E3 | T+45 a T+65 | 20 | AT02, bingo do CSV (20) | **Gameficação** (trabalho em grupo) |
| E4 | T+65 a T+105 | 40 | AT03, o placar que vem do arquivo: arquivo no projeto, corte, matriz e erro de propósito (40) | Atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+105 a T+140 | 35 | AT04, Partes A a D: o ponto e o arquivo que falta (25); Parte E: demonstração do pacote (10) | Atividade prática guiada; demonstração |
| E6 | T+140 a T+210 | 70 | A tela que a supervisão quer (3); o exemplo dos passos do arquivo (7); AT05, o Monitor lê o arquivo (60) | Projeto; atividade prática individual com mediação (desafio) |
| E7 | T+210 a T+225 | 15 | "Apaga essa linha?" (4); quadro (4); semáforo (4); próxima aula (3) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 15 + 30 + 20 + 40 + 35 + 70 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- linhas, campos, conversão, arquivo ausente e pacote, nos treinos (E2 a E5): 125 min;
- projeto: o Monitor lê o arquivo do coletor (E6): 70 min;
- retomada e fechamento (E1 e E7): 30 min.

### E1 — E se o turno mudar? (T+0 a T+15, 15 min)

- **Docente:**
    - entrega as folhas do portfólio com a devolutiva da Etapa 2 e retoma a frase do semáforo com mais vermelhos (5 min);
    - pergunta: "para testar o turno B, o que vocês precisaram fazer? E se a supervisão quiser ver o turno de amanhã?" (3 min);
    - pede que os grupos atualizem o quadro com os cartões da Etapa 3 (4 min);
    - pede a pasta `LOG\Aula13` com os arquivos da aula; quem não terminou a Etapa 2 recebe o ponto de partida (3 min).
- **Alunos:** leem a devolutiva; respondem à pergunta; atualizam o quadro; criam a pasta e copiam os arquivos.
- **Recursos:** slides 1 a 7; folhas `Portfolio_SA3`; quadros da SA3; `Material_do_Docente/PontoDePartida_Etapa2`.
- **Resultado esperado:** cada aluno sabe se tem ajuste a fazer, e a turma percebe que os dados precisam sair do código.

### E2 — O arquivo por dentro (T+15 a T+45, 30 min)

- **Docente:**
    - abre o `leituras_turno.csv` no Bloco de Notas e no Excel e nomeia as partes: cabeçalho, linha, campo e separador (3 min);
    - mostra que cada linha vira um lugar do vetor `linhas` e que o corte gera outro vetor, `campos` (5 min);
    - conduz a **AT01**, a mochila do jogo (12 min: Parte A 6, Parte B 2, Parte C 4);
    - **demonstra** no Visual Studio, com o `Demonstracao_Elenco`: apaga os três vetores e lê o `elenco.csv`; depois, troca só o arquivo (10 min).
- **Alunos:** numeram as linhas; respondem o que aparece na tela; acompanham o laço numa tabela.
- **Recursos:** slides 8 a 19; caderno (AT01); `Material_do_Docente/Demonstracao_Elenco`; Material Teórico, seções 2 a 6.
- **Resultado esperado:** a maioria responde que `linhas.Length` é 5, que `campos[1]` é 30 e que `campos[1] + campos[1]` mostra 3030.

### E3 — Jogo: bingo do CSV (T+45 a T+65, 20 min)

- **Docente:** forma as duplas, entrega as cartelas e explica as regras (3 min); conduz o treino (2 min); faz as 16 chamadas, uma por clique do slide (12 min); fecha com as três perguntas (3 min).
- **Alunos:** escrevem o valor de cada chamada no registro e marcam na cartela; percebem as chamadas que não existem.
- **Recursos:** slides 20 a 25; `Atividades/Cartelas_Bingo_AT02.pdf`, uma cartela por dupla; caderno (AT02).
- **Resultado esperado:** a maioria das duplas registra os valores certos e escreve `PARE` nas chamadas 8 e 11.

### E4 — O placar que vem do arquivo (T+65 a T+105, 40 min)

- **Docente:** conduz a **AT03** fazendo junto: os pontos no código (4 min); o arquivo dentro do projeto, com o **Copiar sempre** (10 min); o corte das linhas (8 min); a matriz (10 min); o arquivo trocado e o cabeçalho convertido por engano (8 min).
- **Alunos:** fazem a AT03 passo a passo e leem a mensagem do Visual Studio.
- **Recursos:** slides 26 a 34; `Codigo_Fonte/AT03_PlacarDoArquivo`; `Codigo_Fonte/Arquivos_CSV/pontos_fases.csv`; Guia do Visual Studio, seção 18; Material Teórico, seções 4 a 8 e 10.
- **Resultado esperado:** o placar igual ao da Aula 12, com 950 e 1150; com o arquivo trocado, o Leo passa a 1450, sem mudar o programa.

### Intervalo (15 min, não letivo)

O slide 35 fica na tela.

### E5 — O ponto, o arquivo que falta e o pacote (T+105 a T+140, 35 min)

- **Docente:** conduz a **AT04**: o que há de errado (5 min); a regra do ponto (6 min); o nome errado e a exceção (5 min); a pergunta antes da leitura (9 min); a **demonstração** do pacote, com a tabela da Parte E (10 min).
- **Alunos:** comparam o arquivo com a tela; corrigem a conversão; colocam o `if`; preenchem a tabela do pacote.
- **Recursos:** slides 36 a 44; `Codigo_Fonte/AT04_TemposDaCorrida`; `Material_do_Docente/Demonstracao_Pacote`; Guia do Visual Studio, seções 18 e 19; Material Teórico, seções 7, 9 e 12.
- **Resultado esperado:** 13,4 s no lugar de 134,0 s; com o nome errado, o aviso no lugar da exceção.

### E6 — O Monitor lê o arquivo (T+140 a T+210, 70 min)

- **Docente:**
    - mostra a tela esperada e a tela do arquivo ausente (3 min);
    - apresenta o exemplo dos passos do arquivo e a pergunta "de quem é esta linha?" (7 min);
    - acompanha a **AT05**: confere V1 a V6 quando o aluno chama e indica a AT07 a quem travar (60 min: Parte A 10, Parte B 14, Parte C 16, Parte D 10, Parte E 10).
- **Alunos:** colocam o arquivo no projeto; leem, cortam, convertem e guardam na matriz; tratam o arquivo ausente; fazem os quatro testes; gravam o commit.
- **Recursos:** slides 45 a 54; `Codigo_Fonte/Exemplo_PassosDoArquivo`; `Codigo_Fonte/Arquivos_CSV`; Material Teórico, seções 7 a 11 e 14; Guia do Git, seção 20; AT06; AT07.
- **Resultado esperado:** a maioria chega à Parte E, com os quatro testes certos e pelo menos 5 commits. Quem parar na Parte C já tem o programa lendo o arquivo.

### E7 — Fechamento (T+210 a T+225, 15 min)

- **Docente:**
    - conduz a conversa: "apaga essa linha do arquivo, para o relatório ficar bonito" (4 min);
    - pede que os grupos atualizem o quadro (4 min);
    - aplica o semáforo (4 min);
    - apresenta a Aula 14: gravar o relatório, tratar a linha inválida e organizar o código em métodos (3 min).
- **Alunos:** respondem à pergunta; movem os cartões; marcam o semáforo.
- **Recursos:** slides 55 a 58; quadros; caderno (semáforo).
- **Resultado esperado:** a turma diz por que o registro não se altera; o semáforo recolhido.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 17 seções curtas:

1. retomada;
2. os dados dentro do código;
3. o arquivo CSV por dentro;
4. ler: cada linha vira um lugar do vetor;
5. cortar a linha em campos;
6. o campo é texto: converter antes da conta;
7. o ponto que vira outro número;
8. onde o programa procura o arquivo;
9. o arquivo pode faltar;
10. do arquivo para a matriz, com o exemplo resolvido dos passos do grupo;
11. o arquivo do coletor;
12. o pacote: uma peça feita por outra pessoa;
13. cuidar dos dados;
14. erros comuns, com os testes reais;
15. indústria;
16. resumo e palavras novas;
17. verificação.

O fluxograma é um arquivo real do draw.io, exportado como imagem. As saídas do console são as das execuções reais. As telas do Visual Studio, do Bloco de Notas e do Excel são capturas reais.

**Guia da ferramenta (seções novas, acrescentadas sem mudar as anteriores):**

- `../Ferramentas/Guia_Visual_Studio.md`, seção 18: um arquivo dentro do projeto, o **Copiar sempre** e a `FileNotFoundException`;
- `../Ferramentas/Guia_Visual_Studio.md`, seção 19: instalar, conferir e remover um pacote do NuGet, com e sem internet.

**Apresentação:** `Apresentacao.pptx`, 58 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem as respostas das atividades nem o código pronto da AT05: isso fica nas anotações e no gabarito.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10; Bloco de Notas. |
| Como criar o projeto | Os dois projetos já vêm prontos: `Material_do_Docente/Demonstracao_Elenco` (E2) e `Material_do_Docente/Demonstracao_Pacote` (E5). O docente copia as pastas para `LOG\Demonstracao` e abre os projetos (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 3, E2 ("Demonstração — O elenco sai do código") e E5 ("Demonstração — O pacote"). |
| Código-fonte completo | Abaixo. O resultado da primeira está em `Codigo_Fonte/Exemplo_SepararCampos`; o da segunda, em `Gabaritos/Codigo/Demonstracao_Pacote_pronta`. |
| Explicação do código | Os três vetores com os dados somem do programa. No lugar deles, entram a leitura do arquivo e o corte de cada linha. O laço passa a começar na 1, porque a linha 0 é o cabeçalho. |
| Resultado esperado | A mesma tela nas duas versões. Depois, com outro arquivo, outra tela, sem mudar o programa. |
| Exemplos de entrada e saída | Abaixo: as execuções reais. A entrada é o arquivo `elenco.csv`. |
| Possíveis erros e correção | Arquivo sem o **Copiar sempre** ou com o nome errado (`FileNotFoundException`), laço começando na 0 (`FormatException`), separador errado no `Split` (`IndexOutOfRangeException`), falta do `using` (`CS0103`). Todos testados: Material Teórico, seção 14; Gabarito, seção 8. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade, com telas reais. |

Código do ponto de partida (`Demonstracao_Elenco/Program.cs`), sem os comentários:

```csharp
string[] nomes = { "Ana", "Bia", "Caio", "Duda" };
int[] camisas = { 10, 4, 8, 11 };
int[] gols = { 7, 3, 5, 9 };
int total = 0;

for (int i = 0; i < nomes.Length; i++)
{
    Console.WriteLine($"{nomes[i]}, camisa {camisas[i]}: {gols[i]} gols");
    total = total + gols[i];
}

Console.WriteLine($"Total: {total} gols");
```

Depois da demonstração (o mesmo código de `Codigo_Fonte/Exemplo_SepararCampos`, sem os comentários):

```csharp
string[] linhas = File.ReadAllLines("elenco.csv");
int total = 0;

for (int i = 1; i < linhas.Length; i++)
{
    string[] campos = linhas[i].Split(';');
    int gols = Convert.ToInt32(campos[2]);

    Console.WriteLine($"{campos[0]}, camisa {campos[1]}: {gols} gols");
    total = total + gols;
}

Console.WriteLine($"Total: {total} gols");
```

Execução real, igual nas duas versões:

```text
Ana, camisa 10: 7 gols
Bia, camisa 4: 3 gols
Caio, camisa 8: 5 gols
Duda, camisa 11: 9 gols
Total: 24 gols
```

**Validação técnica:**

- 56 programas da aula foram testados com o .NET SDK 10.0.100 em 23 e 24/12/2026: os exemplos, os pontos de partida, as demonstrações, os programas da AT01, os passos da AT03 e da AT04, as partes da AT05, as soluções e as versões com erro, que estão no Gabarito.
- 47 compilaram com 0 erros e se comportaram como previsto: 15 deles param no meio, de propósito, em pelo menos um dos testes, para mostrar a exceção. Os outros 9 não compilam, também de propósito: são as mensagens que o aluno vai ver (CS0029, CS0103, CS0117, CS0246, CS1009 e CS1529).
- O programa também foi executado com o CSV aberto no Excel: ele para com a `IOException`, como descrito no material.
- O roteiro de Git da AT05 (o quinto commit) foi executado com o Git 2.51.2 (`_fontes/codigo_a013.py testar`).
- O pacote `Newtonsoft.Json` 13.0.4 foi instalado pelo Terminal, com o cache do computador e a partir de uma pasta, sem internet. Os dois jeitos funcionaram.
- As telas da exceção, do editor, do Bloco de Notas e do Excel são capturas reais.

**Não testado:**

- a edição Community do Visual Studio (as telas são da Enterprise);
- a instalação do pacote pela **janela** do NuGet no Visual Studio. O caminho do menu foi conferido, e os passos do Guia seguem a documentação da Microsoft. A janela Propriedades aparece como **desenho**, com os nomes dos campos conferidos no Visual Studio instalado.

**Pendente (PEN-05):** conferir no laboratório a edição Community do Visual Studio, a janela Propriedades, a janela do NuGet e o acesso à internet, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_013.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação: a mochila do jogo (papel) | 12 min |
| AT02 | Fixação com gameficação: bingo do CSV (duplas, com a cartela) | 20 min |
| AT03 | Prática guiada: o placar que vem do arquivo, com o cabeçalho convertido por engano (Visual Studio) | 40 min |
| AT04 | Prática guiada: o ponto, o arquivo que falta e o pacote (Visual Studio e papel) | 35 min |
| AT05 | **Desafio profissional da SA3:** o Monitor lê o arquivo do coletor (Visual Studio e Terminal) | 60 min |
| AT06 | Complementar, para quem terminar a AT05 antes: o placar em JSON, com um pacote | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com as telas esperadas | 60 min, no lugar do enunciado da AT05 |

Anexos:

- a pasta `Codigo_Fonte/` (6 exemplos, os pontos de partida da AT03 e da AT04 e os arquivos CSV);
- a pasta `Atividades/drawio/` (o fluxograma da leitura do arquivo);
- `Atividades/Cartelas_Bingo_AT02.pdf`, com 16 cartelas diferentes, duas por página;
- as tabelas da AT01 a AT05, o registro de decisões e a página do semáforo, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_013.md`. A avaliação é **formativa** (plano de ensino, linha LOG-A013). O critério LOG-SA3-CR03 é conferido na entrega da Etapa 3, na Aula 14. O resultado final de cada critério da SA3 é registrado na Aula 16.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Leitura do CSV e arquivo ausente (LOG-CB12, CB09), preparação do **LOG-SA3-CR03** | Formativa | Lista V1 a V6 (MSEP p. 129-133), itens V2 a V4 | O programa executando os testes 1 a 4 |
| Uso do ambiente (LOG-CB13) | Formativa | Lista V1 a V6, item V1 | O arquivo no projeto, com **Copiar sempre** |
| Versionamento (LOG-CB14), preparação do LOG-SA3-CR05 | Formativa | Lista V1 a V6, item V6 | `git log --oneline` com pelo menos 5 commits; `git status` |
| Bingo do CSV (LOG-CB12) | Formativa, gameficação (MSEP p. 123) | A cartela; o resultado do jogo não vira nota | O registro das 16 chamadas |
| Dependência (LOG-CB13) | Formativa | Caderno, AT04, Parte E | A tabela do pacote |
| Ajuste da Etapa 2, LOG-SA3-CR02 | Formativa, no **portfólio** (MSEP p. 128) | A folha `Portfolio_SA3`, Etapa 2: "Ajuste feito em" | O ajuste no programa |
| Autonomia (LOG-CS04), LOG-SA3-CR06 | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127) | A leitura da mensagem antes de pedir ajuda; o registro de decisões |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página do semáforo no caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 24/12/2026)

1. **A linha inválida fica para a Aula 14.** O critério CR03 pede as duas coisas: arquivo ausente e linha inválida. Hoje entra só o arquivo ausente. Assim, a aula tem um cuidado de cada vez.
2. **O arquivo ausente é tratado com `File.Exists`**, e não com `try/catch`. É um `if`, que o aluno já conhece.
3. **O separador é o ponto e vírgula, e a casa decimal, o ponto.** É a situação que a SA3 pede para discutir (seção 17): o arquivo da máquina não segue a regra do Windows em português.
4. **`using System.Globalization;` é o primeiro `using` da turma.** Ele entra porque o `CultureInfo` precisa dele, sem falar de namespace além do necessário.
5. **"Copiar sempre", e não "Copiar se for mais novo".** O arquivo do turno B pode ter data mais antiga que a do turno A. Com a outra opção, a troca poderia não chegar ao programa.
6. **A linha do arquivo acha a prensa pelo nome.** Contar as linhas na ordem também daria certo com este arquivo, mas erraria sem avisar se a ordem mudasse.
7. **A vibração está no arquivo e ainda não é usada.** A SA3 diz que o coletor grava temperatura e vibração. Usar só a temperatura mantém a tela da Aula 12.
8. **O pacote é só demonstração** e não entra no Monitor, como pede a SA3. O `Newtonsoft.Json` foi escolhido porque faz algo visível com duas linhas. O .NET tem o `System.Text.Json`, sem pacote: o objetivo é mostrar a dependência, não o JSON.
9. **O portfólio não ganha etapa nova hoje.** A Etapa 3 é preenchida na Aula 14. Hoje só se registra o ajuste da Etapa 2.
10. **O fluxograma já traz a pergunta do arquivo**, mesmo no exemplo que não a tem no código. O aluno acrescenta essa parte no desafio.
11. **LOG-CS04 sem nível hoje:** só anotações.
12. **O resultado da AT02 não vira nota nem menção.**

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (cartelas, quadros, ponto de partida, pacote);
    - o passo a passo de cada atividade, com telas reais;
    - as duas demonstrações ao vivo e os erros que vão aparecer;
    - os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_013.md` — respostas de todas as atividades, com as saídas reais, a tabela das chamadas do bingo e as versões com erro testadas.
- `Gabaritos/Codigo/` — as soluções da AT03, da AT04, da AT05 (`SA3_MonitorDeTurno_aula13`) e da AT06, e a demonstração do pacote pronta.
- `Gabaritos/drawio/` e `Gabaritos/img/` — o fluxograma da AT05.
- `Demonstracao_Elenco` e `Demonstracao_Pacote` — os projetos das demonstrações da E2 e da E5.
- `PontoDePartida_Etapa2` — o Monitor com a tabela no código, para quem chegar sem ele.
- `../Avaliacao/` — critérios e instrumentos da aula (lista V1 a V6, ajuste do portfólio, observação da autonomia, registro).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha LOG-A013 do plano de ensino aprovado: LOG-CB12 e CB13 (PC p. 30) e LOG-CB09 (PC p. 29); socioemocional LOG-CS04 (PC p. 30); 4.2, 5 e 5.2 (PC p. 30). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Projeto (p. 118), estratégias (p. 121), gameficação (p. 123), avaliação (p. 125, 127-133), portfólio (p. 128), plano de aula (p. 143), mediação (p. 152), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 29-30). |
| O tempo das atividades é realista? | Em princípio sim. Risco: a AT05, com cinco partes em 60 min. As partes A a C já são uma leitura que funciona; a D pode ser terminada no início da Aula 14. A AT07 traz as telas esperadas. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 5 exemplos resolvidos, o exemplo do nome errado e as duas seções novas do Guia do Visual Studio. |
| Existem exemplos práticos? | Sim: elenco, treino de corrida e passos do grupo (esporte); mochila e placar (jogos). Todos executados. |
| Existem atividades contextualizadas? | Sim: jogos, corrida e o Monitor de Turno da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 23/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a lista V1 a V6, ligada aos LOG-SA3-CR03 e CR05; o ajuste do CR02; a observação do CR06. |
| Existem instrumentos de avaliação? | Sim: lista de verificação, folha do portfólio, cartela do jogo, ficha de observação, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 24/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: um assunto principal, a leitura do arquivo; papel e jogo antes do código; um exemplo resolvido com a mesma forma do desafio; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: a conversão da Aula 4; o vetor e a exceção da Aula 11; a tabela das prensas da Aula 12, com os mesmos números. |
| Está registrada no cronograma? | Sim, LOG-A013 no cronograma mestre (ENC-0062, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 24/12/2026 | Primeira versão completa, enviada para validação. Feita no molde das aulas anteriores, por orientação do docente. |
| v0.1 | 24/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo as quatro", para as Aulas 12 a 15), com as decisões da seção G. |
