# BE-A004 — Enumerações e organização em pacotes: a ordem de serviço

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 25/12/2026 · **Validação:** aprovada pelo docente responsável em 25/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA1, aprovada em 24/12/2026.
> - BE-A001, BE-A002 e BE-A003 v0.1, aprovadas em 25/12/2026.
> - Aulas 1 a 16 de Lógica (LOG), aprovadas, que vêm antes desta no cronograma simulado.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula começa por uma história: a prensa em manutenção que sumiu da conta por causa de um til e de uma cedilha;
> - a lista fechada aparece primeiro num **quadro de missões de papel**, e só depois no código;
> - treino com **time de futebol, missões de videogame, açaí e festival de música**; depois, a oficina;
> - um conceito por vez: a lista fechada, uma ficha dentro da outra, a hora certa e, por último, um arquivo para cada classe.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A004 |
| Número da aula | 4 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 28/05/2027 (sexta-feira) no cronograma mestre (ENC-0080). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 15 h das 195 h presenciais da UC |
| Tema | Enumerações e organização em pacotes: a ordem de serviço |
| Situação de aprendizagem | BE-SA1 — Da planilha ao objeto: o cadastro da oficina. **Aula 4 de 6 da SA**: Etapa 3, "Criar a ordem de serviço com status e organizar o projeto" (BE-SA1, seção 13). |
| Pré-requisitos | Back-End, Aulas 1 a 3: classe, construtor, métodos, `{ get; private set; }` e a recusa com `throw`. Lógica: `!=` e `else if` (Aulas 6 e 7), ler uma exceção (Aula 11), código limpo (Aula 14), GitHub (Aula 15). |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; Git para Windows e Terminal do Windows (PowerShell); GitHub, no navegador; o quadro, os cartões, as regras e os pedidos da dinâmica, um conjunto para cada quatro alunos; caderno impresso. **Só o envio da Parte E da AT05 usa internet**, e há um plano B. A confirmação dos softwares e do acesso com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **criar** uma lista fechada de valores (`enum`) e usar no lugar de um texto livre;
- **mostrar** na tela um texto com acento para cada valor da lista;
- **guardar** um objeto dentro de outro e chegar aos dados dele;
- **recusar** um pedido feito na hora errada, com o motivo;
- **organizar** o projeto em pastas e namespaces, com um arquivo para cada classe;
- **criar** a classe `OrdemDeServico`, com o status em lista fechada e o técnico obrigatório.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | PC p. 48 | A segunda classe do cadastro, `OrdemDeServico`, que guarda uma `Maquina` e controla o próprio status |
| BE-CT03 | Aplicar técnicas de código limpo | PC p. 48 | Valores com nome no lugar de textos repetidos; um arquivo para cada classe; o texto da tela num lugar só |

São as capacidades da linha BE-A004 do plano de ensino aprovado.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 4.7 | Enumerações | PC p. 50 | Desenvolvido: criar, usar, comparar e mostrar com um método |
| 4.2 | Pacotes | PC p. 49 | Desenvolvido: em C\#, o pacote é o `namespace`, que acompanha a pasta; `using`; `public` |
| 4.3 | Classes | PC p. 49 | Aprofundado: a segunda classe do cadastro, uma classe em cada arquivo, uma ficha dentro da outra |

**A palavra da ementa e a palavra da linguagem.** O PC usa "Pacotes". Em C\#, a palavra é `namespace`. A orientação da BE-SA1 (seção 17) pede para mostrar as duas.

**Fora do recorte de hoje:** o nome dos relacionamentos entre objetos (4.8, na Aula 5) e a composição e a agregação (Aula 7); `switch`, `List` e números dentro da lista fechada; outro projeto na mesma solução. A conversa entre a ordem e o status da máquina fica como pergunta aberta.

### Capacidades socioemocionais

O plano de ensino aprovado não traz capacidade socioemocional na linha BE-A004. O pensamento analítico (BE-CS02), da SA1, continua sendo observado ao longo da SA; hoje não há instrumento próprio.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Cidadania e Ética | A conversa "Quem fez o serviço?" (E7): assinar um serviço que outra pessoa fez |
| Saúde e Segurança do Trabalho | Na mesma conversa: ligar uma prensa sem saber se o conserto foi feito |
| Raciocínio Lógico e Análise de Dados | Decidir se a hora é certa (AT02) e prever cada caso da tabela de testes (AT05) |
| Leitura e Comunicação | Ler o pedido em voz alta e dizer o motivo da recusa (AT02); escrever a mensagem de recusa (AT05) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: ler os pedidos em voz alta e falar em grupo | Audição, fala ou timidez | O aluno cuida do quadro e move os cartões; a resposta pode ser um gesto combinado |
| AT02: mover e ler cartões pequenos | Coordenação motora ou baixa visão | Imprimir o quadro e os cartões em A3 |
| AT01: 8 minutos no papel | Ritmo de leitura | Dar mais tempo ou pedir só as perguntas 2, 3 e 4 |
| AT02: distinguir as três colunas do quadro | Daltonismo | Os nomes estão escritos nas colunas; nada depende só da cor |
| Muitos erros vermelhos de uma vez (AT03, passo 2) | Ansiedade | Avisar antes: "vão aparecer seis erros, e é o que a gente quer" |
| Trocar de arquivo muitas vezes (AT04, Parte C) | Atenção ou memória de trabalho | Deixar a lista de 7 passos do Material Teórico (seção 11) impressa ao lado; fazer uma classe de cada vez |
| Letra pequena no projetor | Baixa visão | Entregar o PDF dos slides antes |
| AT05: 73 minutos de trabalho individual | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo; combinar a Parte D para o início da Aula 5 |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - O status que não aceita texto livre é **integridade**. A ordem que não pula etapas é **robustez**.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - **Boas práticas:** um arquivo para cada classe. **Rastreabilidade:** o nome de quem fez o serviço.
- **Na indústria:** ordens de serviço, pedidos e máquinas têm situações com nome e com ordem certa (Material Teórico, seção 16).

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
| E1 | T+0 a T+12 | 12 | O caminho de hoje e a frase do semáforo (2); a prensa que sumiu da conta (4); pasta `BE\Aula04` (6) | Exposição dialogada |
| E2 | T+12 a T+33 | 21 | AT01, quem joga no gol? (13); o ajuste da Aula 3 (8) | Atividade prática; avaliação diagnóstica |
| E3 | T+33 a T+55 | 22 | AT02, o quadro de missões (15); lista fechada, dois motivos para recusar (7) | **Dinâmica de grupo**; exposição dialogada |
| E4 | T+55 a T+89 | 34 | Escrever, usar e mostrar a lista (7); AT03, a lista fechada (27) | Exposição dialogada; atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+89 a T+129 | 40 | Uma ficha dentro da outra, a hora certa, as gavetas e a demonstração do show (10); AT04, o quadro no código e nas gavetas (30) | Exposição dialogada; demonstração; atividade prática guiada |
| E6 | T+129 a T+207 | 78 | A ordem 102, o caminho da ordem e a correspondência com o treino (5); AT05, a ordem de serviço (73) | **Situação-problema**; atividade prática individual com mediação (desafio) |
| E7 | T+207 a T+225 | 18 | Quem fez o serviço? (6); resumo (3); semáforo (4); próxima aula e a BE-NP1a (5) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 12 + 21 + 22 + 34 + 40 + 78 + 18 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- retomada, ajuste e dinâmica, sem código novo (E2 e E3): 43 min;
- lista fechada, hora certa e gavetas, nos treinos (E4 e E5): 74 min;
- desafio: a ordem de serviço (E6): 78 min;
- abertura e fechamento (E1 e E7): 30 min.

### E1 — A prensa que sumiu da conta (T+0 a T+12, 12 min)

- **Docente:**
    - mostra o caminho do dia e retoma a frase do semáforo da Aula 3 com mais vermelhos (2 min);
    - mostra a tela em que a PRENSA-08 está em manutenção e o programa conta zero, e pergunta onde está o engano (4 min);
    - pede a pasta `BE\Aula04` com os arquivos da aula (6 min).
- **Alunos:** procuram a diferença entre os dois textos; criam a pasta e copiam os arquivos.
- **Recursos:** slides 1 a 5; `Codigo_Fonte`.
- **Resultado esperado:** a turma acha o til e a cedilha que faltaram e percebe que o programa não avisou.

### E2 — O que ficou da Aula 3 (T+12 a T+33, 21 min)

- **Docente:** aplica a **AT01** (8 min no papel e 5 na tela), conta as mãos e decide o que retomar; acompanha o ajuste individual da Aula 3 (8 min) e entrega o ponto de partida a quem precisa.
- **Alunos:** leem o programa sem executar, respondem, executam e corrigem com outra cor; fazem o ajuste pedido no próprio cadastro.
- **Recursos:** slides 6 a 10; caderno (AT01); `Codigo_Fonte/AT01_QuemJogaNoGol`; `Material_do_Docente/PontoDePartida_Aula3`; Critérios, seção 2; Material Teórico, seção 1.
- **Resultado esperado:** a turma explica por que a conta não bate e percebe que o construtor confere a camisa, mas aceita qualquer posição. Todos têm o cadastro da Aula 3 executando.

### E3 — O quadro de missões (T+33 a T+55, 22 min)

- **Docente:** forma os grupos, demonstra o primeiro pedido e acompanha as mesas sem dizer quantos são recusados (15 min). Depois dá nome às coisas: a lista fechada (4 min); o lugar que não existe e a hora errada (3 min).
- **Alunos:** cuidam do quadro, das regras ou dos pedidos e trocam de papel no meio; preenchem a tabela.
- **Recursos:** slides 11 a 15; `Atividades/Cartas_O_Quadro_de_Missoes_AT02.pdf`; caderno (AT02); Material Teórico, seções 2 e 8.
- **Resultado esperado:** os grupos recusam os pedidos 2, 4, 6 e 8 e separam os dois motivos.

### E4 — A lista fechada no código (T+55 a T+89, 34 min)

- **Docente:** mostra as partes da lista (3 min), onde ela entra na classe (2 min) e a diferença entre o nome no código e o texto na tela (2 min); conduz a **AT03** escrevendo junto (27 min: passos de 3, 8, 9, 4 e 3 min).
- **Alunos:** põem a "Batata" no time; escrevem a lista; trocam o tipo em três lugares e leem os seis erros; escolhem os valores; tentam sair da lista; criam uma posição nova.
- **Recursos:** slides 16 a 25; `Codigo_Fonte/AT03_ListaFechada` e `Exemplo_CopoDeAcai`; Material Teórico, seções 2 a 6 e 15.
- **Resultado esperado:** a tela mostra `No gol: 2`, e a posição "Batata" não passa mais.

### Intervalo (15 min, não letivo)

O slide 26 fica na tela.

### E5 — A hora certa e as gavetas (T+89 a T+129, 40 min)

- **Docente:** mostra uma ficha dentro da outra (3 min), o caminho do status (2 min) e o arquivo na gaveta (2 min); faz a **demonstração** do festival, num arquivo só e organizado (3 min); conduz a **AT04** (30 min: Parte A 5, Parte B 9, Parte C 16).
- **Alunos:** acham a missão que foi concluída sem começar; escrevem a recusa do `Concluir`; levam a primeira classe para a gaveta junto com o docente; fazem a segunda gaveta sozinhos.
- **Recursos:** slides 27 a 36; `Codigo_Fonte/AT04_QuadroDeMissoes` e `Exemplo_ShowOrganizado`; `Material_do_Docente/Demonstracao_ShowNumArquivoSo`; Material Teórico, seções 7 a 11.
- **Resultado esperado:** o projeto com as pastas `Personagens` e `Missoes`, e a mesma tela de antes.

### E6 — A ordem de serviço (T+129 a T+207, 78 min)

- **Docente:**
    - mostra a ordem 102 na planilha (2 min), o caminho da ordem (2 min) e a correspondência com o treino (1 min);
    - acompanha a **AT05**, indica a AT07 a quem travar e confere V1 a V6 (73 min: Parte A 6, Parte B 14, Parte C 13, Parte D 24, Parte E 16).
- **Alunos:** escolhem o tipo de cada dado; trocam o status da máquina por uma lista; levam a máquina para a gaveta; criam a ordem de serviço; testam os casos 10 a 14; gravam três commits e enviam.
- **Recursos:** slides 37 a 48; o projeto `BE\SA1_CadastroDaOficina` do aluno; `Codigo_Fonte/Exemplo_ShowOrganizado` e `AT05_BlocoDasOrdens.txt`; Material Teórico, seções 6 a 12 e 15; Guia do Git, seções 20 e 23; AT06; AT07.
- **Resultado esperado:** a maioria mostra as três ordens na tela, com quatro recusas e um aceite na tabela, e grava três commits. Quem parar na Parte C já tem o status em lista fechada e a máquina na própria gaveta.

### E7 — Fechamento (T+207 a T+225, 18 min)

- **Docente:** conduz a conversa sobre o nome na ordem de serviço (6 min); faz o resumo com a turma completando (3 min); aplica o semáforo e recolhe (4 min); apresenta a Aula 5 e lembra a BE-NP1a (5 min).
- **Alunos:** dizem por que o nome precisa ser verdadeiro; completam o resumo; marcam o semáforo; anotam o que trazer.
- **Recursos:** slides 49 a 52; caderno (semáforo); Material Teórico, seções 13, 16 e 17.
- **Resultado esperado:** a turma diz que o programa garante que há um nome, e que a verdade do nome depende das pessoas. Todos anotaram que o projeto e o desenho da BE-NP1a são para a Aula 5.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 18 seções curtas:

1. onde paramos: a prensa que sumiu da conta;
2. texto aceita tudo; a lista fechada, não;
3. escrever a lista;
4. usar a lista;
5. fora da lista, o programa nem começa;
6. o nome no código, o texto na tela;
7. uma ficha dentro da outra;
8. o valor serve, mas a hora está errada;
9. um arquivo para cada classe;
10. o endereço, o using e o public;
11. levar uma classe para a gaveta, no Visual Studio;
12. a oficina;
13. o nome que ficou registrado;
14. código limpo nas listas e nas gavetas;
15. erros comuns, com os testes reais;
16. indústria;
17. resumo e palavras novas;
18. verificação.

As saídas do console são as das execuções reais. As três telas do Visual Studio são capturas reais.

**Apresentação:** `Apresentacao.pptx`, 52 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem as respostas das atividades nem o código pronto da AT05: isso fica nas anotações e no gabarito.

**Guias das ferramentas:** os mesmos de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança. O passo a passo novo, criar uma pasta e uma classe, está na seção 11 do Material Teórico.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10. |
| Como criar o projeto | Os dois projetos já vêm prontos: `Material_do_Docente/Demonstracao_ShowNumArquivoSo` e `Codigo_Fonte/Exemplo_ShowOrganizado`. O docente copia as pastas para o computador do projetor e abre cada um numa janela (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 3, E5 ("Demonstração — O festival num arquivo só"). |
| Código-fonte completo | Nas duas pastas. O programa é o mesmo; muda só onde cada parte está. |
| Explicação do código | O festival tem bandas e shows. Num projeto, tudo está no `Program.cs`. No outro, há uma pasta para as bandas e outra para os shows, com um arquivo para cada classe e para a lista. |
| Resultado esperado | A turma diz que a tela é igual e que, no segundo, dá para achar a classe pelo nome do arquivo. |
| Exemplos de entrada e saída | O programa não pede nada pelo teclado. A tela, igual nos dois, está abaixo. |
| Possíveis erros e correção | Faltar um `using`: CS0246. Na demonstração, apague a primeira linha do `Program.cs` organizado e mostre o erro. Os outros erros da aula estão no Material Teórico, seção 15, e no Gabarito, seção 8. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

A lista fechada, no próprio arquivo:

```csharp
namespace Exemplo_ShowOrganizado.Shows
{
    public enum StatusDoShow
    {
        Marcado,
        NoPalco,
        Encerrado
    }
}
```

Execução real, igual nos dois projetos:

```text
19h - Nota Sete (samba): Encerrado
21h - Os Parafusos (rock): No palco
23h - Nota Sete (samba): Marcado
```

**Validação técnica:**

- 81 programas da aula foram testados com o .NET SDK 10.0.100 em 25/12/2026: os exemplos, os pontos de partida, a demonstração, os passos da AT03, as partes da AT04 e da AT05, os casos 10 a 14, as soluções e as versões com erro, que estão no Gabarito.
- 51 compilaram e se comportaram como previsto, inclusive os que param com a recusa, de propósito. Os outros 30 não compilam, também de propósito: são as mensagens que o aluno vai ver.
- O roteiro de Git da AT05 (os três commits de hoje, depois dos seis das Aulas 1 a 3, e o envio) foi executado com o Git 2.51.2 (`_fontes/codigo_be_a004.py testar`). O envio foi feito para um repositório **no próprio computador**.
- As telas do material foram comparadas, linha por linha, com as execuções (`_fontes/confere_textos_be.py`).
- Os erros CS0117 e CS0246 e o projeto organizado em pastas foram vistos no Visual Studio, em 25/12/2026.

**Não testado:**

- a edição Community do Visual Studio (as telas são da Enterprise);
- os menus **Adicionar > Nova Pasta** e **Adicionar > Classe...**, que não foram clicados nesta conferência. O modelo do arquivo que eles criam (`namespace` e `public class`) foi lido nos arquivos do Visual Studio instalado;
- o envio **deste** projeto ao GitHub, com a conta de um aluno (o mesmo procedimento foi testado no GitHub na Aula 15 de Lógica);
- a impressão e o recorte do quadro e dos cartões.

**Pendente (PEN-05):** conferir no laboratório o Visual Studio com o .NET 10, **com a criação de uma pasta e de uma classe**, o Git e o acesso ao GitHub, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_004.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação e retomada: quem joga no gol? (papel e Visual Studio) | 13 min |
| AT02 | Em equipe: a dinâmica "O quadro de missões" (quadro, cartões, regras e pedidos) | 15 min |
| AT03 | Prática guiada: a lista fechada (Visual Studio) | 27 min |
| AT04 | Prática guiada: o quadro de missões, no código e nas gavetas (Visual Studio) | 30 min |
| AT05 | **Desafio profissional da SA1:** a ordem de serviço (Visual Studio, Terminal e GitHub) | 73 min |
| AT06 | Complementar, para quem terminar a AT05 antes: a Lia em dois lugares | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com as telas esperadas | 73 min, no lugar do enunciado da AT05 |

A BE-NP1a, entregue na Aula 3, continua em andamento fora da aula. A devolutiva é na Aula 5.

Anexos:

- a pasta `Codigo_Fonte/` (2 exemplos, 4 pontos de partida e o bloco das ordens, para copiar e colar);
- `Atividades/Cartas_O_Quadro_de_Missoes_AT02.pdf`, 3 páginas: o quadro, os cartões com as regras e os pedidos;
- as tabelas da AT01 à AT05, a tabela de testes, o registro de decisões e a página do semáforo, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_004.md`. A avaliação é **formativa**, como está na linha BE-A004 do plano de ensino. O resultado de cada critério da SA1 é registrado na Aula 6.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| O que ficou da Aula 3 | Diagnóstica, sem nota (MSEP p. 125 e 152) | Folha da AT01 e contagem das mãos | As respostas escritas antes de executar |
| As duas classes do cadastro (BE-CT01), **primeira verificação completa** do BE-SA1-CR01 | Formativa | Lista V1 a V6 (MSEP p. 129-133), itens V1 a V3 | A tabela da Parte A, o código e a explicação do aluno |
| O status protegido (BE-CT01), **segunda verificação** do BE-SA1-CR02 | Formativa | Lista V1 a V6, item V4 | Os casos 10 a 14 |
| O lugar e a hora (BE-CT01) | Formativa | Tabela da AT02 | Os quatro pedidos recusados, separados por motivo |
| Organização e código limpo (BE-CT03), BE-SA1-CR04 | Formativa, **sem nível hoje** | Item V5 e ficha de observação (MSEP p. 127) | As pastas, um arquivo para cada classe, o texto num lugar só |
| Versionamento (retomada de Lógica) | Formativa | Lista V1 a V6, item V6 | `git log --oneline` com os três commits de hoje; repositório privado atualizado |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página do semáforo no caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 25/12/2026)

1. **`enum` com um método `DescreverStatus`** para o texto com acento. Os valores ficam sem acento e sem espaço, e a tela fica em português correto. É só `if` e `else`, que a turma já usa.
2. **`InvalidOperationException` para a hora errada,** ao lado da `ArgumentException` para o valor que não serve. São os dois avisos indicados na documentação do C\#. Quem usar a mesma para tudo também atende.
3. **O caminho da ordem é Aberta, Em andamento, Concluída,** com o técnico obrigatório para começar. É a falha contada na BE-SA1 (seção 9): "uma ordem foi dada como concluída sem que ninguém soubesse quem fez o serviço".
4. **A ordem 102 foi "reaberta" na história** e aparece Em andamento, com um técnico. É dado fictício, para a turma ver os três status na mesma tela.
5. **Pasta e `namespace` com o mesmo nome,** no formato que o Visual Studio escreve sozinho, com chaves. A forma curta, sem chaves, fica para quando aparecer num projeto pronto.
6. **As classes novas começam com `public`.** Sem isso, a gaveta vizinha não enxerga, e o erro é difícil de ler.
7. **O número da ordem e o serviço não têm conferência.** Nenhum documento da oficina diz qual é a regra. Quem propuser é bem-vindo.
8. **O técnico é um texto.** Uma classe `Tecnico` seria mais um conceito no mesmo dia. A pergunta pode ficar no quadro.
9. **A ordem e o status da máquina não conversam ainda.** A AT06, complementar, mostra como uma ficha pede licença à outra.
10. **Os relacionamentos ganham nome só na Aula 5,** com o diagrama de classes (conhecimento 4.8). Hoje a turma diz "uma ficha dentro da outra".
11. **O programa principal das ordens é entregue pronto,** num arquivo de texto. O trabalho do dia é a classe, e não o alinhamento da tabela na tela.
12. **Nenhum critério da SA1 é fechado hoje** e BE-CT03 fica sem nível.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (quadro, cartões, arquivos, teste no laboratório);
    - o passo a passo de cada atividade;
    - a demonstração ao vivo e os erros que vão aparecer;
    - os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_004.md` — respostas de todas as atividades, com as saídas reais, a tabela de testes preenchida e as versões com erro testadas.
- `Gabaritos/Codigo/` — as soluções da AT03 à AT06 (`SA1_CadastroDaOficina_aula04` é a da AT05).
- `Demonstracao_ShowNumArquivoSo` — o projeto da demonstração da E5.
- `PontoDePartida_Aula3/SA1_CadastroDaOficina` — o cadastro como ficou na Aula 3, para quem está sem o projeto.
- `../Avaliacao/` — critérios e instrumentos da aula (retomada, lista V1 a V6, observação do código limpo, registro).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A004 do plano de ensino aprovado: BE-CT01 e BE-CT03 (PC p. 48); 4.2 e 4.3 (PC p. 49); 4.7 (PC p. 50). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Situação-problema (p. 116), estratégias (p. 121), avaliação (p. 125, 127 e 129-133), estratégia desafiadora (p. 137), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 49-50). |
| O tempo das atividades é realista? | Em princípio sim. Risco: a Parte C da AT04 (a primeira vez que a turma cria pastas e classes pelo menu) e a Parte D da AT05 (a classe nova, 24 min). A AT07 traz o começo pronto; a Parte D pode ser terminada no início da Aula 5. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 2 programas de exemplo, 6 figuras e 3 telas do Visual Studio. |
| Existem exemplos práticos? | Sim: time de futebol, missões de videogame, açaí e festival de música. Todos executados. |
| Existem atividades contextualizadas? | Sim: o time, o quadro de missões e a oficina da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a primeira verificação completa do BE-SA1-CR01, a segunda do CR02, com a lista V1 a V6, e a terceira observação do CR04. |
| Existem instrumentos de avaliação? | Sim: folha da retomada com tabela de decisão, lista de verificação, tabela de testes, ficha de observação, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 25/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: a ideia aparece em papel antes do código; dois treinos com a mesma forma do desafio; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: resolve o problema que ficou no fim da Aula 3 (o status ainda era texto) e continua o mesmo projeto. |
| Está registrada no cronograma? | Sim, BE-A004 no cronograma mestre (ENC-0080, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 25/12/2026 | Primeira versão completa, enviada para validação. Feita no molde das aulas aprovadas, por orientação do docente. |
| v0.1 | 25/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
