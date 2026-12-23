# LOG-A010 — Laço for, contadores e acumuladores: a Etapa 1 do Monitor de Turno

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 23/12/2026 · **Validação:** aprovada pelo docente responsável em 23/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
>
> **Base:**
>
> - Plano de ensino de LOG v0.2, aprovado em 15/12/2026.
> - LOG-SA3, aprovada em 15/12/2026.
> - Aulas 1 a 9 aprovadas (de 17/12 a 22/12/2026).
> - Verificação de LOG com o Plano de Curso, de 23/12/2026: a partir desta aula, o plano traz os campos **Educação para o Trabalho** e **Adequações**.
>
> **Formato autorizado pelo docente em 22/12/2026 ("Pode começar"):**
>
> - o `for` nasce do `while`: **as mesmas três peças, na mesma linha**;
> - contador e acumulador primeiro num **jogo com cartões**, e depois no Visual Studio;
> - treino com **esporte e videogame**; depois, a prensa P-07;
> - a Etapa 1 é **individual**, no repositório de cada aluno, e entra no **portfólio**.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A010 |
| Número da aula | 10 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 12/04/2027 (segunda-feira) no cronograma mestre (ENC-0048). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 37,5 h de 75 h (50 %) |
| Tema | Laço `for`, contadores e acumuladores — Etapa 1 |
| Situação de aprendizagem | LOG-SA3 — Monitor de turno: histórico de leituras das prensas. **Aula 2 de 8 da SA** (Aulas 9 a 16): entrega da Etapa 1 (LOG-SA3, seções 10 e 13). |
| Pré-requisitos | Aula 4: operações, média e divisão de inteiros. Aula 7: `if / else if / else` e a faixa do sensor. Aula 9: o laço `while` e o menu do Monitor de Turno. |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; draw.io no navegador; Git para Windows e Terminal do Windows (PowerShell); cartões de papel, 3 por equipe; os quadros dos grupos da Aula 9; caderno impresso; folha do portfólio. A confirmação dos softwares do laboratório com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **escolher** entre `for` e `while`, perguntando se sabe antes quantas vezes vai repetir;
- **escrever um laço `for`** em C#, para a frente e para trás, com as três peças na mesma linha;
- **contar e somar** durante a repetição, com um contador e um acumulador;
- **calcular a média** depois do laço e **achar a máxima e a mínima** de uma sequência;
- **validar a entrada**: recusar um valor impossível e perguntar de novo, sem que ele entre na conta;
- **entregar a Etapa 1 do Monitor de Turno**: registrar as leituras, mostrar o resumo do turno e gravar o commit da etapa.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB03 | Criar estruturas de repetição para executar um conjunto de instruções várias vezes | PC p. 29 | O `for` em todas as atividades; o `while` dentro do `for` na AT05 e na AT06 |
| LOG-CB06 | Utilizar operadores aritméticos para realizar cálculos em expressões numéricas | PC p. 29 | Contar, somar e calcular a média: AT02, AT03, AT05 e AT06 |

São as duas capacidades da linha LOG-A010 do plano de ensino aprovado. São retomadas, sem conteúdo novo:

- LOG-CB04 — Representar algoritmos por meio de fluxogramas, seguindo as convenções de símbolos e conexões (PC p. 29): o losango com a seta que volta, agora com a caixa que soma 1;
- LOG-CB08 — Utilizar estruturas condicionais para executar instruções com base em uma condição (PC p. 29): o `if` do contador, do recorde e do aviso sem leituras;
- LOG-CB14 (PC p. 30): o commit da Etapa 1 no repositório da SA3.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 3.5 | Laços de repetição | PC p. 29 | Desenvolvido: escolher o laço; um laço dentro do outro; o que nasce antes e o que nasce dentro |
| 3.5.1 | Contador (for) | PC p. 30 | Desenvolvido: a forma do `for`, a contagem para a frente e para trás, o contador e o acumulador |

**Fora do recorte de hoje:** 3.6 Vetores, que é da Aula 11. O programa **não guarda as leituras uma a uma**: guarda a quantidade, a soma, a máxima e a mínima. O `foreach`, o `break` e o `continue` não aparecem na ementa e não são ensinados.

### Capacidades socioemocionais

**LOG-CS04 — Demonstrar autonomia** (PC p. 30), capacidade socioemocional da SA3.

- Critério gradual LOG-SA3-CR06: "Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis)."
- **Hoje: segunda observação, sem nível.** O aluno usa um exemplo resolvido (as notas do skate) para resolver um problema parecido, sozinho, e preenche o registro de decisões da AT05.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Raciocínio Lógico e Análise de Dados | A média, a máxima e a mínima do turno. Na E6, a pergunta "e se a média for boa, mas a máxima passar do limite? A prensa está bem?" |
| Planejamento e Organização do Trabalho | O quadro da SA3 (E1 e E7) e o desafio em cinco partes, com teste no fim de cada uma |
| Relações Socioprofissionais | O jogo em equipe, em que cada pessoa cuida de uma parte e o resultado depende de todas (AT02) |

O tema Cidadania e Ética está proposto para as Aulas 13, 15 e 18.

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: cartões levantados ao sinal | Movimento das mãos, visão ou audição | Deixar o cartão na mesa ou responder falando; dar o sinal com a voz e com a mão; escrever os cartões com letra grande |
| AT01: ligar as caixas no draw.io | Coordenação motora | Trabalhar em dupla ou desenhar as setas na folha impressa com as caixas |
| Verde e vermelho no `git status` | Daltonismo | Ler o texto que acompanha a cor: `Changes not staged` e `Changes to be committed` |
| Letra pequena no projetor e no Visual Studio | Baixa visão | Entregar o PDF dos slides antes; aumentar o zoom do editor (Ctrl + roda do mouse) |
| AT05: 70 minutos de trabalho individual | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo; combinar a entrega para o início da Aula 11 |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - A recusa de valores impossíveis é um cuidado de **robustez** e de **integridade**: o dado errado não entra na conta.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - Hoje entra o **versionamento** de uma etapa pronta e testada.
- **Objetivo da UC** (PC p. 29): "desenvolver algoritmos, por meio de lógica de programação e versionamento, para resolução de problemas".
- **Na indústria:** contadores de produção, medidores que acumulam consumo e relatórios de turno com média, máxima e mínima (Material Teórico, seção 12).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 29-30 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Projeto: etapas, entregas e prazos espaçados, acompanhamento | MSEP p. 118 |
| Exposição dialogada, atividade prática, trabalho em grupo | MSEP p. 121 |
| Gameficação: o jogo "o placar vivo" (AT02) | MSEP p. 123 |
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
| E1 | T+0 a T+15 | 15 | A frase com mais vermelhos da Aula 9 (5); o quadro da SA3 (6); pasta `LOG\Aula10` e arquivos (4) | Feedback coletivo |
| E2 | T+15 a T+55 | 40 | Sei antes quantas vezes? (4); o fluxograma que soma 1 (3); AT01, a contagem da largada, no papel e no draw.io (13); a forma do `for` (3); demonstração do aquecimento no Visual Studio (10); AT01, parte C (7) | Exposição dialogada com demonstração; atividade prática |
| E3 | T+55 a T+75 | 20 | AT02, o jogo "o placar vivo": contador e acumulador (20) | **Gameficação** (trabalho em grupo) |
| E4 | T+75 a T+105 | 30 | AT03, o campeonato: contar, somar e calcular a média (30) | Atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+105 a T+130 | 25 | AT04, o recorde do videogame: o maior valor (25) | Atividade prática guiada |
| E6 | T+130 a T+210 | 80 | O que o Monitor faz hoje (3); a leitura que insiste: as notas do skate (7); AT05, a Etapa 1 (70) | Projeto; atividade prática individual com mediação (desafio) |
| E7 | T+210 a T+225 | 15 | Folha do portfólio (5); quadro (3); semáforo (4); próxima aula (3) | Portfólio; autoavaliação |

**Conferência do tempo:** 15 + 40 + 20 + 30 + 25 + 80 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- laço `for`, contador, acumulador e maior valor nos treinos (E2 a E5): 115 min;
- projeto: a Etapa 1 (E6): 80 min;
- retomada e fechamento (E1 e E7): 30 min.

### E1 — Retomada e quadro da SA3 (T+0 a T+15, 15 min)

- **Docente:**
    - retoma a frase do semáforo da Aula 9 com mais vermelhos, com as três peças do laço no quadro (5 min);
    - pede que os grupos movam os cartões do menu para Feito e escrevam de 3 a 5 cartões novos da Etapa 1 (6 min);
    - pede a pasta `LOG\Aula10` com os arquivos da aula; quem não tem o menu funcionando recebe o ponto de partida (4 min).
- **Alunos:** respondem à retomada; atualizam o quadro; criam a pasta e copiam os arquivos.
- **Recursos:** slides 1 a 6; quadros da Aula 9; `Material_do_Docente/PontoDePartida_Menu`.
- **Resultado esperado:** o quadro mostra as tarefas da Etapa 1, e todos têm um Monitor de Turno com o menu funcionando.

### E2 — Do `while` ao `for` (T+15 a T+55, 40 min)

- **Docente:**
    - pergunta, para seis situações, "sei antes quantas vezes?" (4 min);
    - mostra o fluxograma do aquecimento e a caixa que soma 1 (3 min);
    - conduz a **AT01**, partes A e B (13 min: papel 5, draw.io 8);
    - mostra a forma do `for` (3 min);
    - **demonstra** no Visual Studio, com o `Demonstracao_Aquecimento`: marca as três peças do `while` e junta as três numa linha (10 min);
    - acompanha a AT01, parte C: a contagem da largada com `for` (7 min).
- **Alunos:** escolhem `for` ou `while`; preenchem a tabela; ligam as caixas; reescrevem o laço da largada.
- **Recursos:** slides 7 a 17; `Atividades/drawio/`; `Material_do_Docente/Demonstracao_Aquecimento`; `Codigo_Fonte/AT01_ContagemDaLargada`; Guia do draw.io, seção 14; Material Teórico, seções 2 a 4.
- **Resultado esperado:** a maioria escreve `for (int segundo = 5; segundo >= 1; segundo--)` e explica por que a pergunta mudou de lado.

### E3 — Jogo: o placar vivo (T+55 a T+75, 20 min)

- **Docente:** explica contador e acumulador e as regras (3 min); conduz a rodada 1 como treino e as rodadas 2 a 5 valendo pontos (15 min); fecha com o que cada rodada mostrou (2 min).
- **Alunos:** em equipes de 4, cada um cuida de um cartão e atualiza o valor a cada jogo, seguindo a linha do programa.
- **Recursos:** slides 18 a 26; 3 cartões por equipe; caderno (AT02); placar no quadro.
- **Resultado esperado:** a maioria das equipes faz pelo menos 5 dos 8 pontos e explica a rodada 3 (contador fora do `if`) e a rodada 5 (`total = gols`).

### E4 — O campeonato (T+75 a T+105, 30 min)

- **Docente:** conduz a **AT03** fazendo junto: executar o ponto de partida (4 min); escrever o `for` em volta das linhas que já existem (8 min); criar o contador e o acumulador (8 min); calcular a média, primeiro com `/ 4` e depois com `/ 4.0` (5 min); zerar o total dentro do laço, de propósito, e corrigir (5 min).
- **Alunos:** fazem a AT03 passo a passo e comparam cada resultado com a conta feita de cabeça.
- **Recursos:** slides 27 a 32; `Codigo_Fonte/AT03_Campeonato`; Material Teórico, seções 5 a 7.
- **Resultado esperado:** 2 vitórias, 10 gols e média 2,5; a maioria explica por que o total virou 5 no erro de propósito.

### Intervalo (15 min, não letivo)

O slide 33 fica na tela.

### E5 — O recorde do videogame (T+105 a T+130, 25 min)

- **Docente:** mostra a melhor marca do salto em distância e conduz a **AT04**: papel (6 min); executar o ponto de partida (4 min); escrever o recorde (8 min); testar (4 min); "e a pior partida?" (3 min).
- **Alunos:** preenchem a tabela do recorde; escrevem o `if`; testam com as duas sequências; respondem à pergunta da pior partida.
- **Recursos:** slides 34 a 38; `Codigo_Fonte/AT04_RecordeDoVideogame`; `Codigo_Fonte/Exemplo_SaltoEmDistancia`; Material Teórico, seção 8.
- **Resultado esperado:** recordes 2500 e 3000 nos dois testes. A resposta da pior partida fica registrada, sem correção pelo docente: ela é usada na AT05.

### E6 — A Etapa 1 do Monitor de Turno (T+130 a T+210, 80 min)

- **Docente:**
    - mostra a tela esperada e pergunta: "e se a média for boa, mas a máxima passar do limite? A prensa está bem?" (3 min);
    - apresenta o exemplo das notas do skate e a correspondência com o Monitor (7 min);
    - acompanha a **AT05**, conferindo P1 a P6 quando o aluno chama e indicando a AT07 a quem travar (70 min: Parte A 8, Parte B 20, Parte C 15, Parte D 14, Parte E 8, conferência 5).
- **Alunos:** completam as opções 1 e 2, uma parte de cada vez; fazem os cinco testes; gravam o commit da Etapa 1; preenchem o registro de decisões.
- **Recursos:** slides 39 a 47; `Codigo_Fonte/Exemplo_NotasDoSkate`; Material Teórico, seções 9 a 11; Guia do Git, seção 20; AT06; AT07.
- **Resultado esperado:** a maioria chega à Parte E, com os cinco testes certos e 2 commits no repositório da SA3.

### E7 — Portfólio e fechamento (T+210 a T+225, 15 min)

- **Docente:**
    - entrega a folha do portfólio, pede o preenchimento da Etapa 1 e recolhe (5 min);
    - pede que os grupos atualizem o quadro (3 min);
    - aplica o semáforo (4 min);
    - apresenta a Aula 11: vetores, para guardar todas as leituras (3 min).
- **Alunos:** escrevem o que funciona e o que aprenderam; movem os cartões; marcam o semáforo.
- **Recursos:** slides 48 a 51; `Avaliacao/Portfolio_SA3`; quadros; caderno (semáforo).
- **Resultado esperado:** uma folha do portfólio por aluno, com a Etapa 1 preenchida; o semáforo recolhido.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 15 seções curtas:

1. retomada;
2. sei antes quantas vezes?;
3. o laço `for`, a partir do `while`;
4. contar para trás;
5. o contador e o acumulador, com o exemplo resolvido dos gols do craque;
6. a média e a divisão de inteiros;
7. onde a variável nasce;
8. o maior valor, com o exemplo resolvido do salto em distância;
9. a leitura que insiste, com o exemplo resolvido das notas do skate;
10. a Etapa 1 do Monitor de Turno;
11. erros comuns, com os testes reais;
12. indústria;
13. resumo;
14. palavras novas;
15. verificação.

O material **não** resolve a mínima: a seção 8 deixa a pergunta para o aluno. Os fluxogramas são arquivos reais do draw.io, exportados como imagem. As saídas do console são as das execuções reais.

**Guia da ferramenta (seção nova, acrescentada no fim, sem mudar as anteriores):**

- `../Ferramentas/Guia_Git.md`, seção 20: o commit que fecha a Etapa 1, com 2 telas reais do Terminal.

**Apresentação:** `Apresentacao.pptx`, 51 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem as respostas das atividades nem o código pronto da AT05: isso fica nas anotações e no gabarito.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10. |
| Como criar o projeto | O projeto da demonstração já vem pronto: `Material_do_Docente/Demonstracao_Aquecimento`. O docente copia a pasta para `LOG\Demonstracao` e abre o projeto (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 3, E2 ("Demonstração — O aquecimento"). |
| Código-fonte completo | Abaixo. Os exemplos prontos estão em `Codigo_Fonte/Exemplo_AquecimentoComWhile` e `Codigo_Fonte/Exemplo_AquecimentoComFor` (Material Teórico, seção 3). |
| Explicação do código | As três peças do `while` estão em três linhas. O `for` leva as três para a primeira linha, na ordem: valor de antes, pergunta, mudança. O que se repete não muda. |
| Resultado esperado | A mesma tela nas duas versões: as voltas 1 a 5 e "Aquecimento completo!". |
| Exemplos de entrada e saída | Abaixo: as execuções reais. O programa não lê nada do teclado. |
| Possíveis erros e correção | Vírgulas no lugar de ponto e vírgula (CS1002), o `;` depois do `)` (CS0642 e CS0103), a pergunta para o lado errado (nenhuma volta) e `volta--` (nunca para). Todos testados: Material Teórico, seção 11; Gabarito, seção 8. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade, com telas reais. |

Código do ponto de partida (`Demonstracao_Aquecimento/Program.cs`), sem os comentários:

```csharp
int volta = 1;

while (volta <= 5)
{
    Console.WriteLine($"Volta {volta} de 5");
    volta = volta + 1;
}

Console.WriteLine("Aquecimento completo!");
```

Depois da demonstração (o mesmo código de `Codigo_Fonte/Exemplo_AquecimentoComFor`):

```csharp
for (int volta = 1; volta <= 5; volta++)
{
    Console.WriteLine($"Volta {volta} de 5");
}

Console.WriteLine("Aquecimento completo!");
```

Execuções reais:

| Versão | O que aparece |
|---|---|
| Com o `while` | Volta 1 a Volta 5 e "Aquecimento completo!" |
| Com o `for` | A mesma tela |
| Com `volta >= 5` | Só "Aquecimento completo!" |
| Com `volta--` | Volta 1, 0, -1, -2... sem parar |

**Validação técnica:**

- 44 programas da aula foram testados com o .NET SDK 10.0.100 em 23/12/2026: os exemplos, os pontos de partida, a demonstração, os programas das 5 rodadas da AT02, as partes da AT05, as soluções e as versões com erro, que estão no Gabarito.
- 41 compilaram com 0 erros e deram o resultado esperado. Os outros 3 não compilam de propósito: as vírgulas no `for` (CS1002), o `;` depois do `for` (CS0103, com o aviso CS0642) e o total criado dentro do laço (CS0103). São as mensagens que o aluno vai ver.
- O programa que nunca para foi executado por alguns segundos e encerrado pelo teste.
- O roteiro de Git da AT05 (o segundo commit) foi executado com o Git 2.51.2 (`_fontes/codigo_a010.py testar`).
- As telas do Terminal e do editor do Visual Studio são capturas reais.

**Não testado:**

- o botão Parar Depuração com o programa que nunca para, dentro do Visual Studio (a tela dos botões é a da Aula 7);
- a edição Community do Visual Studio (as telas são da Enterprise).

**Pendente (PEN-05):** conferir no laboratório a edição Community do Visual Studio e a versão do draw.io, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_010.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação: a contagem da largada (papel, draw.io e Visual Studio) | 20 min |
| AT02 | Fixação com gameficação: o jogo "o placar vivo" (equipes, com cartões) | 20 min |
| AT03 | Prática guiada: o campeonato, com contador, acumulador e média (Visual Studio) | 30 min |
| AT04 | Prática guiada: o recorde do videogame (papel e Visual Studio) | 25 min |
| AT05 | **Desafio profissional da SA3:** a Etapa 1 do Monitor de Turno (Visual Studio e Terminal) | 70 min |
| AT06 | Complementar, para quem terminar a AT05 antes: a disputa de pênaltis | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com as telas esperadas | 70 min, no lugar do enunciado da AT05 |

Anexos:

- a pasta `Codigo_Fonte/` (5 exemplos resolvidos e os pontos de partida da AT01, da AT03 e da AT04);
- a pasta `Atividades/drawio/` (os 2 fluxogramas dos exemplos e as caixas da AT01);
- as tabelas da AT01 a AT05, o registro de decisões e a página do semáforo, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_010.md`. A avaliação é **formativa, no portfólio** (plano de ensino, linha LOG-A010: "Formativa (portfólio, etapa 1)"). O resultado final de cada critério da SA3 é registrado na Aula 16.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Etapa 1 (LOG-CB03, CB06), primeira verificação do LOG-SA3-CR01 | Formativa | Lista P1 a P6 (MSEP p. 129-133), itens P1 a P5, e **portfólio** (MSEP p. 128) | O programa executando os testes 1 a 5 |
| Versionamento da etapa (LOG-CB14), preparação do LOG-SA3-CR05 | Formativa | Lista P1 a P6, item P6 | `git log --oneline` com 2 commits; `git status` |
| Jogo "o placar vivo" (LOG-CB03, CB06) | Formativa, gameficação (MSEP p. 123) | Placar e tabela de respostas; o placar não vira nota | Cartões e explicações das equipes |
| Autonomia (LOG-CS04), LOG-SA3-CR06 | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127) | O registro de decisões da AT05 |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página do semáforo no caderno |
| AT01, AT03, AT04 e AT06 | Formativa por observação | Contagem no roteiro do docente | Tabelas, fluxograma e programas |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 23/12/2026)

1. **O resumo do turno entra na Etapa 1.** A LOG-SA3 (seção 13) pede "menu e validação de entrada com while e for". A linha LOG-A010 do plano de ensino pede "calcular média, máxima e mínima de leituras digitadas". A Etapa 1 junta os dois. O LOG-SA3-CR02 continua para a Aula 12, com vetor e matriz.
2. **As leituras não ficam guardadas uma a uma.** O programa guarda a quantidade, a soma, a máxima e a mínima. É o motivo para aprender vetores na Aula 11.
3. **Só a temperatura entra hoje**, na faixa fictícia do sensor da Aula 7 (0 a 150 °C). A vibração e as outras máquinas entram na Etapa 2.
4. **A variável do laço tem nome:** `volta`, `jogo`, `leitura`. O nome `i` aparece na Aula 11, junto com a posição do vetor.
5. **`x++` e `x--` só na primeira linha do `for`.** No corpo do programa, o contador é escrito `x = x + 1`, para ficar igual ao acumulador.
6. **A máxima começa em 0, e a mínima, em 150**, os limites do sensor. A mínima não é ensinada: o aluno decide a partir da pergunta da AT04.
7. **Registrar de novo é começar de novo:** a opção 1 zera as contas. O programa não soma um turno com o outro.
8. **A quantidade de leituras não tem recusa.** Com 0 ou número negativo, o resumo mostra "Nenhuma leitura registrada.".
9. **A folha do portfólio é uma por aluno, para as quatro etapas**, com "atende" ou "ainda não" por etapa. A devolutiva da Etapa 1 é entregue no início da Aula 11, antes da etapa seguinte (LOG-SA3, seção 18).
10. **LOG-CS04 sem nível hoje:** só anotações, a partir do registro de decisões.
11. **O placar da AT02 não vira nota nem menção.**
12. **Campos novos no plano:** Educação para o Trabalho e Adequações (PC p. 28).
13. **Casos de dúvida da lista P1 a P6** (Critérios, seção 2): leitura copiada várias vezes, sem laço, não atende P1; valor recusado que entra na soma não atende P2.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (cartões, quadros, portfólio, pontos de partida);
    - o passo a passo de cada atividade, com telas reais;
    - a demonstração ao vivo e os erros que vão aparecer;
    - os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_010.md` — respostas de todas as atividades, com as saídas reais e as versões com erro testadas.
- `Gabaritos/Codigo/` — as soluções da AT01, da AT03, da AT04, da AT05 (`SA3_MonitorDeTurno_aula10`) e da AT06.
- `Gabaritos/drawio/` e `Gabaritos/img/` — os fluxogramas das soluções da AT01, da AT03 e da AT05.
- `Demonstracao_Aquecimento` — o projeto da demonstração da E2.
- `PontoDePartida_Menu` — o menu da Aula 9 pronto, para quem chegar sem ele.
- `../Avaliacao/` — critérios e instrumentos da aula (lista P1 a P6, observação da autonomia, registro) e a folha do portfólio da SA3.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha LOG-A010 do plano de ensino aprovado: LOG-CB03 e CB06 (PC p. 29); socioemocional LOG-CS04 (PC p. 30); 3.5 e 3.5.1 (PC p. 29-30). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Projeto (p. 118), estratégias (p. 121), gameficação (p. 123), avaliação (p. 125, 127-133), portfólio (p. 128), plano de aula (p. 143), mediação (p. 152), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 29-30). |
| O tempo das atividades é realista? | Em princípio sim. Risco: a AT05, com cinco partes em 70 min. As partes A a C já são uma entrega que funciona; a D e a E podem ser terminadas no início da Aula 11. A AT07 traz as telas esperadas. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 5 exemplos resolvidos, os testes de mesa do contador, do acumulador e do maior valor, e a seção nova do Guia do Git. |
| Existem exemplos práticos? | Sim: aquecimento, gols do craque, salto em distância, notas do skate, campeonato de futsal e disputa de pênaltis (esporte); a contagem da largada e o recorde (videogame). Todos executados. |
| Existem atividades contextualizadas? | Sim: jogos, futsal da escola e o Monitor de Turno da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 23/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a lista P1 a P6, ligada aos LOG-SA3-CR01 e CR05; a observação do LOG-SA3-CR06. |
| Existem instrumentos de avaliação? | Sim: lista de verificação, portfólio, placar do jogo, ficha de observação, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 23/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: o `for` nasce do `while` que a turma já conhece; papel e jogo antes do código; uma parte de cada vez no desafio; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: a média e a divisão de inteiros da Aula 4, a faixa do sensor da Aula 7 e o menu da Aula 9. |
| Está registrada no cronograma? | Sim, LOG-A010 no cronograma mestre (ENC-0048, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| — | 22/12/2026 | Formato autorizado pelo docente: o `for` a partir do `while`; o jogo com cartões; treino com esporte e videogame; a Etapa 1 individual, no portfólio. |
| v0.1 | 23/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 23/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
