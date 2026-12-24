# LOG-SA3 — Monitor de turno: histórico de leituras das prensas

> **Status de produção:** Aprovado pelo docente responsável em 15/12/2026 · **Versão:** v0.1 · **Categoria:** proposta da equipe. Empresa e dados fictícios, criados para fins didáticos.

## 1. Identificação

| Campo | Valor |
|---|---|
| Código | LOG-SA3 |
| Título | Monitor de turno: histórico de leituras das prensas |
| Estratégia | Projeto (MSEP p. 118) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º (variante 3S, PC p. 23) |

## 2. Unidade curricular

Lógica de Programação e Algoritmos (LOG), 75 h, PC p. 29-31.

## 3. Carga horária

30 h = 8 encontros de 225 min (variante 3S).

## 4. Aulas relacionadas

- **LOG-A009** — Projeto Monitor de Turno: planejamento e laço while
- **LOG-A010** — Laço for, contadores e acumuladores — Etapa 1
- **LOG-A011** — Vetores: as leituras do turno
- **LOG-A012** — Matrizes: máquinas × horas — Etapa 2
- **LOG-A013** — Lendo o arquivo do coletor (CSV) e gerenciando dependências
- **LOG-A014** — Gerando o relatório e limpando o código — Etapa 3
- **LOG-A015** — Versionamento em nuvem: publicando no GitHub
- **LOG-A016** — Entrega e apresentação do Monitor de Turno — Etapa 4

## 5. Capacidades básicas

- **LOG-CB03** — Criar estruturas de repetição para executar um conjunto de instruções várias vezes *(PC p. 29)*
- **LOG-CB06** — Utilizar operadores aritméticos para realizar cálculos em expressões numéricas *(PC p. 29)*
- **LOG-CB09** — Utilizar lógica de programação para a resolução de problemas *(PC p. 29)*
- **LOG-CB10** — Utilizar vetores e matrizes na elaboração do programa *(PC p. 30)*
- **LOG-CB11** — Aplicar técnicas de código limpo (clean code) *(PC p. 30)*
- **LOG-CB12** — Manipular os diferentes tipos de dados na elaboração de programas *(PC p. 30)*
- **LOG-CB13** — Utilizar o ambiente integrado de desenvolvimento (IDE) *(PC p. 30)*
- **LOG-CB14** — Criar repositórios Git locais e remotos para controle de versionamento *(PC p. 30)*

## 6. Capacidades socioemocionais

- **LOG-CS04** — Demonstrar autonomia *(PC p. 30)*

## 7. Conhecimentos (ementa, PC p. 29-30)

- 1.2.3 Repetição
- 3.5 Laços de repetição
- 3.5.1 Contador (for)
- 3.5.2 Condicional (while)
- 3.6 Vetores
- 3.7 Matrizes
- 3.8 Técnicas de código limpo (clean code)
- 4.2 Gerenciamento de dependências
- 5 Manipulação de arquivos
- 5.1 Escrita
- 5.2 Leitura
- 7 Versionamento em nuvem
- 7.1 Serviços
- 7.1.1 Github

## 8. Estratégia de aprendizagem desafiadora

Projeto — MSEP p. 118. Escolha conforme MSEP 3.2.1.5, Etapa 2, b) (p. 137).

## 9. Contextualização profissional

Metalúrgica Horizonte (empresa fictícia): fabricante de peças estampadas para a indústria de máquinas agrícolas, com linha de prensas, três turnos e equipe própria de TI industrial.

A manutenção quer entender o comportamento das prensas durante o turno. Um coletor grava, a cada hora, as leituras de temperatura e vibração de cada máquina em um arquivo CSV, mas ninguém consegue analisar os dados. O supervisor pediu uma ferramenta que mostre estatísticas por máquina e por hora, destaque os alertas e gere um relatório do turno.

## 10. Desafio

Desenvolva, em quatro etapas com entregas parciais, o Monitor de Turno: (1) menu e entrada validada com laços; (2) estatísticas com vetores e a tabela máquina × hora em matriz; (3) leitura do CSV do coletor e gravação do relatório; (4) código limpo, README e publicação no GitHub, seguida de apresentação do produto.

## 11. Resultados esperados

- Aplicação console Monitor de Turno
- Arquivo relatorio_turno.txt gerado pelo programa
- Repositório remoto no GitHub com README
- Apresentação de 5 minutos

## 12. Recursos disponíveis

- Visual Studio
- Git e conta no GitHub (criada pelo próprio aluno)
- Arquivo leituras_turno.csv fornecido pelo docente
- Quadro Kanban simples da turma

## 13. Etapas de desenvolvimento

1. Etapa 1 (aula 10): menu e validação de entrada com while e for
2. Etapa 2 (aula 12): vetores de leituras e matriz máquina × hora com totais
3. Etapa 3 (aula 14): leitura do CSV, tratamento de erros e gravação do relatório
4. Etapa 4 (aulas 15 e 16): refatoração com código limpo, README, publicação e apresentação

## 14. Critérios de avaliação

Dicotômico = atende/não atende (escala de cotejo); gradual = rubrica com 4 níveis (MSEP p. 129-133). A conversão em menção ou nota depende do Regimento da unidade (PEN-04).

| Id | Tipo | Capacidades | Critério |
|---|---|---|---|
| LOG-SA3-CR01 | Dicotômico | LOG-CB03 | Usa laço de repetição para validar a entrada e para percorrer as leituras, sem repetir blocos de código. |
| LOG-SA3-CR02 | Dicotômico | LOG-CB10, LOG-CB06 | Armazena as leituras em vetor e a tabela máquina × hora em matriz e calcula média, máxima, mínima e totais corretamente nos dados de teste. |
| LOG-SA3-CR03 | Dicotômico | LOG-CB12, LOG-CB09 | Lê o CSV fornecido e grava o relatório; trata arquivo ausente e linha inválida sem encerrar o programa de forma abrupta. |
| LOG-SA3-CR04 | Gradual | LOG-CB11 | Código limpo: nomes significativos, métodos curtos com uma responsabilidade e sem números mágicos (rubrica de 4 níveis). |
| LOG-SA3-CR05 | Dicotômico | LOG-CB14 | O repositório remoto no GitHub tem README e commits correspondentes às quatro etapas. |
| LOG-SA3-CR06 | Gradual | LOG-CS04 | Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis). |

## 15. Instrumentos de avaliação

- Portfólio das entregas por etapa (MSEP p. 128)
- Prova prática: execução e apresentação do produto
- Rubrica de código limpo
- Ficha de observação da autonomia
- Autoavaliação

## 16. Evidências

- Commits de cada etapa
- Saída do programa com os dados de teste
- relatorio_turno.txt
- README publicado
- Registro da apresentação

## 17. Orientações ao docente

- Projeto (MSEP p. 118): manter entregas e prazos espaçados e acompanhar cada etapa no quadro Kanban.
- Métodos (funções) não constam nominalmente da ementa de LOG: tratá-los como meio para o código limpo (conhecimento 3.8) sem aprofundar parâmetros por referência.
- Usar cultura invariante ao converter números do CSV (ponto decimal) e discutir o problema com a cultura pt-BR.
- Em 4.2 (gerenciamento de dependências), demonstrar o NuGet com um pacote simples, sem torná-lo obrigatório no projeto.

## 18. Estratégias de recuperação

Contínua: revisão da etapa entregue antes da etapa seguinte, com devolutiva por critério. Paralela: plano de estudos com novo conjunto de dados e entregas por etapa, negociado com o aluno (MSEP p. 157).

---
*Gerado por `_fontes/gerar_plano_log.py` em 15/12/2026. Alterações: registrar em `09_Historico_de_Alteracoes`.*