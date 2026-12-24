# BE-SA1 — Da planilha ao objeto: o cadastro da oficina

> **Status de produção:** Proposta aguardando validação do docente responsável · **Versão:** v0.1 · **Categoria:** proposta da equipe. Empresas, pessoas e dados fictícios, criados para fins didáticos.

## 1. Identificação

| Campo | Valor |
|---|---|
| Código | BE-SA1 |
| Título | Da planilha ao objeto: o cadastro da oficina |
| Estratégia | Situação-problema (MSEP p. 116) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 1º (variante 3S, PC p. 23) |

## 2. Unidade curricular

Programação Back-End (BE), 225 h, PC p. 48-51.

## 3. Carga horária

22,5 h presenciais (6 encontros de 225 min) + 5 h não presenciais = 27,5 h.

## 4. Aulas relacionadas

- **BE-A001** — Classes e objetos: dos vetores soltos à ficha da máquina
- **BE-A002** — Métodos e construtor: o objeto que sabe fazer
- **BE-A003** — Encapsulamento: o dado protegido
- **BE-A004** — Enumerações e organização em pacotes: a ordem de serviço
- **BE-A005** — Diagrama de classes no draw.io
- **BE-A006** — Entrega da SA1: cadastro da oficina

Atividades não presenciais:

- **BE-NP1a — Minha ficha: um cadastro com o meu tema** (5 h, entre as aulas 3 e 5). Ler o roteiro (1 h), criar duas classes protegidas sobre um tema escolhido, como time, jogo ou coleção (3 h), e desenhar as duas classes à mão ou no draw.io (1 h). Evidência: projeto no repositório e desenho das classes. Devolutiva na aula 5: o desenho é a base do diagrama.

## 5. Capacidades técnicas

- **BE-CT01** — Utilizar o paradigma da programação orientada a objetos *(PC p. 48)*
- **BE-CT02** — Elaborar diagramas de classe *(PC p. 48)*
- **BE-CT03** — Aplicar técnicas de código limpo (clean code) *(PC p. 48)*

## 6. Capacidades socioemocionais

- **BE-CS02** — Demonstrar pensamento analítico *(PC p. 49)*

## 7. Conhecimentos (ementa, PC p. 49-50)

- 4 Programação orientada a objetos
- 4.1 Definição
- 4.2 Pacotes
- 4.3 Classes
- 4.3.4 Atributos
- 4.3.5 Métodos
- 4.3.6 Modificadores de acesso (encapsulamento)
- 4.4 Objetos
- 4.7 Enumerações
- 4.8 Relacionamentos de objetos
- 5 Documentação
- 5.1 Diagrama de classes

## 8. Estratégia de aprendizagem desafiadora

Situação-problema — MSEP p. 116. Escolha conforme MSEP 3.2.1.5, Etapa 2, b) (p. 137).

## 9. Contextualização profissional

Metalúrgica Horizonte (empresa fictícia): fabricante de peças estampadas para a indústria de máquinas agrícolas, com linha de prensas, três turnos e equipe própria de TI industrial. É a mesma empresa de Lógica: lá a turma fez o Monitor de Turno; aqui ela constrói o sistema da oficina de manutenção.

A oficina de manutenção controla máquinas e ordens de serviço em uma planilha. Na semana passada alguém ordenou só uma das colunas: o limite da PRENSA-02 foi parar na linha da PRENSA-05 e uma ordem foi dada como concluída sem que ninguém soubesse quem fez o serviço. O programa antigo tem o mesmo defeito, porque guarda nome, limite e status em vetores separados. O supervisor quer um cadastro em que os dados de cada máquina e de cada ordem andem juntos e em que não se consiga gravar um dado sem sentido.

## 10. Desafio

Construa um programa de console em que cada máquina e cada ordem de serviço seja um objeto que protege os próprios dados. Decida quais dados cada classe guarda, o que ela sabe fazer e o que ela deve recusar. Registre as decisões em um diagrama de classes e prove, com uma tabela de testes, que o programa não aceita dado inválido.

## 11. Resultados esperados

- Programa de console com as classes Maquina e OrdemDeServico
- Diagrama de classes no draw.io, coerente com o código
- Tabela de casos de teste preenchida

## 12. Recursos disponíveis

- Visual Studio 2026 Community e .NET 10
- draw.io
- Git e repositório do aluno no GitHub
- Projeto inicial com o cadastro em vetores paralelos (entregue pronto)
- Planilha da oficina com dados fictícios

## 13. Etapas de desenvolvimento

1. Ler a planilha, achar o defeito e propor as classes (aula 1)
2. Dar comportamento e proteção à máquina (aulas 2 e 3)
3. Criar a ordem de serviço com status e organizar o projeto (aula 4)
4. Desenhar e conferir o diagrama de classes (aula 5)
5. Testar e entregar (aula 6)

## 14. Critérios de avaliação

Dicotômico = atende/não atende (escala de cotejo); gradual = rubrica com 4 níveis (MSEP p. 129-133). A conversão em menção ou nota depende do Regimento da unidade (PEN-04).

| Id | Tipo | Capacidades | Critério |
|---|---|---|---|
| BE-SA1-CR01 | Dicotômico | BE-CT01 | As classes Maquina e OrdemDeServico reúnem os dados e os métodos do assunto, e o programa usa objetos no lugar dos vetores paralelos. |
| BE-SA1-CR02 | Dicotômico | BE-CT01 | Os dados estão protegidos: a tentativa de gravar valor inválido é recusada em todos os casos da tabela de testes. |
| BE-SA1-CR03 | Dicotômico | BE-CT02 | O diagrama mostra classes, atributos, métodos e visibilidade e corresponde ao código entregue. |
| BE-SA1-CR04 | Gradual | BE-CT03 | Código limpo: nomes que explicam, métodos curtos e uma responsabilidade por classe (rubrica de 4 níveis). |
| BE-SA1-CR05 | Gradual | BE-CS02 | Pensamento analítico: separa o problema em partes e explica por que cada dado ficou em cada classe (rubrica de 4 níveis). |

## 15. Instrumentos de avaliação

- Prova prática (aula 6)
- Lista de verificação do diagrama
- Rubrica de código limpo
- Ficha de observação do pensamento analítico
- Autoavaliação

## 16. Evidências

- Projeto no repositório, com commits por aula
- Arquivo do diagrama e a imagem exportada
- Tabela de casos de teste

## 17. Orientações ao docente

- Treino antes do desafio, com exemplo do cotidiano: ficha de um jogador de futebol ou de um personagem de videogame.
- A aula 1 ainda não usa métodos: no cronograma simulado, Lógica chega aos métodos na LOG-A014, entre a aula 1 e a aula 2 de Back-End.
- Apresentar um conceito por vez, sempre primeiro no treino e depois na oficina.
- Em C#, "pacote" corresponde a namespace e a projeto; mostrar a palavra da ementa e a palavra da linguagem.
- Exceções entram como meio para recusar dado inválido, sem virar assunto próprio.

## 18. Estratégias de recuperação

Contínua: conferência do objeto no fim de cada aula, com devolutiva na hora. Paralela: reconstruir o cadastro com outro tema (biblioteca ou loja de jogos), em passos menores, até o critério não atingido ser demonstrado (MSEP p. 157).

---
*Gerado por `_fontes/gerar_plano_be.py` a partir de `_fontes/proposta_be.py`. Alterações: registrar em `09_Historico_de_Alteracoes`.*
