# LOG-SA4 — A semana perdida da equipe de manutenção

> **Status de produção:** Aprovado pelo docente responsável em 15/12/2026 · **Versão:** v0.1 · **Categoria:** proposta da equipe. Empresa e dados fictícios, criados para fins didáticos.

## 1. Identificação

| Campo | Valor |
|---|---|
| Código | LOG-SA4 |
| Título | A semana perdida da equipe de manutenção |
| Estratégia | Estudo de caso (MSEP p. 116-117) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º (variante 3S, PC p. 23) |

## 2. Unidade curricular

Lógica de Programação e Algoritmos (LOG), 75 h, PC p. 29-31.

## 3. Carga horária

15 h = 4 encontros de 225 min (variante 3S).

## 4. Aulas relacionadas

- **LOG-A017** — Estudo de caso: a semana perdida
- **LOG-A018** — Branches e pull requests com revisão de código
- **LOG-A019** — Conflitos: provocar, entender e resolver
- **LOG-A020** — Parecer técnico, recuperação e fechamento da UC

## 5. Capacidades básicas

- **LOG-CB09** — Utilizar lógica de programação para a resolução de problemas *(PC p. 29)*
- **LOG-CB11** — Aplicar técnicas de código limpo (clean code) *(PC p. 30)*
- **LOG-CB13** — Utilizar o ambiente integrado de desenvolvimento (IDE) *(PC p. 30)*
- **LOG-CB14** — Criar repositórios Git locais e remotos para controle de versionamento *(PC p. 30)*

## 6. Capacidades socioemocionais

- **LOG-CS03** — Demonstrar inteligência emocional *(PC p. 30)*

## 7. Conhecimentos (ementa, PC p. 29-30)

- 3.8 Técnicas de código limpo (clean code)
- 6.1 Evolução
- 7 Versionamento em nuvem
- 7.1 Serviços
- 7.1.1 Github
- 7.1.2 BitBucket
- 7.1.3 Azure Repository
- 7.2 Pull Requests
- 7.3 Resolução de conflitos

## 8. Estratégia de aprendizagem desafiadora

Estudo de caso — MSEP p. 116-117. Escolha conforme MSEP 3.2.1.5, Etapa 2, b) (p. 137).

## 9. Contextualização profissional

Metalúrgica Horizonte (empresa fictícia): fabricante de peças estampadas para a indústria de máquinas agrícolas, com linha de prensas, três turnos e equipe própria de TI industrial.

Três técnicos mantinham o programa de monitoramento trocando arquivos por e-mail e pendrive. Em uma sexta-feira, uma versão antiga sobrescreveu as correções da semana e a linha ficou cinco dias sem alertas confiáveis. Houve discussão e acusações na equipe. A empresa adotou um serviço de versionamento em nuvem, um fluxo com branches e pull requests e uma regra de revisão de código. O caso é narrado com a solução adotada e os resultados dos três meses seguintes.

## 10. Desafio

Em equipes, analisem o caso: causas técnicas e comportamentais, a solução adotada e alternativas. Comparem GitHub, Bitbucket e Azure Repos para o contexto da empresa. Reproduzam o fluxo com o Monitor de Turno da SA3: cada integrante abre um pull request com uma melhoria, revisa o de um colega e resolve um conflito provocado. Concluam com um parecer técnico e um acordo de trabalho da equipe.

## 11. Resultados esperados

- Parecer técnico (1 a 2 páginas) sobre o caso
- Pull requests revisados e mesclados
- Conflito resolvido e documentado
- Acordo de trabalho da equipe

## 12. Recursos disponíveis

- Narrativa do caso (texto do docente)
- Repositórios no GitHub da SA3
- Documentação oficial dos três serviços
- Lista de verificação de revisão de código

## 13. Etapas de desenvolvimento

1. Leitura e análise do caso em equipe
2. Pesquisa comparativa orientada dos três serviços
3. Branches e pull requests com revisão
4. Conflito provocado e resolução
5. Redação do parecer técnico e do acordo de trabalho

## 14. Critérios de avaliação

Dicotômico = atende/não atende (escala de cotejo); gradual = rubrica com 4 níveis (MSEP p. 129-133). A conversão em menção ou nota depende do Regimento da unidade (PEN-04).

| Id | Tipo | Capacidades | Critério |
|---|---|---|---|
| LOG-SA4-CR01 | Dicotômico | LOG-CB14 | Abre pull request com título e descrição da mudança e responde aos comentários da revisão. |
| LOG-SA4-CR02 | Dicotômico | LOG-CB14, LOG-CB13 | Resolve o conflito de mesclagem preservando as duas alterações corretas e o programa volta a compilar e passar nos casos de teste. |
| LOG-SA4-CR03 | Dicotômico | LOG-CB09 | O parecer compara os três serviços em pelo menos três critérios e cita as fontes consultadas. |
| LOG-SA4-CR04 | Gradual | LOG-CB11 | A revisão de código aponta problemas de código limpo com sugestões concretas (rubrica de 4 níveis). |
| LOG-SA4-CR05 | Gradual | LOG-CS03 | Inteligência emocional: dá e recebe feedback de revisão com respeito e trata o conflito sem atribuir culpa (rubrica de 4 níveis). |

## 15. Instrumentos de avaliação

- Relatório: parecer técnico (MSEP p. 127-128)
- Lista de verificação do pull request e da mesclagem
- Ficha de observação da inteligência emocional
- Autoavaliação e avaliação por pares

## 16. Evidências

- Links dos pull requests
- Commit de mesclagem com o conflito resolvido
- Parecer técnico
- Acordo de trabalho assinado pela equipe

## 17. Orientações ao docente

- Estudo de caso (MSEP p. 116-117): apresentar a solução adotada e pedir que os alunos concordem, discordem ou proponham outra com argumentos técnicos.
- Branch, push, pull e clone não constam nominalmente da ementa; são conhecimentos instrumentais para 7.2 (pull requests) e 7.3 (conflitos).
- Preparar o conflito com antecedência (duas alterações na mesma linha do método de classificação).
- Fechar a UC com a ponte para Programação Back-End e Projetos de Software.

## 18. Estratégias de recuperação

Contínua: acompanhamento do fluxo de PR em cada equipe. Paralela: na aula 20, plantão de recuperação dos critérios ainda não atingidos nas SAs 1 a 4, enquanto os demais alunos realizam o desafio complementar; casos que persistirem seguem para o plano de estudos previsto no Regimento.

---
*Gerado por `_fontes/gerar_plano_log.py` em 15/12/2026. Alterações: registrar em `09_Historico_de_Alteracoes`.*