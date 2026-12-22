# LOG-A007 — Decisões encadeadas, teste de mesa e depuração

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 22/12/2026 · **Validação:** aprovada pelo docente responsável em 22/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
>
> **Base:**
>
> - Plano de ensino de LOG v0.2, aprovado em 15/12/2026.
> - LOG-SA2, aprovada em 15/12/2026.
> - Aulas 1 a 6 aprovadas (17/12, 18/12, 18/12, 22/12, 22/12 e 22/12/2026).
>
> **Recorte definido pelo docente em 22/12/2026:**
>
> - **Faixa fictícia do sensor:** a leitura inválida é a que está fora da faixa de medição de uma ficha didática do sensor (temperatura de 0 a 150 °C; vibração de 0 a 50 mm/s). Os valores são fictícios, não vêm de norma nem de fabricante.
> - **Treino com jogo, depois a P-07:** o depurador é apresentado num programa de videogame com defeito (as estrelas da fase), feito junto com o docente. Depois, cada aluno depura sozinho a versão antiga da P-07.
> - **Teste de mesa no papel, com tabela pronta:** os valores-limite T1 a T10 vêm prontos no caderno; o aluno preenche à mão antes de executar.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A007 |
| Número da aula | 7 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 22/03/2027 (segunda-feira) no cronograma mestre (ENC-0034). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 26,25 h de 75 h (35 %) |
| Tema | Decisões encadeadas, teste de mesa e depuração |
| Situação de aprendizagem | LOG-SA2 — Alerta de condição da prensa P-07. Aula 3 de 4 da SA (Aulas 5 a 8): **etapas 4, 5 e 6** (LOG-SA2, seção 13), com o fluxograma atualizado para as três faixas e a recusa. |
| Pré-requisitos | Aula 4: o projeto da SA1. Aula 5: a tabela das faixas da P-07 e o repositório. Aula 6: `if/else`, `&&` e `\|\|`, o losango no fluxograma e o repositório com 5 commits (o fluxograma e o programa da faixa CRÍTICO). |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10 (IDE principal no plano de ensino aprovado), agora com o **depurador**; draw.io no navegador; Git para Windows e Terminal do Windows (PowerShell); caderno impresso. A confirmação dos softwares do laboratório com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **implementar decisões encadeadas** em C# (`if`, `else if`, `else`), escolhendo a ordem das perguntas pela regra e testando os valores-limite;
- **recusar valores impossíveis** antes de classificar;
- **fazer o teste de mesa** de um programa curto, linha por linha, e explicar um resultado errado;
- **usar o depurador** do Visual Studio (ponto de interrupção, janela Locais, Pular método) para localizar um defeito e registrar a linha e a causa;
- **classificar a leitura da prensa P-07 em CRÍTICO, ATENÇÃO ou NORMAL**, com a recusa das leituras fora da faixa do sensor, o teste de mesa, o fluxograma e o relato do defeito, versionados no repositório.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB08 | Utilizar estruturas condicionais para executar instruções com base em uma condição | PC p. 29 | `else if`; exemplos da barra completa e da partida; AT01; AT02; AT05, Parte A; AT06 |
| LOG-CB09 | Utilizar lógica de programação para a resolução de problemas | PC p. 29 | A ordem das perguntas; o teste de mesa (AT03; AT05, Parte B); achar a causa de um defeito (AT04; AT05, Parte D) |
| LOG-CB13 | Utilizar o ambiente integrado de desenvolvimento (IDE) | PC p. 30 | O depurador do Visual Studio: AT04 e AT05, Parte D |

São as três capacidades da linha LOG-A007 do plano de ensino aprovado. A AT05 retoma também, sem conteúdo novo:

- LOG-CB04 — Representar algoritmos por meio de fluxogramas, seguindo as convenções de símbolos e conexões (PC p. 29): o fluxograma com três losangos;
- LOG-CB07 — Aplicar operadores lógicos para avaliar e combinar condições booleanas (PC p. 29): o `||` da recusa e das faixas;
- LOG-CB14 (PC p. 30): os três commits de hoje, com os comandos da Aula 5.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 3.4.3 | Encadeada | PC p. 29 | Desenvolvido: `if`, `else if`, `else`; a ordem das perguntas; a recusa como primeira pergunta; os losangos em cascata |
| 4.3 | Recursos e interfaces (bloco 4, Ambiente de desenvolvimento) | PC p. 30 | Introduzido: o depurador do Visual Studio (ponto de interrupção, seta amarela, janela Locais, Pular método, Continuar, Parar Depuração) |

Retomados: 1.3 Fluxogramas, 3.3.3 Lógicos e 3.4 Condicionais (PC p. 29); 6.2.2, 6.2.3, 6.2.5 e 6.2.6, os comandos `status`, `add`, `commit` e `log` (PC p. 30).

**Teste de mesa:** não aparece nominalmente na ementa. É tratado como técnica de verificação ligada à LOG-CB09 e às etapas 5 e 6 da SA2, que pedem o "Teste de mesa com os valores-limite (70; 85; 7; 11)" (LOG-SA2, seção 11). O plano de ensino também diz que LOG prepara para a UC de Teste de Software (teste de mesa, depuração).

**Operadores relacionais** (`<`, `>`, `<=`, `>=`): conhecimento instrumental para 3.4 Condicionais, como orienta a LOG-SA2, seção 17, e como na Aula 6.

**Recurso de apoio:** a variável `bool` que guarda uma condição (Material Teórico, seção 7). Ela aparece na versão antiga da P-07, para que a janela Locais mostre cada condição.

### Capacidades socioemocionais

**LOG-CS02 — Demonstrar pensamento analítico** (PC p. 30), capacidade socioemocional da SA2.

- Critério gradual LOG-SA2-CR06: "Pensamento analítico: decompõe a regra em condições e justifica a ordem dos testes (rubrica de 4 níveis)."
- **Hoje: terceira observação, sem nível**, como nas Aulas 5 e 6. Pela primeira vez aparece a ordem dos testes entre CRÍTICO e ATENÇÃO. O nível é atribuído na Aula 8 (Critérios, seção 4).

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - Hoje entram a **depuração** (o defeito da versão antiga, com linha e causa), a **documentação** (o fluxograma coerente com o código) e o **versionamento** (um commit por etapa).
- **Objetivo da UC** (PC p. 29): "desenvolver algoritmos, por meio de lógica de programação e versionamento, para resolução de problemas".
- **Na indústria:** sistemas de supervisão classificam leituras em faixas, da mais grave para a mais leve, e recusam valores de sensor fora da faixa de medição. Corrigir um programa escrito por outra pessoa, achando a linha e a causa do defeito, é uma tarefa comum (Material Teórico, seção 12).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 29-30 |
| Padrão de desempenho 1.2.3 (depuração) | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| Situação-problema da SA2 (etapas 4 a 6) | MSEP p. 116 |
| Exposição dialogada, demonstração, atividade prática, trabalho em grupo | MSEP p. 121 |
| Gameficação: o jogo "qual caminho?" (AT01), com objetivos definidos pela capacidade | MSEP p. 123 |
| Funções da avaliação (formativa) | MSEP p. 125 |
| Instrumentos: ficha de observação, lista de verificação, autoavaliação | MSEP p. 127 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação (devolutiva da Aula 6; correção do teste de mesa) | MSEP p. 157-158 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E4 e E5.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+15 | 15 | Devolutiva da Aula 6: semáforo; o que o programa ainda não faz (leitura 6 e -300 °C); conferência do repositório com 5 commits | Feedback coletivo; conferência individual |
| E2 | T+15 a T+50 | 35 | `else if` (2); demonstração da barra completa, com a ordem errada (6); o resultado da partida (4); losangos em cascata (3); a ordem importa (5); AT01, o jogo "qual caminho?" (15) | Exposição dialogada com demonstração; **gameficação** (trabalho em grupo) |
| E3 | T+50 a T+80 | 30 | AT02, o nível do jogador: abertura (5) e os três passos com a tabela (25) | Atividade prática guiada |
| E4 | T+80 a T+100 | 20 | O teste de mesa (5); AT03, as estrelas da fase no papel (15) | Exposição dialogada; atividade prática individual |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+100 a T+125 | 25 | O depurador: as palavras da tela e o ponto de interrupção (5); AT04, o depurador nas estrelas da fase (20) | Demonstração; atividade prática em dupla, guiada |
| E6 | T+125 a T+200 | 75 | A SA2 hoje: três faixas, ficha do sensor, recusar primeiro (5); AT05 (70: Parte A 25, Parte B 15, Parte C 15, Parte D 15) | Situação-problema; atividade prática individual com mediação |
| E7 | T+200 a T+225 | 25 | Correção do teste de mesa (8); o defeito da versão antiga (5); conferência do repositório com 8 commits (5); semáforo (4); próxima aula (3) | Feedback coletivo; autoavaliação |

**Conferência do tempo:** 15 + 35 + 30 + 20 + 25 + 75 + 25 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- decisão encadeada (E2 e E3): 65 min;
- teste de mesa (E4 e a correção da E7): 28 min;
- depurador (E5): 25 min;
- SA2 (E6 e o defeito na E7): 80 min;
- devolutiva, conferência e fechamento: 27 min.

### E1 — Devolutiva da Aula 6 (T+0 a T+15, 15 min)

- **Docente:**
    - apresenta os momentos da aula e as atividades (3 min);
    - retoma a frase do semáforo da Aula 6 com mais vermelhos e executa, no projetor, o programa da Aula 6 com a leitura 6 (60,0 e 7,0) e com -300 °C: as duas dão NÃO CRÍTICO (5 min);
    - pede o `git log --oneline` e o `git status` no repositório e anota quem não tem os 5 commits (7 min).
- **Alunos:** dizem o que falta no programa; abrem o Terminal na pasta da solução; criam a pasta `LOG\Aula07` e copiam os arquivos da aula.
- **Recursos:** slides 1 a 5; Guia do Git, seção 18 (tela `git_17`).
- **Resultado esperado:** cada aluno tem o repositório com 5 commits e `working tree clean`; quem não tem está anotado para a AT07 da Aula 6 no início da E6.

### E2 — Três caminhos: o `else if` (T+15 a T+50, 35 min)

- **Docente:**
    - apresenta o `if` / `else if` / `else` e como o programa anda: a primeira resposta Sim ganha (2 min);
    - **demonstra** no Visual Studio, com o `Demonstracao_BarraCompleta`, o FIM DE JOGO escrito primeiro na ordem errada (0 e -5 dão PERIGO) e depois na ordem certa, com a turma prevendo cada saída (6 min);
    - mostra o exemplo do resultado da partida (4 min);
    - mostra os losangos em cascata no draw.io (3 min);
    - formaliza a regra "pergunte primeiro a situação mais restrita" (5 min);
    - conduz a **AT01**: equipes de 4, 10 rodadas com 1, 2 ou 3 dedos e a pergunta bônus, com placar no quadro (15 min).
- **Alunos:** preveem as saídas; respondem em equipe; dizem, em ordem, as perguntas que o programa fez.
- **Recursos:** slides 6 a 24; `Material_do_Docente/Demonstracao_BarraCompleta`; `Atividades/drawio/Exemplo_BarraCompleta.drawio`; Material Teórico, seções 2 a 5; caderno (AT01).
- **Resultado esperado:** a maioria das equipes acerta 8 das 10 rodadas e explica a ordem trocada das rodadas 9 e 10.

### E3 — Prática guiada (T+50 a T+80, 30 min)

- **Docente:** conduz a **AT02** fazendo os passos 1 e 2 junto com a turma; no passo 3, os alunos escrevem o `else if` do BRONZE sozinhos e executam os 8 casos; fecha com a pergunta "quantas perguntas o programa fez com 99 XP?" (30 min).
- **Alunos:** fazem a AT02 passo a passo, executando a cada passo; preenchem a tabela.
- **Recursos:** slides 25 a 28; `Codigo_Fonte/AT02_NivelDoJogador`; Material Teórico, seções 2 a 4; Guia do Visual Studio, seção 10.
- **Resultado esperado:** a maioria tem o programa da AT02 com os quatro níveis e a tabela dos 8 casos certa.

### E4 — O teste de mesa (T+80 a T+100, 20 min)

- **Docente:**
    - faz no quadro o teste de mesa da barra completa com energia 25 (5 min);
    - conduz a **AT03**, circulando, sem corrigir a pergunta 4 (15 min).
- **Alunos:** fazem o teste de mesa das estrelas da fase com 950 pontos, no papel, com o computador desligado.
- **Recursos:** slides 29 a 31; caderno (AT03); Material Teórico, seção 8.
- **Resultado esperado:** a maioria segue o caminho 5, 6, 7, 9, 11, 22 e percebe que 950 pontos dão 1 estrela.

### Intervalo (15 min, não letivo)

Sem slide próprio: o slide 31 fica na tela.

### E5 — O depurador (T+100 a T+125, 25 min)

- **Docente:**
    - apresenta as palavras da tela do depurador e marca, no projetor, o ponto de interrupção na linha 9 das estrelas da fase (5 min);
    - conduz a **AT04** fazendo junto: F5, 950 no console, a parada na linha 9, a janela Locais, quatro vezes Pular método; depois, Parar Depuração, a correção da ordem e os 8 casos (20 min).
- **Alunos:** em dupla, um no mouse e outro anotando; preenchem a tabela da seta amarela e comparam com a AT03; corrigem e testam.
- **Recursos:** slides 32 a 37; `Codigo_Fonte/Treino_EstrelasDaFase`; Guia do Visual Studio, seção 14; Material Teórico, seção 9.
- **Resultado esperado:** as duplas param o programa no ponto de interrupção, leem a janela Locais e mostram os 8 casos certos depois da correção.

### E6 — A SA2 hoje (T+125 a T+200, 75 min)

- **Docente:**
    - apresenta a regra completa das faixas, a ficha didática do sensor e as etapas 4, 5 e 6 da SA2 (3 min);
    - mostra o teste real da recusa no fim (500 °C dá CRÍTICO) (2 min);
    - acompanha a **AT05**, conferindo C1 a C7 quando o aluno chama e indicando a AT07 a quem travar (70 min: Parte A 25, Parte B 15, Parte C 15, Parte D 15).
- **Alunos:** escrevem as três faixas e fazem o commit; escrevem a recusa e fazem o commit; fazem o teste de mesa T1 a T10 no papel, antes de executar; atualizam o fluxograma e fazem o commit; depuram a versão antiga e escrevem o relato.
- **Recursos:** slides 38 a 45; Material Teórico, seções 6 a 10; `Codigo_Fonte/SA2_VersaoAntiga_P07`; Guias do draw.io (seção 13), do Visual Studio (seções 13 e 14) e do Git (seção 18); AT07.
- **Resultado esperado:** a maioria cumpre C1 a C7: o programa certo em T1 a T10, a tabela completa, o fluxograma com três losangos, o relato com a linha 11 e a causa, e o repositório com 8 commits.

### E7 — Fechamento (T+200 a T+225, 25 min)

- **Docente:**
    - corrige o teste de mesa T1 a T10 no quadro, com a turma ditando; os alunos corrigem com outra cor (8 min);
    - pede a um aluno o relato do defeito e mostra a versão antiga parada na linha 15 com T7 (5 min);
    - pede o `git log --oneline` e o `git status` de todos (5 min);
    - aplica o semáforo e recolhe o semáforo, a folha da Parte B e o relato (4 min);
    - apresenta a Aula 8: a entrega da SA2, com a bateria de casos de teste (3 min).
- **Alunos:** corrigem a própria tabela; contam o relato; conferem o próprio histórico; marcam o semáforo.
- **Recursos:** slides 46 a 50; caderno (Parte B, relato e semáforo); Terminal.
- **Resultado esperado:** a tabela corrigida; o histórico com 8 commits conferido; as folhas recolhidas; a turma sabe como será a entrega da Aula 8.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 15 seções curtas:

1. retomada;
2. três caminhos: o `else if`, com o exemplo resolvido da barra de energia completa;
3. o exemplo resolvido do resultado da partida;
4. a ordem das perguntas importa (teste real da ordem errada);
5. losangos em cascata no fluxograma;
6. recusar o que não faz sentido (a ficha didática do sensor; teste real da recusa no fim);
7. guardar uma condição numa variável `bool`;
8. o teste de mesa, com um exemplo resolvido;
9. o depurador do Visual Studio;
10. a SA2 hoje: três faixas, recusa, teste de mesa e depuração;
11. erros comuns, com os testes reais;
12. indústria;
13. resumo;
14. palavras novas;
15. verificação.

Os fluxogramas são arquivos reais do draw.io, exportados como imagem. As saídas do console são as das execuções reais.

**Guias das ferramentas (seções novas, acrescentadas no fim, sem mudar as anteriores):**

- `../Ferramentas/Guia_drawio.md`, seção 13: losangos em cascata, com 2 telas reais;
- `../Ferramentas/Guia_Visual_Studio.md`, seção 14: o depurador, com 5 telas reais;
- `../Ferramentas/Guia_Git.md`, seção 18: os commits da Aula 7, com 4 telas reais do Terminal.

**Apresentação:** `Apresentacao.pptx`, 50 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem as respostas das rodadas da AT01, da correção do teste de mesa nem do defeito da versão antiga: elas ficam nas anotações.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10. |
| Como criar o projeto | O projeto da demonstração já vem pronto: é a barra da Aula 6 (PERIGO ou OK), `Material_do_Docente/Demonstracao_BarraCompleta`. O docente copia a pasta para `LOG\Demonstracao` e abre o projeto (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 3, E2 ("Demonstração — A barra de energia completa"). |
| Código-fonte completo | Abaixo. O exemplo pronto, com as três situações, está em `Codigo_Fonte/Exemplo_BarraCompleta` (Material Teórico, seção 2). |
| Explicação do código | O programa lê a energia (`int`). A primeira tentativa acrescenta `else if (energia <= 0)` **depois** do `if (energia <= 25)`: o 0 já cai na primeira pergunta, e o FIM DE JOGO nunca aparece. A correção põe a pergunta mais restrita primeiro. |
| Resultado esperado | A ordem errada dá PERIGO com 0 e -5; a ordem certa dá FIM DE JOGO com 0 e -5, PERIGO com 25 e 1, OK com 80 e 26. |
| Exemplos de entrada e saída | Abaixo: as execuções reais. |
| Possíveis erros e correção | A ordem trocada (testada, acima); o `else if` depois do `else` (não compila); a chave faltando. Material Teórico, seção 11; Gabarito, seção 7. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade, com as telas reais do draw.io, do Visual Studio (o depurador) e do Terminal. |

Código do ponto de partida (`Demonstracao_BarraCompleta/Program.cs`):

```csharp
// Demonstração do docente (E2): a barra de energia completa
// Ponto de partida: a barra da Aula 6 (PERIGO ou OK). A terceira situação, FIM DE JOGO, é escrita ao vivo.

Console.Write("Energia do personagem (0 a 100): ");
int energia = Convert.ToInt32(Console.ReadLine());

if (energia <= 25)
{
    Console.WriteLine("Barra: PERIGO (vermelha)");
}
else
{
    Console.WriteLine("Barra: OK (verde)");
}
```

A decisão depois da correção (o mesmo código de `Codigo_Fonte/Exemplo_BarraCompleta`):

```csharp
if (energia <= 0)
{
    Console.WriteLine("FIM DE JOGO");
}
else if (energia <= 25)
{
    Console.WriteLine("Barra: PERIGO (vermelha)");
}
else
{
    Console.WriteLine("Barra: OK (verde)");
}
```

Execuções reais:

| Energia | Ponto de partida | Ordem errada | Ordem certa |
|---|---|---|---|
| 80 | Barra: OK (verde) | Barra: OK (verde) | Barra: OK (verde) |
| 25 | Barra: PERIGO (vermelha) | Barra: PERIGO (vermelha) | Barra: PERIGO (vermelha) |
| 0 | Barra: PERIGO (vermelha) | Barra: PERIGO (vermelha) | FIM DE JOGO |
| -5 | — | Barra: PERIGO (vermelha) | FIM DE JOGO |

**Validação técnica:**

- 25 programas da aula foram testados com o .NET SDK 10.0.100 em 22/12/2026: os exemplos, os pontos de partida, a demonstração, os programas das rodadas da AT01, as soluções, os passos intermediários da AT02 e da SA2 e as versões com erro (ordem trocada, BRONZE antes da PRATA, ATENÇÃO primeiro, recusa no fim, recusa com `<=` e `>=`, a versão antiga), que estão no Gabarito.
- 24 compilaram e executaram com 0 erros e 0 avisos. O 25º, o `else if` escrito depois do `else`, não compila de propósito: o erro CS8641 é o que o aluno vai ver (Gabarito, seção 7).
- O roteiro de Git da AT05 (8 commits) foi executado com o Git 2.51.2 (`_fontes/codigo_a007.py testar`).
- As telas do Terminal e do Visual Studio são capturas reais. As telas do depurador foram capturadas com o programa parado de verdade, depois de digitar 950 (estrelas da fase) e 72,0 e 11,0 (versão antiga) no console.

**Não testado:**

- a edição passo a passo do fluxograma no draw.io (abrir espaço e religar a seta) não foi capturada tela a tela. O Guia do draw.io, seção 13, mostra o antes e o depois;
- o depurador na edição Community do Visual Studio (as telas são da Enterprise).

**Pendente (PEN-05):** conferir no laboratório:

- a edição Community do Visual Studio e o depurador nos computadores dos alunos;
- a versão do draw.io.

## F. Atividades

`Atividades/Atividades_Aula_007.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação com gameficação: o jogo "qual caminho?" (equipes, 1 a 3 dedos) | 15 min |
| AT02 | Prática guiada: o nível do jogador (Visual Studio, junto com o docente) | 25 min, com 5 de abertura |
| AT03 | Individual: teste de mesa das estrelas da fase (papel) | 15 min |
| AT04 | Dupla, junto com o docente: o depurador nas estrelas da fase (Visual Studio) | 20 min |
| AT05 | **Desafio profissional da SA2:** três faixas, recusa, teste de mesa e o defeito da versão antiga (Visual Studio, caderno, draw.io e Terminal); etapas 4 a 6 | 78 min (70 na E6 e 8 de correção na E7) |
| AT06 | Complementar, para quem terminar a AT05 antes: o nível do jogador com recusa | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com as telas esperadas | 70 min, no lugar do enunciado da AT05 |

Anexos:

- a pasta `Codigo_Fonte/` (2 exemplos resolvidos, o ponto de partida da AT02, o treino das estrelas da fase e a versão antiga da P-07);
- a pasta `Atividades/drawio/` (os 2 fluxogramas dos exemplos);
- as tabelas da AT01, da AT03, da AT04, da Parte B e do relato, e a página do semáforo, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_007.md`. Toda a avaliação de hoje é **formativa**: o resultado da SA2 é registrado na Aula 8.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Teste de mesa (LOG-CB09), a evidência da linha LOG-A007 do plano de ensino | Formativa | Lista C1 a C7 (MSEP p. 129-133), item C4 | Folha da Parte B, recolhida |
| Relato do defeito com o depurador (LOG-CB13), preparação do LOG-SA2-CR04; a evidência da linha LOG-A007 | Formativa | Lista C1 a C7, item C6 | Relato recolhido; o programa parado na linha 15, com a janela Locais |
| Decisão encadeada com a recusa (LOG-CB08, CB09, CB07), preparação do LOG-SA2-CR01 e CR02 | Formativa | Lista C1 a C7, itens C1, C2 e C3 | O programa executando T2, T7, T8 e T9 |
| Fluxograma com três losangos (LOG-CB04), preparação do LOG-SA2-CR03 | Formativa | Lista C1 a C7, item C5 | `SA2_Fluxograma_P07.drawio` no repositório |
| Repositório (LOG-CB14), preparação do LOG-SA2-CR05 | Formativa | Lista C1 a C7, item C7 | `git log --oneline` com 8 commits; `git status` |
| Jogo "qual caminho?" (LOG-CB08) | Formativa, gameficação (MSEP p. 123) | Placar e tabela de respostas; o placar não vira nota | Respostas e explicações das equipes |
| Pensamento analítico (LOG-CS02), LOG-SA2-CR06 | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127) | AT03, AT04 e AT05, Partes B e D |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página do semáforo no caderno |
| AT02, AT03, AT04 e AT06 | Formativa por observação | Contagem no roteiro do docente | Programas e tabelas |
| Devolutiva da Aula 6 | Feedback e recuperação (MSEP p. 157-158) | Semáforo da Aula 6; conferência S1 a S6 | Repositórios |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (para validação)

1. **As respostas da AT01, da correção do teste de mesa e do defeito da versão antiga ficam só nas anotações dos slides**, porque o PDF da apresentação vai para os alunos ("Não disponibilize os gabaritos junto ao material do aluno").
2. **As telas do depurador na versão antiga da P-07 ficam só no gabarito.** O material do aluno (AT07) mostra só o ponto de interrupção na linha 15, sem os valores, para não revelar o defeito.
3. **Três commits hoje** (as três faixas, a recusa e o fluxograma), um por etapa. O repositório chega a 8, acima dos 4 do LOG-SA2-CR05.
4. **O fluxograma é atualizado na Aula 7, depois do código** (Parte C depois da Parte A), para seguir a ordem do código pedida no LOG-SA2-CR03.
5. **O relato do defeito é escrito no papel**, e a versão antiga **não** entra no repositório: ela não faz parte do trabalho do aluno.
6. **A folha da Parte B e o relato são recolhidos no fim da aula** e voltam ao aluno na Aula 8, como evidências da SA2 (LOG-SA2, seção 16).
7. **A bateria de casos de teste do docente** (LOG-SA2, seção 12) fica para a Aula 8, na entrega. Hoje, o aluno usa só a tabela T1 a T10.
8. **Letras no lugar do número continuam parando o programa** (`FormatException`, teste real). Tratar esse caso exige recursos fora do recorte; o material avisa o aluno (Material Teórico, seção 6).
9. **LOG-CS02 sem nível na Aula 7**, como nas Aulas 5 e 6: só anotações. O nível é atribuído na Aula 8.
10. **O placar da AT01 não vira nota nem menção.** É só do jogo.
11. **Casos de dúvida da lista C1 a C7** (Critérios, seção 2):
    - mensagens diferentes das sugeridas atendem se descrevem a mudança;
    - as três faixas e a recusa num commit só não atendem C7, mas não são desfeitas;
    - a recusa com `<=` e `>=` não atende C2 (T9 sai inválida);
    - o relato que aponta a linha 15 como defeito não atende C6.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (inclusive o teste do depurador no laboratório e as folhas a recolher);
    - o passo a passo de cada atividade, com as telas reais do draw.io, do Visual Studio (o depurador) e do Terminal;
    - a demonstração ao vivo com a ordem errada e os erros que vão aparecer;
    - os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_007.md` — respostas de todas as atividades, com as saídas reais: as rodadas da AT01, o teste de mesa da AT03, a tabela da seta amarela da AT04, as Partes A a D da AT05 (com as telas do depurador na versão antiga), o roteiro de Git e as versões com erro testadas.
- `Gabaritos/Codigo/` — as soluções da AT02, da AT04 (estrelas corrigidas), da AT05 (`SA2_AlertaP07` e a versão antiga corrigida) e da AT06.
- `Gabaritos/drawio/` e `Gabaritos/img/` — os fluxogramas das soluções da AT02 e da AT05 e as telas do depurador na versão antiga.
- `Demonstracao_BarraCompleta` — o projeto da demonstração da E2.
- `img/tutorial_01` e `tutorial_02` — as telas do draw.io usadas no tutorial.
- `../Avaliacao/` — critérios e instrumentos da aula (lista C1 a C7, observação do pensamento analítico, registro).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. Capacidades LOG-CB08 e LOG-CB09 (PC p. 29) e LOG-CB13 (PC p. 30); socioemocional LOG-CS02 (PC p. 30); conhecimentos 3.4.3 (PC p. 29) e 4.3 (PC p. 30), os da linha LOG-A007 do plano de ensino aprovado. |
| Está fundamentada na MSEP? | Sim. Plano de aula (p. 143), situação-problema (p. 116), estratégias (p. 121), gameficação (p. 123), avaliação (p. 125, 127, 129-133), mediação (p. 152), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 29-30). O teste de mesa está marcado como técnica de verificação ligada à LOG-CB09 e à SA2; os operadores relacionais, como instrumentais (LOG-SA2, seção 17). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: a AT05 tem quatro partes e usa três ferramentas; o depurador é novo e depende de o console aparecer na frente. A AT07, o tempo de cada parte no quadro e o depurador treinado antes na AT04 reduzem o risco. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 2 exemplos resolvidos, um teste de mesa resolvido, o depurador com as palavras da tela, os erros com os testes reais e as seções novas dos três guias. |
| Existem exemplos práticos? | Sim: a barra de energia completa, o nível do jogador, as estrelas da fase e a bateria do controle (videogame); o resultado da partida (esporte). Todos executados, com as saídas reais. |
| Existem atividades contextualizadas? | Sim: o jogo de fases, o jogo on-line e o campeonato de futsal da escola; a prensa P-07 da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 22/12/2026, com 0 erros e 0 avisos; a única versão que não compila é a do erro proposital (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a lista C1 a C7, ligada aos LOG-SA2-CR01 a CR05, e a observação do LOG-SA2-CR06 (seção G). |
| Existem instrumentos de avaliação? | Sim: lista de verificação C1 a C7, placar do jogo, ficha de observação, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas do Microsoft Learn (inclusive as três do depurador) e do draw.io conferidas em 22/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: um `else if` por vez na AT02; o teste de mesa antes do depurador, com o mesmo programa; o depurador feito junto antes de ser usado sozinho; apoio com roteiro (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: a barra de energia das Aulas 5 e 6 ganha o FIM DE JOGO; o losango da Aula 6 vira cascata; o `>=` no limite da Aula 6 é o defeito da versão antiga; o programa e o fluxograma da SA2 da Aula 6 são atualizados no mesmo repositório. |
| Está registrada no cronograma? | Sim, LOG-A007 no cronograma mestre (ENC-0034, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| — | 22/12/2026 | Recorte definido pelo docente: faixa fictícia do sensor para a recusa; o depurador treinado com um jogo e depois na P-07; o teste de mesa no papel, com tabela pronta. |
| v0.1 | 22/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 22/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
