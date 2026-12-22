# Gabarito — Aula 1 (LOG-A001) · v0.3

> **USO EXCLUSIVO DO DOCENTE. Não distribuir aos alunos nem copiar para as pastas de material do aluno.**
> Dados fictícios de `_fontes/sa1_dados.py` (fonte única da SA1). Diagramas de solução gerados por `_fontes/drawio_a001.py`, abertos e renderizados no draw.io em 17/12/2026. Os arquivos `.drawio` das soluções estão em `drawio/` e as imagens em `img/`, nesta pasta.

---

## 1. Avaliação diagnóstica (Parte C)

Cada questão vale 0, 1 ou 2. Total de 0 a 10.

| Questão | Resposta (2 pontos) | Parcial (1 ponto) |
|---|---|---|
| C1 | Pegar uma caixa vazia (1); Montar a caixa (2); Colocar 20 peças (3); Fechar a caixa com fita (4); Colar a etiqueta (5). Também vale 2: etiqueta (4) antes de fechar (5). | Só um par de passos trocado, fora o caso aceito. |
| C2 | **30** golpes por minuto (a velocidade sobe de 5 em 5). | Percebe o "de 5 em 5", mas erra a soma. |
| C3 | 600 − 18 = **582** peças boas. | Monta a subtração certa e erra a conta, ou acerta sem mostrar a conta. |
| C4 | A instrução diz **quantas** chapas, **quais** (código ou espessura) e **para onde** (qual prensa). Exemplo: "Pegue 10 chapas do código CH-2,0 no estoque e leve até a prensa P-02." | Traz só um ou dois desses três elementos. |
| C5 | **Não.** Se a prensa estivesse ligada, a luz verde estaria acesa. | Não há parcial: "Sim" e "Não dá para saber" valem 0. |

Faixas e uso: `../../Avaliacao/Criterios_e_Instrumentos_Aula_001.md`, seção 1.

---

## 2. AT01 — Preciso ou ambíguo?

| Item | Resposta | Por quê |
|---|---|---|
| 1. "Pegue umas peças da caixa." | **A** | Quantas? Quais? |
| 2. "Meça a espessura de 5 peças com o paquímetro." | **P** | Diz o quê, quantas e com quê. |
| 3. "Espere um pouco antes de ligar a prensa." | **A** | Quanto tempo é "um pouco"? |
| 4. "Anote na ficha a quantidade de peças refugadas." | **P** | Diz o quê e onde. |

Reescritas aceitas, exemplos: "Pegue 10 peças da caixa do lote 23." · "Espere 2 minutos antes de ligar a prensa." Qualquer reescrita com quantidade e identificação clara vale.

---

## 3. AT02 — Dinâmica

Não há resposta única. Pontos que a conversa deve alcançar, um por erro observado nos desenhos:

- **Ambiguidade:** "desenhe um retângulo" sem tamanho nem posição gera retângulos diferentes.
- **Passo faltando:** quem escreve esquece algo que, para ele, é "óbvio" (na Figura B, a linha de dobra).
- **Ordem:** "faça um círculo dentro do retângulo" antes de desenhar o retângulo.
- **Referência:** "no canto" — qual canto?
- **Conclusão:** o computador é o executor mais literal possível. O algoritmo precisa ser completo, preciso e ordenado.

Exemplo de instruções precisas para a **Figura A** (mostre depois da conversa):

1. No centro da folha, desenhe um retângulo deitado com 8 cm de largura e 4 cm de altura.
2. Dentro do retângulo, a 1 cm da lateral esquerda e na metade da altura, desenhe um círculo com 1 cm de diâmetro.
3. Faça o mesmo a 1 cm da lateral direita.
4. Exatamente no centro do retângulo, desenhe um quadrado com 1,5 cm de lado.

---

## 4. AT03 — O café da equipe (draw.io)

Arquivo de solução: `drawio/AT03_Fazer_Cafe_solucao.drawio`.

![Solução da AT03: fazer café](img/at03_fazer_cafe_solucao.png)

**Também está certo:** ferver a água depois de colocar o filtro e o pó (os passos 1, 2 e 3 podem trocar de lugar entre si). **Está errado:** despejar a água antes de colocar o pó no filtro, ou antes de fervê-la; servir antes de a água passar; qualquer caixa sem seta.

Pergunta para quem errou: "Para despejar a água quente sobre o pó, o que precisa ter acontecido antes?"

---

## 5. AT04 — Setup da prensa P-03

**Ordem de referência:** D, B, F, H, A, G, E, C.

| Ordem | Letra | Passo | Por quê |
|---|---|---|---|
| 1 | D | Consultar qual ferramenta deve ser montada | Saber o que fazer antes de começar. |
| 2 | B | Desligar a prensa | Segurança: ninguém mexe na máquina ligada. |
| 3 | F | Colocar cadeado e etiqueta de bloqueio | Segurança: ninguém religa a prensa por engano. |
| 4 | H | Soltar os grampos e retirar a ferramenta atual | Só com a prensa desligada e bloqueada. |
| 5 | A | Posicionar e fixar a nova ferramenta | Depois de retirar a antiga. |
| 6 | G | Retirar ferramentas manuais e pessoas da área | Antes de religar. |
| 7 | E | Remover o bloqueio e religar | Só com a área livre. |
| 8 | C | Golpe de teste e medir a primeira peça | Só com a prensa religada. |

**Também está certo:** D em qualquer posição antes de A (consultar a ordem de produção pode ser feito com a prensa já parada).

**Erros que exigem conversa:** H ou A antes de B e F (mexer na ferramenta sem desligar e bloquear); E antes de G (religar com pessoas na área); C antes de E.

**Desafio extra:** passos de segurança: B, F, G e E. B e F vêm antes de mexer na ferramenta porque protegem a mão do operador; G vem antes de E porque ninguém pode estar na área quando a prensa religar.

---

## 6. AT05 e AT07 — O diagrama das peças boas

Arquivo de solução: `drawio/AT05_Pecas_Boas_solucao.drawio` (vale para a AT05 e para a AT07).

![Solução da AT05 e da AT07](img/at05_pecas_boas_solucao.png)

**Teste com a ficha do turno A:**

| Passo | Valor |
|---|---|
| Ler as peças produzidas | 900 |
| Ler as peças refugadas | 27 |
| Calcular peças boas = produzidas − refugadas | 900 − 27 = 873 |
| Mostrar as peças boas | 873 peças |

**O número do líder:** 927 está **errado**. 927 = 900 + 27: o líder **somou** as refugadas em vez de subtrair. Ligação com a aula: o algoritmo precisa dizer exatamente qual conta fazer.

**Também está certo:** ler as refugadas antes das produzidas; escrever a conta com outras palavras ("Subtrair as refugadas das produzidas"); usar "Exibir" ou "Informar" em vez de "Mostrar".

### Orientações de correção

| Critério | Verifique | Erro típico → feedback |
|---|---|---|
| C1 | Início no topo, Fim embaixo, todas as caixas ligadas | Caixa solta → "Qual caixa vem antes desta? Ligue as duas com uma seta." |
| C2 | As duas leituras antes da conta; a conta antes de mostrar | Calcular antes de ler as refugadas → "Na hora de calcular, você já sabe quantas foram refugadas?" Sem caixa de mostrar → "Como o supervisor fica sabendo do resultado?" |
| C3 | Um verbo por caixa | "Ler as peças e calcular" → "Separe em duas caixas: cada caixa faz uma coisa." |
| C4 | 873 no teste; explica o 927 | Chegou a 927 → mesmo erro do líder: "Peças refugadas são peças a mais ou a menos?" Acha 873, mas não explica o 927 → "Que conta dá 927 com os números da ficha?" |

---

## 7. AT06 — Percentual de refugo

Arquivo de solução: `drawio/AT06_Percentual_de_Refugo_solucao.drawio`.

![Solução da AT06](img/at06_percentual_de_refugo_solucao.png)

**Teste:** 27 ÷ 900 × 100 = **3 %**.

**Também está certo:** calcular o percentual antes das peças boas, ou mostrar os dois resultados no fim, desde que cada "Mostrar" venha depois do seu "Calcular" e as duas leituras venham antes das contas. **Erro típico:** 0,03, porque esqueceu o "× 100".

---

## 8. Material Teórico — "Verifique o que aprendeu"

1. Sequência de passos, em ordem, para resolver um problema ou realizar uma tarefa. Aceite respostas com as próprias palavras que tragam "passos" e "ordem".
2. Respostas livres. Exemplos: receita, rotina de manhã, caminho até a escola; instrução de trabalho, troca de ferramenta, inspeção de peça.
3. Exemplo: "Coloque 5 litros de água no balde azul."
4. Porque, para calcular, o algoritmo precisa já ter os números. Eles chegam nos passos "Ler".
5. Resposta livre. Confira: passos em ordem, uma ação por passo, cada passo começando com verbo, com começo e fim. Modelos: `Atividades/drawio/Exemplo_Comecar_Partida_Videogame.drawio` e `Exemplo_Cobrar_Penalti.drawio`.
