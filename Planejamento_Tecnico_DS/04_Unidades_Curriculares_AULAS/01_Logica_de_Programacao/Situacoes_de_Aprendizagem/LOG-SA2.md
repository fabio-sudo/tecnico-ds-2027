# LOG-SA2 — Alerta de condição da prensa P-07

> **Status de produção:** Aprovado pelo docente responsável em 15/12/2026 · **Versão:** v0.1 · **Categoria:** proposta da equipe. Empresa e dados fictícios, criados para fins didáticos.

## 1. Identificação

| Campo | Valor |
|---|---|
| Código | LOG-SA2 |
| Título | Alerta de condição da prensa P-07 |
| Estratégia | Situação-problema (MSEP p. 116) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º (variante 3S, PC p. 23) |

## 2. Unidade curricular

Lógica de Programação e Algoritmos (LOG), 75 h, PC p. 29-31.

## 3. Carga horária

15 h = 4 encontros de 225 min (variante 3S).

## 4. Aulas relacionadas

- **LOG-A005** — Git local: versionando o trabalho; apresentação da SA2
- **LOG-A006** — Decisões: if/else, operadores lógicos e tabela-verdade
- **LOG-A007** — Decisões encadeadas, teste de mesa e depuração
- **LOG-A008** — Entrega da SA2: classificador da P-07

## 5. Capacidades básicas

- **LOG-CB02** — Utilizar tomada de decisão para elaboração do algoritmo *(PC p. 29)*
- **LOG-CB04** — Representar algoritmos por meio de fluxogramas, seguindo as convenções de símbolos e conexões *(PC p. 29)*
- **LOG-CB07** — Aplicar operadores lógicos para avaliar e combinar condições booleanas *(PC p. 29)*
- **LOG-CB08** — Utilizar estruturas condicionais para executar instruções com base em uma condição *(PC p. 29)*
- **LOG-CB09** — Utilizar lógica de programação para a resolução de problemas *(PC p. 29)*
- **LOG-CB13** — Utilizar o ambiente integrado de desenvolvimento (IDE) *(PC p. 30)*
- **LOG-CB14** — Criar repositórios Git locais e remotos para controle de versionamento *(PC p. 30)*

## 6. Capacidades socioemocionais

- **LOG-CS02** — Demonstrar pensamento analítico *(PC p. 30)*

## 7. Conhecimentos (ementa, PC p. 29-30)

- 1.2.2 Seleção
- 1.3 Fluxogramas
- 3.3.3 Lógicos
- 3.4 Condicionais
- 3.4.1 Simples
- 3.4.2 Composta
- 3.4.3 Encadeada
- 4.3 Recursos e interfaces
- 6 Git - Sistema de controle de versões distribuído
- 6.1 Evolução
- 6.2 Comandos iniciais
- 6.2.1 Init
- 6.2.2 Add
- 6.2.3 Status
- 6.2.4 Config
- 6.2.5 Commit
- 6.2.6 Log

## 8. Estratégia de aprendizagem desafiadora

Situação-problema — MSEP p. 116. Escolha conforme MSEP 3.2.1.5, Etapa 2, b) (p. 137).

## 9. Contextualização profissional

Metalúrgica Horizonte (empresa fictícia): fabricante de peças estampadas para a indústria de máquinas agrícolas, com linha de prensas, três turnos e equipe própria de TI industrial.

A prensa hidráulica P-07 tem sensores de temperatura do óleo e de vibração. A manutenção definiu, para esta situação didática, três faixas: CRÍTICO quando a temperatura é maior ou igual a 85 °C ou a vibração é maior ou igual a 11 mm/s; ATENÇÃO quando a temperatura é maior ou igual a 70 °C ou a vibração é maior ou igual a 7 mm/s; NORMAL nos demais casos. Os operadores consultam uma tabela impressa e já interpretaram leituras de forma errada, o que causou uma parada não programada.

## 10. Desafio

Elabore o algoritmo e o fluxograma da classificação e implemente um programa que leia as duas leituras, recuse valores inválidos e informe a faixa. A equipe recebeu também uma versão antiga do programa que classifica errado alguns valores: encontre o defeito com o depurador. Todo o trabalho deve ficar versionado em um repositório Git local, com um commit por etapa.

## 11. Resultados esperados

- Fluxograma com decisões coerente com o código
- Programa classificador em C#
- Teste de mesa com os valores-limite (70; 85; 7; 11)
- Relato do defeito encontrado
- Repositório Git local com histórico de commits

## 12. Recursos disponíveis

- Visual Studio com depurador
- Git instalado no laboratório
- draw.io
- Bateria de casos de teste e versão defeituosa fornecidas pelo docente

## 13. Etapas de desenvolvimento

1. Colocar a solução da SA1 sob controle de versão (git init, add, commit)
2. Decompor a regra em condições e montar a tabela-verdade
3. Desenhar o fluxograma com decisões
4. Implementar a classificação com if/else e operadores lógicos
5. Fazer o teste de mesa com os valores-limite
6. Depurar a versão defeituosa e registrar a causa
7. Entregar com o histórico de commits

## 14. Critérios de avaliação

Dicotômico = atende/não atende (escala de cotejo); gradual = rubrica com 4 níveis (MSEP p. 129-133). A conversão em menção ou nota depende do Regimento da unidade (PEN-04).

| Id | Tipo | Capacidades | Critério |
|---|---|---|---|
| LOG-SA2-CR01 | Dicotômico | LOG-CB02, LOG-CB08 | Classifica corretamente todos os casos da bateria, inclusive os valores-limite 70 °C, 85 °C, 7 mm/s e 11 mm/s. |
| LOG-SA2-CR02 | Dicotômico | LOG-CB07 | Combina as condições de temperatura e vibração com o operador lógico adequado (qualquer um dos sensores aciona a faixa). |
| LOG-SA2-CR03 | Dicotômico | LOG-CB04 | O fluxograma usa o símbolo de decisão com saídas rotuladas e corresponde à ordem dos testes no código. |
| LOG-SA2-CR04 | Dicotômico | LOG-CB13 | Usa ponto de interrupção e inspeção de variáveis para localizar o defeito da versão fornecida e registra a linha e a causa. |
| LOG-SA2-CR05 | Dicotômico | LOG-CB14 | O repositório local tem pelo menos quatro commits cujas mensagens descrevem a mudança feita. |
| LOG-SA2-CR06 | Gradual | LOG-CS02 | Pensamento analítico: decompõe a regra em condições e justifica a ordem dos testes (rubrica de 4 níveis). |

## 15. Instrumentos de avaliação

- Prova prática com bateria de casos de teste
- Lista de verificação do repositório (saída do git log)
- Ficha de observação do pensamento analítico
- Autoavaliação

## 16. Evidências

- Fluxograma
- Código-fonte e saída dos casos de teste
- Tabela do teste de mesa
- Registro do defeito (linha, causa, correção)
- Histórico do git log

## 17. Orientações ao docente

- Os limites 70/85 °C e 7/11 mm/s são didáticos: deixar claro aos alunos que não são norma técnica.
- Explorar a ordem das condições: testar ATENÇÃO antes de CRÍTICO é o erro mais comum.
- O defeito da versão antiga deve ser de comparação (> em vez de >=) para exigir o uso do depurador.
- Operadores relacionais não aparecem nominalmente no item 3.3 da ementa; tratá-los como conhecimento instrumental para 3.4 (condicionais).

## 18. Estratégias de recuperação

Contínua: correção comentada do teste de mesa em duplas. Paralela: nova regra (compressor de ar com pressão e temperatura) com os mesmos critérios, conforme o Regimento da unidade.

---
*Gerado por `_fontes/gerar_plano_log.py` em 15/12/2026. Alterações: registrar em `09_Historico_de_Alteracoes`.*