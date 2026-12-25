# BE-A008 — Herança e classe abstrata: prensa e torno são equipamentos

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 25/12/2026 · **Validação:** aprovada pelo docente responsável em 25/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA2, aprovada em 24/12/2026.
> - BE-A001 a BE-A007 v0.1, aprovadas em 25/12/2026.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula começa por um defeito que o aluno vê num jogo: o **mago que fica com vida negativa**, porque alguém copiou uma classe e consertou só uma das cópias;
> - o "é um" e o "tem" aparecem primeiro em **placas de papel**, com frases do dia a dia;
> - treino com **personagens de jogo** e **jogos escolares**; depois, a oficina recebe os tornos;
> - um conceito por vez: a frase "é um", as duas peças da classe derivada, a palavra `abstract` e, por último, o triângulo no diagrama.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A008 |
| Número da aula | 8 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 11/06/2027 (sexta-feira) no cronograma mestre (ENC-0090). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). No mesmo cronograma, a Aula 7 é na **véspera**. |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 30 h das 195 h presenciais da UC |
| Tema | Herança e classe abstrata: prensa e torno são equipamentos |
| Situação de aprendizagem | BE-SA2 — Uma oficina, muitos equipamentos. **Aula 2 de 6 da SA** (Aula 8 da UC): Etapa 2, "Separar o que é comum em Equipamento" (BE-SA2, seção 13). **Em dupla.** |
| Pré-requisitos | A oficina da Aula 7, no repositório da dupla, com as listas e o diagrama versão 2. Back-End, Aulas 1 a 7: construtor, `{ get; private set; }`, recusa com `throw`, pastas e `using`, `List` e `foreach`, o losango. |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; draw.io; Git para Windows e Terminal do Windows (PowerShell); GitHub, no navegador; as três placas da AT02, um conjunto para cada quatro alunos; caderno impresso. **A AT05 usa internet** para o `git pull` e o `git push`, e há um plano B. A confirmação dos softwares e do acesso com a TI está pendente (PEN-05), e a das contas do GitHub também (PEN-10). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **testar** com a frase "todo ___ é um ___" se uma classe pode herdar de outra;
- **separar** o que é comum numa classe base e deixar em cada derivada só o que é dela;
- **escrever** uma classe derivada, com `: Base` depois do nome e `: base(...)` depois do construtor;
- **explicar** para que serve o `abstract` e usar a palavra na classe certa;
- **representar** a herança no diagrama de classes, com o triângulo encostado na base e o `{abstract}`;
- **incluir**, em dupla, os tornos na oficina, sem copiar a classe da prensa e sem mudar o que já funcionava.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | PC p. 48 | Classes base e derivadas: personagens, atletas e, na oficina, equipamento, prensa e torno |
| BE-CT02 | Elaborar diagramas de classe | PC p. 48 | O triângulo da herança na AT04; o diagrama da oficina, versão 3, na AT05 |

São as capacidades da linha BE-A008 do plano de ensino aprovado.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 4.8.1 | Herança | PC p. 50 | Desenvolvido: o teste da frase, as duas peças no código, o triângulo no diagrama |
| 4.3.1 | (Classe) Abstrata | PC p. 49 | Desenvolvido: a classe que serve só de base e não aceita `new`. O método abstrato vem com o polimorfismo, na Aula 9 |

O diagrama de classes (5.1, PC p. 50), aberto na Aula 5, é retomado: com o triângulo, a turma conhece os quatro sinais que ligam as classes.

**Fora do recorte de hoje:** cada equipamento responder do seu jeito (`virtual`, `override`, método abstrato) e a interface, que são da Aula 9; `protected`, `sealed` e a derivada de outra derivada, que só aparecem se alguém perguntar (Gabarito, seção 8).

### Capacidades socioemocionais

O plano de ensino aprovado não traz capacidade socioemocional na linha BE-A008. A capacidade da SA2 é **BE-CS03 — Demonstrar inteligência emocional** (PC p. 49). A dupla de ontem continua, com os papéis trocados: há uma **segunda observação, sem nível**, com a mesma ficha, e cada pessoa volta ao que prometeu mudar no fechamento da Aula 7.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Saúde e Segurança do Trabalho | Um torno acima do limite de rotação aparece na tela, como a prensa acima da temperatura (AT05, Parte C). A conversa: o programa avisa, e quem decide parar é uma pessoa |
| Raciocínio Lógico e Análise de Dados | Testar dez ligações com uma frase só (AT02); separar o que é de todos e o que é só da prensa, antes do código (AT05, Parte A) |
| Leitura e Comunicação | Ler o erro do Visual Studio e dizer com as próprias palavras o que ele pede (AT03, passo 2) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: levantar a placa em 20 segundos | Tempo de resposta, fala ou mobilidade | Dar as dez frases impressas antes da rodada; a placa pode ficar deitada na mesa, e a pessoa aponta |
| AT02: distinguir as placas | Daltonismo | As placas têm o texto escrito; nada depende só da cor |
| AT02: ouvir a frase | Audição | As dez frases estão no slide e no caderno |
| AT04 e AT05: prender o triângulo com o mouse | Coordenação motora | Aumentar o zoom do draw.io, ou trabalhar com um colega que arrasta enquanto a pessoa diz onde |
| AT05: recortar e colar entre dois arquivos | Atenção ou memória de trabalho | Riscar na tabela da Parte A cada linha que já mudou de lugar; abrir os dois arquivos lado a lado |
| AT05: trabalhar em dupla | Dificuldade de interação | Manter o arranjo combinado na Aula 7 |
| Letra pequena no projetor | Baixa visão | Entregar o caderno ampliado e, depois da AT02, o PDF dos slides |
| AT05: 76 minutos de trabalho | Quem precisa de mais tempo ou de passos menores | Usar a AT07 desde o começo; terminar a Parte D até a Aula 9 |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Uma regra escrita num lugar só não fica pela metade. Isso é **robustez**. Mudar a organização e conferir que a tela não mudou é **qualidade**.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - **Boas práticas:** não repetir código. **Documentação de sistemas:** o diagrama, versão 3. **Rastreabilidade:** o Git registra que `Maquina.cs` virou `Prensa.cs`.
- **Na indústria:** os erros do C\# e as páginas do ASP.NET Core usam herança (Material Teórico, seção 16).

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

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E3 e E4.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+24 | 24 | O caminho de hoje (2); a frase com mais vermelhos (4); AT01, o guerreiro e o mago (16); a mesma regra em dois lugares (2) | Exposição dialogada; atividade prática; avaliação diagnóstica |
| E2 | T+24 a T+50 | 26 | AT02, é um ou tem? (18); o teste da frase e os nomes (5); as duas peças (3) | **Dinâmica de grupo**; exposição dialogada |
| E3 | T+50 a T+94 | 44 | AT03, os personagens do jogo (38); o objeto nasce em duas etapas (3); o que o mago ganhou (3) | Atividade prática guiada; exposição dialogada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E4 | T+94 a T+124 | 30 | O triângulo (2); AT04, os jogos escolares, no código e no draw.io (25); os quatro sinais (3) | Exposição dialogada; atividade prática guiada |
| E5 | T+124 a T+209 | 85 | Os tornos chegaram (2); do treino para a oficina (2); mudar sem quebrar (3); os papéis invertem (2); AT05 (76) | **Situação-problema**; atividade prática em dupla com mediação (desafio) |
| E6 | T+209 a T+225 | 16 | Resumo (4); semáforo da aula e da dupla (6); próxima aula (3); sair da conta (3) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 24 + 26 + 44 + 30 + 85 + 16 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- retomada (E1): 24 min;
- dinâmica e os dois treinos (E2 a E4): 100 min;
- desafio em dupla (E5): 85 min;
- fechamento (E6): 16 min.

### E1 — O mago com vida negativa (T+0 a T+24, 24 min)

- **Docente:**
    - mostra o caminho do dia (2 min);
    - retoma a frase do semáforo de ontem com mais vermelhos e anota quem ainda tem diagrama, convite ou envio para terminar (4 min);
    - aplica a **AT01** (16 min: papel 8, tela 4, conversa 4) e conta as mãos;
    - mostra as duas classes lado a lado, com o que se repete marcado (2 min).
- **Alunos:** circulam o que está escrito nas duas classes; preveem a vida da Bruna e do Milo; executam e acham o defeito; contam em quantos arquivos mexeriam com dez tipos.
- **Recursos:** slides 1 a 7; caderno (AT01); `Codigo_Fonte/AT01_GuerreiroEMago`; Material Teórico, seção 1.
- **Resultado esperado:** a turma diz que o `ReceberDano` está escrito duas vezes e que só uma das cópias foi consertada.

### E2 — É um ou tem? (T+24 a T+50, 26 min)

- **Docente:** forma os grupos e entrega as placas (2 min); lê as dez frases, uma por vez, e chama um grupo para dizer o motivo (12 min); fecha com a turma (4 min); dá os nomes herança, classe base e classe derivada (5 min); mostra as duas peças no código (3 min).
- **Alunos:** decidem em grupo, levantam a placa, explicam com a frase "todo ___ é um ___" e preenchem a tabela.
- **Recursos:** slides 8 a 13; `Atividades/Placas_AT02.pdf`; caderno (AT02); Material Teórico, seções 2 a 4.
- **Resultado esperado:** a turma separa "é um" de "tem", percebe que a frase tem um lado certo (todo gato é um animal) e que dois tipos parecidos não herdam um do outro (mago e guerreiro).

### E3 — Os personagens do jogo (T+50 a T+94, 44 min)

- **Docente:** conduz a **AT03** (38 min: a base 8, as duas peças 12, o arqueiro 8, `abstract` 5, a lista 5); no passo 3, mostra que o objeto nasce em duas etapas (3 min); depois do passo 4, pergunta o que o mago ganhou de graça (3 min).
- **Alunos:** recortam o que é comum para `Personagem`; leem o CS7036 e descobrem o que falta; preveem a vida do Milo; escrevem o `Arqueiro` sozinhos; fecham a porta com `abstract`; juntam os três numa lista.
- **Recursos:** slides 14 a 21; `Codigo_Fonte/AT03_OsPersonagens`; Material Teórico, seções 4 a 9.
- **Resultado esperado:** o Milo aparece com **0** de vida sem ninguém ter consertado a conta dele. A classe `Arqueiro` fica pronta sem a regra do dano.

### Intervalo (15 min, não letivo)

O slide 22 fica na tela.

### E4 — O triângulo (T+94 a T+124, 30 min)

- **Docente:** lê o triângulo de baixo para cima (2 min); acompanha a **AT04, Parte A** (14 min); prende o primeiro triângulo no projetor e acompanha a **Parte B** (11 min); mostra a rede social e os quatro sinais (3 min).
- **Alunos:** escrevem `Corredor` e `Nadador` a partir do diagrama; prendem dois triângulos e o losango vazio da Aula 7; leem as ligações em voz alta.
- **Recursos:** slides 23 a 29; `Codigo_Fonte/AT04_JogosEscolares`; `Atividades/drawio/AT04_JogosEscolares.drawio`; `Codigo_Fonte/Exemplo_RedeSocial`; Material Teórico, seções 10 a 12.
- **Resultado esperado:** a tela com `Medalhas: 3`, sem mudar o `Program.cs`, e o diagrama com os dois triângulos encostados em `Atleta`.

### E5 — A oficina recebe os tornos, em dupla (T+124 a T+209, 85 min)

- **Docente:**
    - conta que os tornos chegaram e mostra em que etapa da SA2 a turma está (2 min); liga o treino à oficina (2 min); mostra como mudar um programa que já funciona, em passos pequenos (3 min); inverte os papéis (2 min);
    - acompanha a **AT05**, indica a AT07 a quem travar e confere V1 a V8 (76 min: preparação 6, Parte A 22, Parte B 10, Parte C 22, Parte D 16).
- **Alunos:** decidem no papel o que é de todo equipamento e o que é só da prensa; renomeiam `Maquina` para `Prensa`; criam `Equipamento`; fazem a ordem aceitar qualquer equipamento; escrevem `Torno`; testam T1 a T4; atualizam o diagrama; gravam e enviam, cada pessoa a sua parte.
- **Recursos:** slides 30 a 45; o repositório da dupla; `Codigo_Fonte/AT05_BlocosParaCopiar.txt`; `Atividades/drawio/AT05_Oficina_v3.drawio`; `Material_do_Docente/PontoDePartida_Aula7`; Material Teórico, seções 4 a 15; Guia do Visual Studio, seção 21; Guia do Git, seções 23 e 38; AT06; AT07.
- **Resultado esperado:** no fim da Parte A, a tela é igual à do começo. No fim da Parte C, sete equipamentos, com a ordem 105 no TORNO-02. Quem parar na Parte C leva o diagrama para terminar até a Aula 9.

### E6 — Fechamento (T+209 a T+225, 16 min)

- **Docente:** faz o resumo com a turma completando (4 min); aplica o semáforo da aula e da dupla e recolhe (6 min); apresenta a Aula 9 (3 min); lembra de sair da conta do GitHub (3 min).
- **Alunos:** completam o resumo; marcam o semáforo, individualmente; saem da conta no computador da escola.
- **Recursos:** slides 46 a 49; caderno (fechamento); Material Teórico, seção 17; Guia do Git, seção 27.
- **Resultado esperado:** a turma diz as duas peças da classe derivada e o que o `abstract` impede. Nenhuma conta fica aberta no laboratório.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 18 seções curtas:

1. onde paramos: duas classes quase iguais;
2. o que é igual mora num lugar só;
3. o teste da frase: "é um";
4. as duas peças da classe derivada;
5. o objeto nasce em duas etapas;
6. esqueci o `: base(...)`;
7. ninguém é só "personagem": `abstract`;
8. a derivada usa, mas não mexe direto;
9. uma lista que cabe todos;
10. o triângulo no diagrama;
11. prender o triângulo no draw.io;
12. um exemplo inteiro: a rede social;
13. do jogo para a oficina;
14. mudar um programa que já funciona;
15. erros comuns, com os testes reais;
16. indústria;
17. resumo e palavras novas;
18. verificação.

As saídas do console são as das execuções reais. As duas telas do Visual Studio e as do draw.io são capturas reais.

**Apresentação:** `Apresentacao.pptx`, 49 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides, **depois da aula**.
- Os slides **não** trazem as respostas da AT01, das frases da AT02 nem o código pronto da AT05: isso fica nas anotações e no gabarito.

**Guias das ferramentas:** os mesmos de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança. O gesto novo, prender o triângulo, está na seção 11 do Material Teórico. Renomear uma classe, que muda também o nome do arquivo, está na seção 14.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10; draw.io. |
| Como criar o projeto | O projeto já vem pronto: `Codigo_Fonte/Exemplo_RedeSocial`. O docente copia a pasta para o computador do projetor e abre (Guia do Visual Studio, seção 10). O diagrama está em `Diagramas`. |
| Passo a passo | Tutorial do docente, seção 3, E4 ("Demonstração — A rede social"). |
| Código-fonte completo | Na pasta do projeto: `Publicacoes/Publicacao.cs`, `Foto.cs`, `Video.cs` e `Program.cs`. |
| Explicação do código | Foto e vídeo são publicações: têm autor e recebem curtidas. O `Curtir` foi escrito uma vez, na base. O vídeo confere a duração, que é só dele. |
| Resultado esperado | A turma aponta as duas peças na `Video` e diz quem preenche o `Autor`. |
| Exemplos de entrada e saída | O programa não pede nada pelo teclado. A tela está abaixo. |
| Possíveis erros e correção | Apague o `: base(autor)` da `Video`: aparece o CS7036, que diz o que falta. Os outros erros da aula estão no Material Teórico, seção 15, e no Gabarito, seção 8. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

O construtor que divide o trabalho com a base:

```csharp
public Video(string autor, int segundos) : base(autor)   // o autor é com a base
{
    if (segundos < 1)                                    // a duração é só do vídeo
    {
        throw new ArgumentException($"Duração inválida: {segundos} s. Use 1 ou mais.");
    }

    Segundos = segundos;
}
```

Execução real:

```text
Duda: foto "Treino de sábado"
Rafa: vídeo de 12 s
MURAL
- Duda: 2 curtida(s)
- Rafa: 1 curtida(s)
```

**Validação técnica:**

- 48 programas da aula foram testados com o .NET SDK 10.0.100 em 25/12/2026: o exemplo, os pontos de partida, os passos das atividades, as partes da AT05 nos dois cartões da prova (X e Y), os testes T1 a T4, as soluções, os programas do Material Teórico e as versões com erro.
- 30 compilaram e se comportaram como previsto, inclusive o que para com a recusa, de propósito. Os outros 18 não compilam, também de propósito: são as mensagens que o aluno vai ver e o ponto de partida da AT04.
- No fim da Parte A e da Parte B da AT05, a tela foi comparada com a da Aula 7, nos dois cartões: a Parte A não muda nada, e a B muda só o título da tabela.
- O **Renomear** foi executado sobre a oficina da Aula 7 com o Roslyn, o componente que o Visual Studio usa para isso. O resultado é igual ao do gabarito, arquivo por arquivo.
- O roteiro de Git da dupla (três envios de duas pessoas, com `git pull`) foi executado com o Git 2.51.2 (`_fontes/codigo_be_a008.py testar`), com **duas pastas e um repositório no próprio computador**. O Git reconheceu a troca de nome de `Maquina.cs` para `Prensa.cs`.
- Os gestos da AT04 e da AT05 (prender o triângulo e apagar uma linha da caixa) foram feitos no draw.io, no navegador, no arquivo do aluno.
- Os diagramas saem do mesmo código que foi testado (`_fontes/drawio_be_a008.py`), e as telas do material foram comparadas, linha por linha, com as execuções (`_fontes/confere_textos_be.py`).
- Os erros CS7036 e CS0144 foram vistos no Visual Studio, em 25/12/2026.

**Não testado:**

- a edição Community do Visual Studio (as telas são da Enterprise);
- o atalho **Ctrl + R, Ctrl + R** na janela do Visual Studio: o que foi testado é o resultado, com o mesmo componente. **Faça uma vez antes da aula**;
- o envio **deste** projeto ao GitHub com as contas de dois alunos. O `push` e o `pull` com o GitHub de verdade foram testados com uma conta, nas Aulas 18 e 19 de Lógica;
- os tempos com uma turma real;
- a impressão e o recorte das placas.

**Pendente (PEN-05 e PEN-10):** conferir no laboratório o Visual Studio com o .NET 10, o draw.io, o Git, o acesso ao GitHub e as contas dos alunos, **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_008.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação e retomada: o guerreiro e o mago (papel e Visual Studio) | 16 min |
| AT02 | Em equipe: a dinâmica "É um ou tem?" (placas) | 18 min |
| AT03 | Prática guiada: os personagens do jogo (Visual Studio) | 38 min |
| AT04 | Prática guiada: os jogos escolares (Visual Studio e draw.io) | 25 min |
| AT05 | **Desafio profissional da SA2, em dupla:** a oficina recebe os tornos (Visual Studio, draw.io, Terminal e GitHub) | 76 min |
| AT06 | Complementar, para quem terminar a AT05 antes: a estante de jogos | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com o código para completar | 76 min, no lugar do enunciado da AT05 |

Não há atividade não presencial entregue hoje. A BE-NP1b fica entre as Aulas 9 e 11 (BE-SA2, seção 4).

Anexos:

- a pasta `Codigo_Fonte/` (1 exemplo, 4 pontos de partida e os dois blocos para copiar e colar);
- a pasta `Atividades/drawio/` (2 diagramas de partida e as peças da herança);
- `Atividades/Placas_AT02.pdf`, 2 páginas: as três placas e as regras;
- as tabelas da AT01 à AT05 e a página de fechamento, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_008.md`. A avaliação é **formativa**, como está na linha BE-A008 do plano de ensino. O resultado de cada critério da SA2 é registrado na Aula 12.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Ler uma classe e achar a repetição | Diagnóstica, sem nota (MSEP p. 125 e 152) | Folha da AT01 e contagem das mãos | As linhas circuladas e a previsão escrita antes de executar |
| "É um" e "tem", o conceito (BE-CT02) | Formativa | Tabela da AT02 | As dez frases e a frase própria |
| A herança no código, **primeira verificação** do BE-SA2-CR01 (BE-CT01), sem interface e polimorfismo, que vêm na Aula 9 | Formativa | Lista V1 a V8, itens V1 a V6 (MSEP p. 129-133) | A tela com sete equipamentos; os testes T1 a T4; o código |
| O diagrama, **segunda verificação** do BE-SA2-CR03 (BE-CT02), agora com os três tipos de ligação | Formativa | Lista V1 a V8, item V7 | `Diagramas/Diagrama_de_Classes.drawio` e a imagem |
| O trabalho da dupla, **segunda observação** do BE-SA2-CR05 (BE-CS03) | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127), item V8 e semáforo da dupla | Os commits das duas pessoas; o que cada um disse que ia mudar |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página de fechamento do caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 25/12/2026)

1. **A herança entra por um defeito de copiar e colar.** O mago com vida negativa mostra o problema antes da palavra. O nome "herança" só aparece depois das placas.
2. **Uma frase decide:** "todo ___ é um ___". Ela separa a herança da lista da Aula 7 e mostra qual das duas é a base.
3. **O mago não é consertado à mão.** Quando ele passa a herdar, a vida fica certa sozinha. É o melhor argumento do dia, e ele só funciona se ninguém consertar antes.
4. **`: base(...)` nasce de um erro planejado.** O aluno lê o CS7036, que diz exatamente o que falta.
5. **`abstract` hoje quer dizer uma coisa só:** ninguém faz `new` desta classe. O método abstrato fica para a Aula 9.
6. **`Maquina` vira `Prensa` com o Renomear, e não com uma classe nova.** Tudo nela fala de temperatura: ela sempre foi uma prensa. O histórico do arquivo continua no Git.
7. **A pasta `Maquinas` e a lista fechada `StatusDaMaquina` continuam com o nome.** Mudar os dois não ensina nada novo e mexe em todos os arquivos.
8. **Os papéis invertem:** a Pessoa 2 digita as Partes A e B (32 min), e a Pessoa 1, as Partes C e D (38 min).
9. **Os textos que montam a tela são entregues prontos,** em dois blocos. O cadastro ganha uma lista geral e duas tabelas, porque a leitura da prensa e a rotação do torno não cabem na mesma coluna.
10. **O `CalcularSituacao` fica repetido na `Prensa` e na `Torno`.** A comparação é parecida, mas os dados são outros. É a pergunta que abre a Aula 9, e está avisada no fechamento.
11. **O diagrama começa com duas cópias da caixa `Maquina`,** para a dupla **apagar** o que não é de cada uma. Digitar tudo de novo gastaria o tempo da aula.
12. **O diagrama pode ser terminado até a Aula 9.**
13. **Os tornos, os limites em rpm e a ordem 105 são fictícios** e foram criados para esta aula. A BE-SA2 diz que a oficina recebe tornos, mas não traz esses valores.
14. **Nenhum critério da SA2 é fechado hoje,** e a inteligência emocional (BE-CS03) fica sem nível.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática e a preparação (placas, arquivos, teste no laboratório);
    - o passo a passo de cada atividade;
    - a demonstração e os erros que vão aparecer;
    - o plano B sem internet, os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_008.md` — respostas de todas as atividades, com as saídas reais, os testes T1 a T4 e as versões com erro.
- `Gabaritos/Codigo/` — as soluções da AT03, da AT04 e da AT06; em `Turno_X` e `Turno_Y`, a oficina da AT05 para quem veio do cartão X ou do Y, com o diagrama versão 3.
- `Gabaritos/drawio/` — os diagramas prontos da AT03, da AT04, da AT05 e da AT06.
- `PontoDePartida_Aula7/SA1_CadastroDaOficina` — a oficina como ficou na Aula 7 (cartão X), para a dupla que está sem projeto.
- `../Avaliacao/` — critérios e instrumentos da aula.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A008 do plano de ensino aprovado: BE-CT01 e BE-CT02 (PC p. 48); 4.3.1 (PC p. 49) e 4.8.1 (PC p. 50). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Situação-problema (p. 116), estratégias (p. 121), avaliação (p. 125, 127 e 129-133), estratégia desafiadora (p. 137), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 49 e 50). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: a Parte A da AT05 (22 min), em que a dupla recorta código entre duas classes, e a Parte C (22 min). A AT07 traz o código para completar, e a Parte D pode ser terminada até a Aula 9. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 3 programas de exemplo, 8 figuras e diagramas, 2 telas do Visual Studio e 3 do draw.io. |
| Existem exemplos práticos? | Sim: personagens de jogo, jogos escolares, rede social, estante de jogos e garagem. Todos executados. |
| Existem atividades contextualizadas? | Sim: o jogo, os jogos escolares e a oficina da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. As versões com erro são de propósito (seção E). Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a primeira verificação do BE-SA2-CR01, a segunda do CR03 e as observações do CR04 e do CR05, com a lista V1 a V8. |
| Existem instrumentos de avaliação? | Sim: folha da retomada com tabela de decisão, lista de verificação, testes, ficha de observação da dupla, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 25/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: a ideia aparece em papel antes do código; dois treinos com a mesma forma do desafio; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: a lista e o losango da Aula 7 voltam nas placas, na AT04 e na oficina; a recusa da Aula 3 volta no torno; o diagrama ganha a versão 3. |
| Está registrada no cronograma? | Sim, BE-A008 no cronograma mestre (ENC-0090, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 25/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 25/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
