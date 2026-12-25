# BE-A003 — Encapsulamento: o dado protegido

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 25/12/2026 · **Validação:** aprovada pelo docente responsável em 25/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA1, aprovada em 24/12/2026.
> - BE-A001 e BE-A002 v0.1, aprovadas em 25/12/2026.
> - Aulas 1 a 15 de Lógica (LOG), aprovadas, que vêm antes desta no cronograma simulado.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula começa por uma história: a prensa com limite de 300 graus negativos e status "Batata";
> - a proteção aparece primeiro com **uma ficha e um porteiro de papel**, e só depois no código;
> - treino com **time de futebol e personagens de videogame**; depois, as prensas;
> - um conceito por vez: trancar o dado, conferir no método, conferir no construtor e, por último, provar com uma tabela de testes.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A003 |
| Número da aula | 3 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 21/05/2027 (sexta-feira) no cronograma mestre (ENC-0076). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial. No fim da aula, o docente entrega a atividade não presencial BE-NP1a (5 h). |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 11,25 h das 195 h presenciais da UC |
| Tema | Encapsulamento: o dado protegido |
| Situação de aprendizagem | BE-SA1 — Da planilha ao objeto: o cadastro da oficina. **Aula 3 de 6 da SA**: fecha a Etapa 2, "Dar comportamento e proteção à máquina" (BE-SA1, seção 13). |
| Pré-requisitos | Back-End, Aulas 1 e 2: classe, atributos, métodos, construtor e vetor de objetos. Lógica: `\|\|` (Aula 6), ler uma exceção (Aula 11), constante e código limpo (Aula 14), GitHub (Aula 15). |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; Git para Windows e Terminal do Windows (PowerShell); GitHub, no navegador; a ficha, as regras e os pedidos da dinâmica, um conjunto para cada quatro alunos; caderno impresso. **Só a Parte E da AT05 usa internet**, e há um plano B. A confirmação dos softwares e do acesso com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **diferenciar** ler e gravar um dado;
- **trancar** os dados de uma classe com `{ get; private set; }`;
- **escrever** métodos e construtores que conferem o valor e recusam o que não faz sentido, com o motivo;
- **explicar** a diferença entre o erro que impede de executar e a recusa durante a execução;
- **testar** uma regra dos dois lados do limite;
- **provar**, com uma tabela de testes, que a classe `Maquina` do cadastro da oficina está protegida.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | PC p. 48 | O objeto guarda os dados e controla por onde eles mudam, em jogadores, personagens e máquinas |
| BE-CT03 | Aplicar técnicas de código limpo | PC p. 48 | O número da regra com nome; a regra num lugar só; a mensagem que ajuda quem lê |

São as capacidades da linha BE-A003 do plano de ensino aprovado. A atividade não presencial BE-NP1a trabalha também **BE-CT02 — Elaborar diagramas de classe** (PC p. 48), pelo desenho das fichas, que prepara a Aula 5.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 4.3.6 | Modificadores de acesso (encapsulamento) | PC p. 50 | Desenvolvido: `public` e `private`; a propriedade com `private set`; o campo secreto; a conferência antes de guardar |
| 4.3.4 | Atributos | PC p. 50 | Aprofundado: o atributo passa a ser uma propriedade, que separa ler de gravar |

**O que a ementa não detalha.** O PC traz "Modificadores de acesso (encapsulamento)". As propriedades (`get` e `set`), a exceção e a constante são o jeito da linguagem C\# de fazer o encapsulamento. No plano de ensino aprovado, as exceções são um **conhecimento instrumental**, usado como meio, nas Aulas 3, 11 e 27.

**Fora do recorte de hoje:** `protected`, que só faz sentido com herança (SA2); `set` com código dentro; enumeração, um arquivo por classe e `OrdemDeServico` (Aula 4); diagrama de classes (Aula 5). O `try` e o `catch` são **lidos** na demonstração e só são escritos na AT06.

### Capacidades socioemocionais

O plano de ensino aprovado não traz capacidade socioemocional na linha BE-A003. O pensamento analítico (BE-CS02), da SA1, continua sendo observado ao longo da SA; hoje não há instrumento próprio.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Cidadania e Ética | A conversa "O que a ficha não consegue saber" (E7): registrar 60 °C no lugar de 90 °C para não parar a produção |
| Saúde e Segurança do Trabalho | Na mesma conversa: quem trabalha na prensa depende do registro certo |
| Raciocínio Lógico e Análise de Dados | A tabela de testes, com a previsão antes de cada caso (AT05) |
| Leitura e Comunicação | Escrever uma mensagem de recusa que ajude quem lê (AT04 e AT05) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: ler os pedidos em voz alta e falar em grupo | Audição, fala ou timidez | O aluno segura a ficha ou mostra o cartão ao porteiro; a resposta pode ser um gesto combinado |
| AT02: escrever em quadrinhos pequenos | Coordenação motora ou baixa visão | Imprimir a ficha e os pedidos em A3 |
| AT01: 8 minutos no papel | Ritmo de leitura | Dar mais tempo ou pedir só as perguntas 2, 3 e 4 |
| O programa para de repente numa recusa | Ansiedade | Avisar antes do passo 3: "vai parar, e é a nossa mensagem" |
| A linha com `throw` é comprida | Dislexia ou baixa visão | Aumentar o zoom do editor (Ctrl + roda do mouse); deixar copiar a linha da AT03 e trocar só a mensagem |
| Letra pequena no projetor | Baixa visão | Entregar o PDF dos slides antes |
| AT05: 65 minutos de trabalho individual | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo; combinar a Parte D para o início da Aula 4 |
| BE-NP1a: 5 horas fora da aula | Falta de computador, de internet ou de tempo | Horário no laboratório ou na biblioteca, combinado com a coordenação; entrega por pen drive |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Recusar um dado impossível é **integridade** e **robustez**. A mensagem que ajuda é **usabilidade**.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
- **Na indústria:** sensores com defeito, receitas de máquina e cadastros usados por vários programas (Material Teórico, seção 16).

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
| E1 | T+0 a T+12 | 12 | O caminho de hoje e a frase do semáforo (2); o cadastro que aceita tudo (4); pasta `BE\Aula03` (6) | Exposição dialogada |
| E2 | T+12 a T+33 | 21 | AT01, o placar maluco (13); o ajuste da Aula 2 (8) | Atividade prática; avaliação diagnóstica |
| E3 | T+33 a T+58 | 25 | AT02, o porteiro da ficha (15); ler e gravar, dois jeitos de dizer não (10) | **Dinâmica de grupo**; exposição dialogada |
| E4 | T+58 a T+98 | 40 | A linha trancada, os três níveis de acesso e o porteiro no código (10); AT03, a ficha que se protege (30) | Exposição dialogada; atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+98 a T+136 | 38 | Duas portas, uma regra (7); AT04, o personagem impossível (25); demonstração "Quatro pedidos" (6) | Exposição dialogada; atividade prática guiada; demonstração |
| E6 | T+136 a T+206 | 70 | Impossível ou alto, a tabela que prova e a correspondência com o treino (5); AT05, a máquina que se protege (65) | **Situação-problema**; atividade prática individual com mediação (desafio) |
| E7 | T+206 a T+225 | 19 | A BE-NP1a (7); o que a ficha não consegue saber (4); resumo (2); semáforo (3); próxima aula (3) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 12 + 21 + 25 + 40 + 38 + 70 + 19 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- retomada, ajuste e dinâmica, sem código novo (E2 e E3): 46 min;
- trancar e conferir, nos treinos (E4 e E5): 78 min;
- desafio: a máquina que se protege (E6): 70 min;
- abertura e fechamento (E1 e E7): 31 min.

### E1 — O cadastro que aceita tudo (T+0 a T+12, 12 min)

- **Docente:**
    - mostra o caminho do dia e retoma a frase do semáforo da Aula 2 com mais vermelhos (2 min);
    - mostra a tela com o limite de −300 °C e o status "Batata" e pergunta se dá para confiar nesse cadastro (4 min);
    - pede a pasta `BE\Aula03` com os arquivos da aula (6 min).
- **Alunos:** dizem o que não faz sentido na tela; criam a pasta e copiam os arquivos.
- **Recursos:** slides 1 a 5; `Codigo_Fonte`.
- **Resultado esperado:** a turma percebe que o programa aceita qualquer valor, e os arquivos estão no lugar.

### E2 — O que ficou da Aula 2 (T+12 a T+33, 21 min)

- **Docente:** aplica a **AT01** (8 min no papel e 5 na tela), conta as mãos e decide o que retomar; acompanha o ajuste individual da Aula 2 (8 min) e entrega o ponto de partida a quem precisa.
- **Alunos:** leem o programa sem executar, respondem, executam e corrigem com outra cor; fazem o ajuste pedido no próprio cadastro.
- **Recursos:** slides 6 a 10; caderno (AT01); `Codigo_Fonte/AT01_PlacarMaluco`; `Material_do_Docente/PontoDePartida_Aula2`; Critérios, seção 2; Material Teórico, seção 1.
- **Resultado esperado:** a turma aponta as duas linhas que causaram os absurdos: uma gravou direto, a outra passou por um método que não confere. Todos têm o cadastro da Aula 2 executando.

### E3 — O porteiro da ficha (T+33 a T+58, 25 min)

- **Docente:** forma os grupos, demonstra o primeiro pedido e acompanha as mesas sem dizer quantos são recusados (15 min). Depois dá nome às coisas: ler e gravar (5 min); a porta que não existe e o porteiro que recusa (5 min).
- **Alunos:** seguram a ficha, fazem o papel do porteiro ou leem os pedidos, e trocam de papel no meio; preenchem a tabela.
- **Recursos:** slides 11 a 15; `Atividades/Cartas_O_Porteiro_da_Ficha_AT02.pdf`; caderno (AT02); Material Teórico, seções 2, 4 e 6.
- **Resultado esperado:** os grupos recusam os pedidos 2, 5, 6, 8 e 9 e separam os dois motivos.

### E4 — Trancar e conferir (T+58 a T+98, 40 min)

- **Docente:** mostra a linha trancada (4 min), os três níveis de acesso (2 min) e as partes da recusa (4 min); conduz a **AT03** escrevendo junto (30 min: passos de 4, 9, 8, 5 e 4 min).
- **Alunos:** pioram o placar de propósito; trancam os três dados e leem os três erros; escrevem a conferência; preveem 1, 99 e 100 antes de testar; dão nome ao 99.
- **Recursos:** slides 16 a 25; `Codigo_Fonte/AT03_FichaQueSeProtege`; Material Teórico, seções 3 a 7, 12 e 15.
- **Resultado esperado:** a classe `Jogador` trancada, com um `TrocarCamisa` que recusa fora de 1 a 99.

### Intervalo (15 min, não letivo)

O slide 26 fica na tela.

### E5 — O construtor também é uma porta (T+98 a T+136, 38 min)

- **Docente:** mostra que a camisa 0 ainda entra pelo construtor e como usar a mesma regra (7 min); conduz a **AT04** (25 min: Parte A 5, Parte B 10, Parte C 10); faz a **demonstração** "Quatro pedidos" (6 min).
- **Alunos:** descobrem por onde entrou cada absurdo; escrevem a regra do construtor; escrevem sozinhos a recusa do dano negativo; acompanham a demonstração.
- **Recursos:** slides 27 a 34; `Codigo_Fonte/AT04_PersonagemImpossivel` e `Exemplo_TimeProtegido`; `Material_do_Docente/Demonstracao_QuatroPedidos`; Material Teórico, seções 7 a 9.
- **Resultado esperado:** os dois absurdos são recusados, cada um com o seu motivo, e a tela final mostra Lia 50, Theo 0 e Kai no nível 9.

### E6 — A máquina que se protege (T+136 a T+206, 70 min)

- **Docente:**
    - separa o impossível do alto (2 min), mostra a tabela que prova, com a camisa (2 min), e a correspondência com o treino (1 min);
    - acompanha a **AT05**, indica a AT07 a quem travar e confere V1 a V6 (65 min: Parte A 7, Parte B 14, Parte C 16, Parte D 14, Parte E 14).
- **Alunos:** descobrem por onde cada dado muda; trancam os cinco dados sem mudar a tela; escrevem as duas conferências; preveem e testam nove casos; gravam dois commits e enviam o projeto ao GitHub.
- **Recursos:** slides 35 a 45; o projeto `BE\SA1_CadastroDaOficina` do aluno; `Codigo_Fonte/Exemplo_TimeProtegido`; Material Teórico, seções 3 a 11 e 15; Guia do Git, seções 20 a 22; AT06; AT07.
- **Resultado esperado:** a maioria completa a tabela de testes, com sete recusas e dois aceites, e grava dois commits. Quem parar na Parte C já tem os dados trancados e uma porta que confere.

### E7 — Fechamento (T+206 a T+225, 19 min)

- **Docente:** entrega e explica a **BE-NP1a**, com o exemplo dos filmes, e combina o apoio a quem não tem computador (7 min); conduz a conversa sobre o valor possível, mas falso (4 min); faz o resumo com a turma completando (2 min); aplica o semáforo e recolhe (3 min); apresenta a Aula 4 (3 min).
- **Alunos:** escolhem um tema; dizem quem precisa ser avisado quando a leitura é alta; completam o resumo; marcam o semáforo.
- **Recursos:** slides 46 a 50; `Atividades/Roteiro_BE-NP1a.pdf`; `Codigo_Fonte/NP1a_Exemplo_Filmes`; caderno (semáforo); Material Teórico, seções 13, 16 e 17.
- **Resultado esperado:** cada aluno sai com um tema e com o roteiro; a turma diz que o programa barra o impossível, e que o registro verdadeiro depende das pessoas.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 18 seções curtas:

1. onde paramos: a ficha que aceita tudo;
2. ler é uma coisa, gravar é outra;
3. trancar o dado;
4. a porta não existe;
5. a porta que confere;
6. o porteiro recusou;
7. o número da regra ganha nome;
8. o construtor também é uma porta;
9. recusar sem parar o programa;
10. a oficina;
11. a tabela que prova;
12. aberto, trancado ou secreto;
13. o que a ficha não consegue saber;
14. código limpo na classe protegida;
15. erros comuns, com os testes reais;
16. indústria;
17. resumo e palavras novas;
18. verificação.

As saídas do console são as das execuções reais. As duas telas do Visual Studio são capturas reais.

**Apresentação:** `Apresentacao.pptx`, 50 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem as respostas das atividades nem o código pronto da AT05: isso fica nas anotações e no gabarito.

**Guias das ferramentas:** os mesmos de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10. |
| Como criar o projeto | O projeto já vem pronto: `Material_do_Docente/Demonstracao_QuatroPedidos` (E5). O docente copia a pasta para o computador do projetor e abre o projeto (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 3, E5 ("Demonstração — Quatro pedidos"). |
| Código-fonte completo | `Demonstracao_QuatroPedidos/Program.cs` e a versão pronta, em `Gabaritos/Codigo/Demonstracao_QuatroPedidos_pronta`. |
| Explicação do código | Quatro pedidos de camisa estão num vetor. O programa para na primeira recusa, e os outros pedidos nem são vistos. Com `try` e `catch`, ele avisa e continua. A classe não muda. |
| Resultado esperado | A turma diz que a ficha recusa, e o programa decide o que fazer. |
| Exemplos de entrada e saída | O programa não pede nada pelo teclado. As duas telas estão abaixo. |
| Possíveis erros e correção | Deixar o `catch` vazio: as recusas somem da tela, e ninguém fica sabendo. Os outros erros da aula estão no Material Teórico, seção 15, e no Gabarito, seção 9. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

O laço, na versão pronta:

```csharp
for (int i = 0; i < pedidos.Length; i++)
{
    try
    {
        bia.TrocarCamisa(pedidos[i]);
        Console.WriteLine($"Pedido {pedidos[i]}: aceito");
    }
    catch (ArgumentException recusa)
    {
        Console.WriteLine($"Pedido {pedidos[i]}: RECUSADO. {recusa.Message}");
    }
}
```

Execução real, antes e depois:

```text
Pedido 7: aceito
Unhandled exception. System.ArgumentException: A camisa vai de 1 a 99.
```

```text
Pedido 7: aceito
Pedido 0: RECUSADO. A camisa vai de 1 a 99.
Pedido 99: aceito
Pedido 100: RECUSADO. A camisa vai de 1 a 99.
99 - Bia: 3 gols
```

**Validação técnica:**

- 80 programas da aula foram testados com o .NET SDK 10.0.100 em 25/12/2026: os exemplos, os pontos de partida, a demonstração, os passos da AT03, as partes da AT04 e da AT05, os nove casos da tabela de testes, as soluções, o exemplo da BE-NP1a e as versões com erro, que estão no Gabarito.
- 63 compilaram e se comportaram como previsto, inclusive os que param com a recusa, de propósito. Os outros 17 não compilam, também de propósito: são as mensagens que o aluno vai ver.
- O roteiro de Git da AT05 (os dois commits de hoje, depois dos quatro das Aulas 1 e 2, e o envio) foi executado com o Git 2.51.2 (`_fontes/codigo_be_a003.py testar`). O envio foi feito para um repositório vazio **no próprio computador**.
- As telas do material foram comparadas, linha por linha, com as execuções (`_fontes/confere_textos_be.py`).
- O erro CS0272 e a janela da exceção foram vistos no Visual Studio, em 25/12/2026.

**Não testado:** a edição Community do Visual Studio (as telas são da Enterprise); o envio **deste** projeto ao GitHub, com a conta de um aluno (o mesmo procedimento foi testado no GitHub na Aula 15 de Lógica); a impressão e o recorte das cartas.

**Pendente (PEN-05):** conferir no laboratório o Visual Studio com o .NET 10, o Git e o acesso ao GitHub, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_003.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação e retomada: o placar maluco (papel e Visual Studio) | 13 min |
| AT02 | Em equipe: a dinâmica "O porteiro da ficha" (ficha, regras e pedidos) | 15 min |
| AT03 | Prática guiada: a ficha que se protege (Visual Studio) | 30 min |
| AT04 | Prática guiada: o personagem impossível (Visual Studio) | 25 min |
| AT05 | **Desafio profissional da SA1:** a máquina que se protege (Visual Studio, Terminal e GitHub) | 65 min |
| AT06 | Complementar, para quem terminar a AT05 antes: o cofrinho que recusa | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com as telas esperadas | 65 min, no lugar do enunciado da AT05 |

**Atividade não presencial:** `Atividades/Roteiro_BE-NP1a.md` (e PDF), *Minha ficha: um cadastro com o meu tema*, 5 h, prevista no plano de ensino aprovado. As 5 horas pertencem às 30 h não presenciais da UC e **não** entram nos 225 min desta aula. Devolutiva na Aula 5. A plataforma e a forma oficial de registro estão pendentes (PEN-09).

Anexos:

- a pasta `Codigo_Fonte/` (4 exemplos, 4 pontos de partida e o exemplo da BE-NP1a);
- `Atividades/Cartas_O_Porteiro_da_Ficha_AT02.pdf`, 2 páginas: a ficha com as regras e os pedidos;
- as tabelas da AT01 à AT05, a tabela de testes, o registro de decisões e a página do semáforo, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_003.md`. A avaliação é **formativa, com lista de verificação**, como está na linha BE-A003 do plano de ensino. O resultado de cada critério da SA1 é registrado na Aula 6.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| O que ficou da Aula 2 | Diagnóstica, sem nota (MSEP p. 125 e 152) | Folha da AT01 e contagem das mãos | As respostas escritas antes de executar |
| Dados protegidos (BE-CT01), **primeira verificação** do BE-SA1-CR02 | Formativa | Lista V1 a V6 (MSEP p. 129-133), itens V1 a V5 | A tabela de nove testes, o código e a explicação do aluno |
| Ler, gravar e recusar (BE-CT01) | Formativa | Tabela da AT02 | Os cinco pedidos recusados, separados por motivo |
| Código limpo (BE-CT03), BE-SA1-CR04 | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127) | O número com nome, a mensagem que ajuda, a regra dentro da classe |
| Versionamento (retomada de Lógica) | Formativa | Lista V1 a V6, item V6 | `git log --oneline` com os dois commits de hoje; repositório privado |
| Cadastro com o tema do aluno (BE-NP1a) | Formativa, com devolutiva na Aula 5 | Lista N1 a N6 | O projeto e o desenho das duas classes |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página do semáforo no caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 25/12/2026)

1. **`{ get; private set; }` no lugar do campo `private` com métodos `Obter`.** É uma linha por dado, a leitura continua igual (`ana.Gols`) e é a forma usual em C\#. O campo `private` aparece no baú, para o aluno conhecer.
2. **O `set` com código dentro não aparece.** A conferência fica no método e no construtor, que a turma já escreve. É um conceito a menos.
3. **A recusa é uma exceção,** `ArgumentException`, com mensagem em português. Mostrar um recado na tela não impede o valor de entrar. A Web API da SA3 vai aproveitar isso.
4. **O `try` e o `catch` são lidos hoje e escritos só na AT06.** O objetivo do dia é recusar. O tratamento de exceções volta nas Aulas 11 e 27, como está no plano de ensino.
5. **A faixa do sensor é a de Lógica, de 0 a 150 °C**, fictícia. O limite começa em 1, porque uma prensa com limite 0 nunca trabalharia.
6. **O ano e o nome não têm conferência.** Nenhum documento da oficina diz qual é a faixa. O gabarito não inventa uma regra; quem propuser é bem-vindo.
7. **O status continua sendo texto.** A palavra "Batata" não entra mais de fora, mas ainda pode ser escrita dentro da classe. É o gancho para a enumeração, na Aula 4.
8. **A tabela de testes tem nove casos,** com dois que devem ser aceitos. Ela é guardada e volta na entrega da Aula 6.
9. **O projeto vai para o GitHub hoje,** num repositório privado do aluno. No cronograma simulado, a Aula 15 de Lógica já passou. Sem internet, só o commit.
10. **A BE-NP1a é entregue hoje e devolvida na Aula 5.** O desenho das fichas vira o rascunho do diagrama de classes.
11. **O tema da BE-NP1a é livre,** mas as duas classes não precisam se ligar. O relacionamento entre objetos chega na Aula 4.
12. **Nenhum critério da SA1 é fechado hoje** e BE-CT03 fica sem nível.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (cartas, arquivos, acesso ao GitHub);
    - o passo a passo de cada atividade;
    - a demonstração ao vivo e os erros que vão aparecer;
    - os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_003.md` — respostas de todas as atividades, com as saídas reais, a tabela de testes preenchida e as versões com erro testadas.
- `Gabaritos/Codigo/` — as soluções da AT03 à AT06 (`SA1_CadastroDaOficina_aula03` é a da AT05) e a demonstração pronta.
- `Demonstracao_QuatroPedidos` — o projeto da demonstração da E5.
- `PontoDePartida_Aula2/SA1_CadastroDaOficina` — o cadastro como ficou na Aula 2, para quem está sem o projeto.
- `../Avaliacao/` — critérios e instrumentos da aula (retomada, lista V1 a V6, observação do código limpo, lista da BE-NP1a, registro).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A003 do plano de ensino aprovado: BE-CT01 e BE-CT03 (PC p. 48); 4.3.4 e 4.3.6 (PC p. 50). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Situação-problema (p. 116), estratégias (p. 121), avaliação (p. 125, 127 e 129-133), estratégia desafiadora (p. 137), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 49-50). |
| O tempo das atividades é realista? | Em princípio sim. Risco: as Partes C e D da AT05, com 30 min para duas conferências e sete testes, e o envio ao GitHub. A AT07 traz o começo pronto; a Parte D e o envio podem ser terminados no início da Aula 4. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado; as 5 h da BE-NP1a contadas à parte. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 4 programas de exemplo, 5 figuras e 2 telas do Visual Studio. |
| Existem exemplos práticos? | Sim: time de futebol, personagens de videogame, baú com segredo, cofrinho e filmes. Todos executados. |
| Existem atividades contextualizadas? | Sim: o placar, o jogo e a oficina da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a primeira verificação do BE-SA1-CR02, com a lista V1 a V6, e a segunda observação do CR04. |
| Existem instrumentos de avaliação? | Sim: folha da retomada com tabela de decisão, lista de verificação, tabela de testes, ficha de observação, lista da BE-NP1a, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 25/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: a ideia aparece em papel antes do código; dois treinos com a mesma forma do desafio; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: resolve o problema que ficou no fim da Aula 2 e continua o mesmo projeto; usa a exceção, a constante e o GitHub, de Lógica. |
| Está registrada no cronograma? | Sim, BE-A003 no cronograma mestre (ENC-0076, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 25/12/2026 | Primeira versão completa, enviada para validação. Feita no molde das aulas aprovadas, por orientação do docente. |
| v0.1 | 25/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
