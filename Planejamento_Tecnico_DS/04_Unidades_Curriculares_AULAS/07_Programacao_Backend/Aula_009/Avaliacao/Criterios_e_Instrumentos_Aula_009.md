# Aula 9 — Critérios e instrumentos de avaliação

**BE-A009 · BE-SA2 (Etapa 3) · Status de produção: Aprovado (v0.1, 25/12/2026)**

Fundamentos:

- situação-problema (MSEP p. 116);
- funções da avaliação: diagnóstica e formativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- diagnóstico e mediação na prática docente (MSEP p. 152);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA2 (`../../Situacoes_de_Aprendizagem/BE-SA2.md`, seções 14 a 18).

> A avaliação desta aula é **formativa**, como está na linha BE-A009 do plano de ensino aprovado. Nenhum critério da SA2 é fechado hoje. O resultado de cada um é registrado na Aula 12. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA2 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 9) | Quando é avaliado |
|---|---|---|---|---|
| BE-SA2-CR01 | Dicotômico | BE-CT01 | **Segunda verificação, formativa:** agora com a interface e o polimorfismo | Entrega (Aula 12) |
| BE-SA2-CR02 | Dicotômico | BE-CT01 | Não aparece: o JSON é da Aula 11 | Entrega (Aula 12) |
| BE-SA2-CR03 | Dicotômico | BE-CT02 | O diagrama é atualizado para a versão 4. **Sem verificação do critério hoje** | Entrega (Aula 12) |
| BE-SA2-CR04 | Gradual | BE-CT03 | **Primeira verificação, formativa:** nenhuma sequência de `if` por tipo, nenhuma tabela repetida | Nível na Aula 12 |
| BE-SA2-CR05 | Gradual | BE-CS03 | **Terceira observação, sem nível:** a dupla que já tem um jeito de trabalhar | Nível na Aula 12 |

O texto do BE-SA2-CR01 é: "Herança, interface e polimorfismo são usados onde o problema pede: incluir o equipamento surpresa não exige mudar as classes que já existiam." O do BE-SA2-CR04: "Código limpo: sem repetição, sem sequência de if por tipo e com nomes que explicam (rubrica de 4 níveis)."

BE-CS03 não está na linha desta aula. Anote só se algo chamar a atenção.

## 2. O começo da aula (E1, 3 min)

- **O semáforo da Aula 8.** Conte os vermelhos das frases 1 a 3 e comece pela frase que mais teve. Uma pergunta para a turma e uma resposta curta bastam:

| Frase com mais vermelhos | A pergunta de 2 minutos |
|---|---|
| 1. O teste "é um" | "Todo mago é um guerreiro? Por que não?" |
| 2. As duas peças da derivada | "O que vem depois do nome da classe? E depois do construtor?" |
| 3. O `abstract` | "Dá para fazer `new Equipamento`? E isso é bom ou ruim?" |

- **O que ficou para hoje.** Anote as duplas com o diagrama versão 3 para terminar. Ele não trava a aula: o arquivo de hoje já traz as caixas dele.
- **V1 a V8 da Aula 8** de quem não foi visto: confira durante a preparação da AT05.

## 3. AT01 — Retomada

| Item | Descrição |
|---|---|
| **O que será avaliado** | Ler uma sequência de `if` e `else` e prever o resultado de dois métodos. |
| **Como será avaliado** | Individual, no papel, em 7 min. O aluno confere na tela em 4 min e corrige com outra cor. |
| **Instrumento** | A folha da AT01. **Sem nota e sem menção** (MSEP p. 125). |
| **Evidência esperada** | A tabela preenchida **antes** de executar e as cinco respostas. |
| **Estratégia de feedback** | Imediato: a tela. Depois, a decisão da tabela abaixo. |
| **Recuperação** | `if`, `else if` e `else`: Lógica, Aulas 6 e 7, Material Teórico. |

**O que fazer com o resultado.** Conte com as mãos levantadas, depois da conferência:

| Se mais de um terço da turma errou... | Faça ainda hoje |
|---|---|
| a tabela (o `Defender` da Nina) | Leia o `Defender` com a turma, com a Nina na mão: "é guerreiro? Não. Então?" |
| a pergunta 3 (o programa avisou?) | Volte a ela no passo 8 da AT03, com os erros na tela |
| a pergunta 4 (em quantos métodos mexer) | Conte no slide 7, com o dedo: uma fila para cada ação |

## 4. AT02 — O mesmo pedido

A dinâmica de grupo serve para introduzir um assunto e precisa ter objetivo claro (MSEP p. 121). Aqui o objetivo é um só: perceber que quem pede não precisa saber quem vai responder.

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT01: a ideia do polimorfismo, antes da palavra e do código. |
| **Como será avaliado** | Em grupos de quatro. Todos respondem ao mesmo pedido, cada um com a sua carta. |
| **Instrumento** | A tabela e as três perguntas da AT02, no caderno. Sem nota. |
| **Evidência esperada** | Três respostas escritas; o grupo diz que o pedido **não mudou** quando entrou a carta inventada. |
| **Estratégia de feedback** | Imediato: o grupo adivinha quem respondeu. Se ninguém adivinha, a resposta pode ser mais "do jeito" do papel. |
| **Recuperação** | Contínua: a mesma ideia volta no treino do time, na AT03 e na AT05. |

## 5. Lista V1 a V8 da AT05

| Item | Descrição |
|---|---|
| **O que será avaliado** | O polimorfismo e a interface no código (BE-CT01) e o código sem sequência de `if` por tipo (BE-CT03), em dupla. |
| **Como será avaliado** | Durante a E5, quando a dupla chama, o docente confere no computador dela (cerca de 4 min por dupla). **As duas pessoas respondem.** Quem não foi visto é conferido no início da Aula 10. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133. |
| **Evidência esperada** | A INSPEÇÃO DO DIA com oito linhas; os testes T1 a T4 anotados; o código; o diagrama e a imagem; o `git log`. |
| **Estratégia de feedback** | Na hora, uma pergunta por item que falta, sem dar a resposta. |
| **Recuperação** | Contínua: a AT07 (código para completar) e o desenho no papel, antes de programar, como pede a BE-SA2, seção 18. O que faltar é a primeira coisa da Aula 10. |

**Procedimento de conferência.**

1. **Execute** (V4 e V6). Oito linhas na inspeção; a PRENSA-11 está acima do limite por causa da vibração.
2. **Abra o `Program.cs`** (V2). Um `foreach` só na inspeção. Procure `if`: nenhum pergunta o tipo.
3. **Pergunte à pessoa que não digitou a Parte A:** "o que acontece se eu apagar o `Inspecionar` da `Torno`? Quem avisa?" (V1).
4. **Pergunte à pessoa que não digitou a Parte B:** "por que o quadro não herda de `Equipamento`?" (V3).
5. **Peça um teste na sua frente** (V5). Sugestão: o T2. "Por que não compila? A gente quer que compile?"
6. **Mostre a linha do `foreach`:** "e se a oficina comprar uma solda, o que muda aqui?".
7. **Abra o diagrama** (V7). Os dois triângulos tracejados encostam em quem?
8. **No Terminal** (V8): `git log --oneline` e `git shortlog -sn HEAD`.

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| V1 | `Equipamento` tem `public abstract string Inspecionar();`, e `Prensa` e `Torno` respondem com `override`. | | |
| V2 | A inspeção tem um `foreach` só. Não há `if` que pergunte o tipo, nem as tabelas PRENSAS e TORNOS. | | |
| V3 | `Equipamento` e `QuadroDeFerramentas` assinam `IInspecionavel`, e o quadro **não** herda de `Equipamento`. | | |
| V4 | A inspeção mostra oito linhas: cinco prensas, dois tornos e o quadro. | | |
| V5 | A contagem 30 é recusada, com o nome do quadro e a faixa na mensagem. O T2 e o T3 não compilam. | | |
| V6 | A PRENSA-11 aparece acima do limite com 85 °C e 9 mm/s, e o `foreach` é o mesmo da Parte B. | | |
| V7 | No diagrama, os dois triângulos das linhas tracejadas encostam na `IInspecionavel`; as caixas correspondem ao código. | | |
| V8 | O histórico mostra os quatro commits de hoje, com commits das **duas** pessoas. | | |

V1, V3, V4 e V5 são a segunda verificação do BE-SA2-CR01. V2 e V6 são a primeira do BE-SA2-CR04. V7 mantém o diagrama em dia, sem verificar o critério dele.

**Casos de dúvida** (propostas da v0.1, aprovadas em 25/12/2026):

- **`virtual` no lugar de `abstract` na `Equipamento`:** funciona, e V1 "ainda não". Pergunte: "e se alguém esquecer o torno, o programa avisa?". A troca é de uma palavra, mais apagar as chaves.
- **Sobrou a tabela PRENSAS "para conferir":** V2 "ainda não". Pergunte: "o que ela diz que a inspeção não diz?".
- **O quadro herda de `Equipamento`, com um ano inventado:** V3 "ainda não". Leia em voz alta: "todo quadro de ferramentas é um equipamento? Ele vai para a manutenção?".
- **O contrato tem mais coisas (`Ano`, `Status`):** V3 "ainda não", porque o quadro teria de inventar as respostas. "Quem percorre a lista precisa disso?"
- **A lista `prensas` e a lista `tornos` continuam no programa, só para encher a `equipamentos`:** V2 atende. Peça para juntar: são linhas que ninguém mais usa.
- **A dupla fez um `foreach` para os equipamentos e uma linha separada para o quadro:** a tela é igual. V2 "ainda não": "e se vierem cinco quadros?".
- **O `if` das duas medidas foi feito com dois `if`, um embaixo do outro:** atende, se a tela estiver certa. O `||` é mais curto.
- **O nome da variável do `foreach` continua `equipamento`, com o tipo `IInspecionavel`:** atende. Peça para renomear: o quadro não é um equipamento.
- **A linha tracejada está ao contrário:** V7 "ainda não". "Quem assina o contrato: a classe ou a interface?"
- **Só uma pessoa aparece no `git shortlog` com commits de hoje,** mas as duas trabalharam: V8 "ainda não". Veja se o `user.name` do computador é de quem digitou. Não se corrige o histórico.
- **O diagrama ficou para depois:** V7 é conferido no início da Aula 10.

**Exemplos de devolutiva, no computador da dupla:**

| Situação | Ponto forte | Ajuste |
|---|---|---|
| Tudo certo | "Chegou uma medida nova, e o relatório nem percebeu." | "Quais equipamentos estão acima do limite? Hoje é no olho. Pensem até a próxima aula." |
| Sobrou uma tabela separada | "Cada tipo já responde do seu jeito." | "Então quem ainda precisa saber que existe torno?" |
| O quadro virou equipamento | "O quadro entrou no relatório." | "Que ano vocês puseram nele? De onde veio?" |

## 6. A dupla: ficha de observação (BE-CS03)

**BE-CS03 — Demonstrar inteligência emocional** (PC p. 49). A ficha é a das Aulas 7 e 8. O docente só **anota o que viu ou ouviu**, sem nível e sem adjetivo.

| O que observar | Onde | Dupla | Fato anotado |
|---|---|---|---|
| Aceitaram apagar um código que uma das pessoas tinha escrito | AT05, Parte A | | |
| Quem não digita lê, confere e pergunta, sem tomar o teclado | AT05, todas as partes | | |
| Decidiram juntos se o quadro é um equipamento | AT05, Parte B | | |
| Numa divergência, os dois falaram antes de decidir | AT05, Partes A e B | | |
| Avisaram o envio e esperaram | AT05, fim das Partes A e C | | |

Hoje há um fato novo para procurar: **apagar o que o outro fez**. As tabelas PRENSAS e TORNOS foram digitadas na Aula 8. Veja se a dupla conversa antes de apagar.

## 7. Autoavaliação: o semáforo da aula e da dupla (E6)

Instrumento: a página "Fechamento" do caderno (MSEP p. 129). Seis frases e duas linhas para completar, 6 min, sem nota, **individual**. O docente recolhe, conta os vermelhos das frases 1 a 3 e começa a Aula 10 pela frase com mais vermelhos.

As frases 4 a 6 são as mesmas das Aulas 7 e 8. Leia as três folhas da mesma pessoa.

## 8. BE-NP1b — Atividade não presencial (5 h)

Atividade não presencial prevista no plano de ensino, entre as Aulas 9 e 11, com devolutiva na Aula 11. É **formativa**. O instrumento é a lista N1 a N6 do roteiro.

| Item | Atende quando... | Capacidade |
|---|---|---|
| N1 | Há três tipos escolhidos pelo aluno, sem copiar os da aula nem o Skatista. | BE-CT01 |
| N2 | Cada tipo herda de `Personagem` e passa o nome para a base. | BE-CT01 |
| N3 | Cada tipo tem um dado só dele, e esse dado aparece na resposta do `Agir`. | BE-CT01 |
| N4 | Nenhum `if` pergunta o tipo; a classe `Personagem` e os dois `foreach` não mudaram. | BE-CT01 |
| N5 | A explicação diz o que é comum e o que é próprio, com as palavras do aluno. | BE-CT01 |
| N6 | O projeto executa e foi entregue pelo meio combinado. | — |

- **Como conferir:** execute, compare a classe `Personagem` com a do ponto de partida e leia a meia página. Cerca de 3 min por aluno, durante as práticas das Aulas 10 e 11.
- **Devolutiva na Aula 11, em conversa em duplas** (BE-SA2, seção 4): cada pessoa lê o código da outra e conta o que entendeu. O docente acrescenta um ponto forte e um ajuste.
- **Quem não entregou:** combine o prazo e verifique o motivo. Falta de computador ou de internet é resolvida com horário no laboratório ou na biblioteca, combinado com a coordenação.
- **Um cuidado:** os personagens são inventados. Se alguém fez a caricatura de um colega, converse em particular e peça a troca antes da conversa em duplas.
- **Forma de entrega:** o repositório privado do aluno. A plataforma oficial e o registro das horas não presenciais dependem da unidade (PEN-09).

## 9. Observação das atividades de ensino (AT01, AT03, AT04 e AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- previram a barreira de magia da Nina, na AT01;
- escreveram o ataque do arqueiro sem ajuda, no passo 5 da AT03;
- levantaram SABE para a prensa e o quadro, na Parte A da AT04;
- escreveram a `Porta` sozinhos, no passo 7 da AT04;
- fizeram a AT06 e descobriram que o dado `Tipo` não é mais necessário.

Se menos da metade da turma escrever a `Porta` sozinha, faça a `QuadroDeFerramentas` da AT05 no projetor, junto com a turma, até o construtor.

## 10. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Dupla | AT05: V1 a V8 (quais "sim") | Ajuste pedido | Usou a AT07? | Diagrama terminado? | Fato anotado (BE-CS03) |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |

| Aluno | AT01: o que retomar | Frase 1, 2 ou 3 em vermelho? | Tema da BE-NP1b | Precisa de computador para a BE-NP1b? |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |
