# BE-SA2 — Uma oficina, muitos equipamentos

> **Status de produção:** Proposta aguardando validação do docente responsável · **Versão:** v0.1 · **Categoria:** proposta da equipe. Empresas, pessoas e dados fictícios, criados para fins didáticos.

## 1. Identificação

| Campo | Valor |
|---|---|
| Código | BE-SA2 |
| Título | Uma oficina, muitos equipamentos |
| Estratégia | Situação-problema (MSEP p. 116) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 1º (variante 3S, PC p. 23) |

## 2. Unidade curricular

Programação Back-End (BE), 225 h, PC p. 48-51.

## 3. Carga horária

22,5 h presenciais (6 encontros de 225 min) + 5 h não presenciais = 27,5 h.

## 4. Aulas relacionadas

- **BE-A007** — Objetos que se juntam: composição, agregação e listas
- **BE-A008** — Herança e classe abstrata: prensa e torno são equipamentos
- **BE-A009** — Polimorfismo e interface: o mesmo pedido, respostas diferentes
- **BE-A010** — Consultas na lista (LINQ), classe interna e tipo anônimo
- **BE-A011** — JSON: salvar e carregar os objetos
- **BE-A012** — Entrega da SA2, apresentação e recuperação do semestre

Atividades não presenciais:

- **BE-NP1b — Personagens: cada um do seu jeito** (5 h, entre as aulas 9 e 11). Ler o roteiro (1 h), completar um projeto com três tipos de personagem que respondem de formas diferentes (3 h) e explicar por escrito o que é comum e o que é próprio (1 h). Evidência: projeto no repositório e explicação de meia página. Devolutiva na aula 11: conversa em duplas.

## 5. Capacidades técnicas

- **BE-CT01** — Utilizar o paradigma da programação orientada a objetos *(PC p. 48)*
- **BE-CT02** — Elaborar diagramas de classe *(PC p. 48)*
- **BE-CT03** — Aplicar técnicas de código limpo (clean code) *(PC p. 48)*

## 6. Capacidades socioemocionais

- **BE-CS03** — Demonstrar inteligência emocional *(PC p. 49)*

## 7. Conhecimentos (ementa, PC p. 48-50)

- 2.3 Padrão JSON
- 2.3.1 Sintaxe básica
- 2.3.2 Tipos de dados
- 2.3.3 Formatação
- 2.3.4 Coleção de objetos JSON
- 4.3.1 Abstrata
- 4.3.2 Interna
- 4.3.3 Anônima
- 4.5 Interface
- 4.6 Polimorfismo
- 4.8 Relacionamentos de objetos
- 4.8.1 Herança
- 4.8.2 Agregação
- 4.8.3 Composição
- 8.6 Manipulação de dados utilizando JSON

## 8. Estratégia de aprendizagem desafiadora

Situação-problema — MSEP p. 116. Escolha conforme MSEP 3.2.1.5, Etapa 2, b) (p. 137).

## 9. Contextualização profissional

Metalúrgica Horizonte (empresa fictícia): fabricante de peças estampadas para a indústria de máquinas agrícolas, com linha de prensas, três turnos e equipe própria de TI industrial. É a mesma empresa de Lógica: lá a turma fez o Monitor de Turno; aqui ela constrói o sistema da oficina de manutenção.

A Horizonte comprou tornos e a oficina passou a cuidar de prensas e tornos. Cada equipamento tem a sua inspeção: na prensa se confere temperatura e vibração; no torno, a rotação e o desgaste da ferramenta. Quem programou tratou tudo com uma sequência de if que cresce a cada compra e ninguém mais entende. Para piorar, o programa perde as ordens quando é fechado.

## 10. Desafio

Em dupla, reorganize o sistema para aceitar um novo tipo de equipamento sem mexer no que já funciona. Decida o que é comum a todos, o que é próprio de cada um e como os objetos se juntam. O sistema deve responder às perguntas do supervisor sobre as ordens e guardar tudo em arquivo. Na entrega, a dupla recebe um equipamento novo e mostra quanto precisou mudar para incluí-lo.

## 11. Resultados esperados

- Sistema da oficina em console, com pelo menos dois tipos de equipamento
- Arquivo JSON com as ordens gravadas
- Diagrama de classes atualizado
- Apresentação curta da dupla

## 12. Recursos disponíveis

- Visual Studio 2026 Community e .NET 10
- draw.io
- Git e repositório da dupla no GitHub
- Projeto com a sequência de if (entregue pronto)
- Arquivos JSON de exemplo, um deles com erro
- Cartões com as perguntas do supervisor

## 13. Etapas de desenvolvimento

1. Ligar ordens, serviços, equipes e técnicos (aula 7)
2. Separar o que é comum em Equipamento (aula 8)
3. Fazer cada tipo responder à inspeção do seu jeito (aula 9)
4. Consultar a lista de ordens (aula 10)
5. Gravar e recuperar em JSON (aula 11)
6. Incluir o equipamento surpresa, apresentar e entregar (aula 12)

## 14. Critérios de avaliação

Dicotômico = atende/não atende (escala de cotejo); gradual = rubrica com 4 níveis (MSEP p. 129-133). A conversão em menção ou nota depende do Regimento da unidade (PEN-04).

| Id | Tipo | Capacidades | Critério |
|---|---|---|---|
| BE-SA2-CR01 | Dicotômico | BE-CT01 | Herança, interface e polimorfismo são usados onde o problema pede: incluir o equipamento surpresa não exige mudar as classes que já existiam. |
| BE-SA2-CR02 | Dicotômico | BE-CT01 | As ordens gravadas em JSON voltam iguais quando o programa é aberto de novo, e o arquivo com erro não derruba o programa. |
| BE-SA2-CR03 | Dicotômico | BE-CT02 | O diagrama diferencia herança, agregação e composição e corresponde ao código. |
| BE-SA2-CR04 | Gradual | BE-CT03 | Código limpo: sem repetição, sem sequência de if por tipo e com nomes que explicam (rubrica de 4 níveis). |
| BE-SA2-CR05 | Gradual | BE-CS03 | Inteligência emocional: ouve, divide as tarefas e resolve as divergências da dupla com respeito (rubrica de 4 níveis). |

## 15. Instrumentos de avaliação

- Prova prática com o equipamento surpresa (aula 12)
- Lista de verificação do diagrama
- Rubrica de código limpo
- Ficha de observação da inteligência emocional
- Autoavaliação e avaliação por pares

## 16. Evidências

- Repositório da dupla com commits dos dois integrantes
- Arquivo JSON gerado pelo programa
- Diagrama atualizado
- Registro da apresentação

## 17. Orientações ao docente

- Treino antes do desafio, com exemplo do cotidiano: personagens de um jogo em que todos atacam, cada um do seu jeito.
- Classe anônima (4.3.3): em C# existe o tipo anônimo, que só reúne dados. A classe anônima que implementa uma interface é de linguagens como Java. Mostrar a diferença, sem cobrar decoração.
- Classe interna (4.3.2): em C# o nome é classe aninhada. Um exemplo curto basta.
- Polimorfismo e interface ficam na mesma aula porque respondem à mesma pergunta: como pedir a mesma coisa a objetos diferentes.
- Reservar a segunda metade da aula 12 para a recuperação do semestre.

## 18. Estratégias de recuperação

Contínua: a dupla mostra o diagrama antes de programar cada mudança. Paralela: na aula 12, recuperação dos critérios em aberto das SAs 1 e 2, com roteiro individual (MSEP p. 157).

---
*Gerado por `_fontes/gerar_plano_be.py` a partir de `_fontes/proposta_be.py`. Alterações: registrar em `09_Historico_de_Alteracoes`.*
