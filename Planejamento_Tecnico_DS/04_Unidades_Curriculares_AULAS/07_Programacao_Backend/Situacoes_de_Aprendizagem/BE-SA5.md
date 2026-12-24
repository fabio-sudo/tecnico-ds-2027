# BE-SA5 — Painel da oficina

> **Status de produção:** Proposta aguardando validação do docente responsável · **Versão:** v0.1 · **Categoria:** proposta da equipe. Empresas, pessoas e dados fictícios, criados para fins didáticos.

## 1. Identificação

| Campo | Valor |
|---|---|
| Código | BE-SA5 |
| Título | Painel da oficina |
| Estratégia | Projeto (MSEP p. 118) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 2º (variante 3S, PC p. 23) |

## 2. Unidade curricular

Programação Back-End (BE), 225 h, PC p. 48-51.

## 3. Carga horária

45 h presenciais (12 encontros de 225 min) + 5 h não presenciais = 50 h.

## 4. Aulas relacionadas

- **BE-A035** — Padrão MVC: quem faz o quê
- **BE-A036** — Views com HTML e CSS: a lista de ordens na tela
- **BE-A037** — Formulários: entrada, validação e redirecionamento
- **BE-A038** — O cadastro completo no painel — Etapa 1
- **BE-A039** — Envio de arquivos: a foto da máquina parada
- **BE-A040** — Baixar arquivos: o tipo de mídia certo
- **BE-A041** — Relatórios: o resumo do mês
- **BE-A042** — JSON e XML: trocando dados com o fornecedor — Etapa 2
- **BE-A043** — Notificações: o servidor que avisa
- **BE-A044** — Aviso de ordem urgente no painel
- **BE-A045** — Revisão em pares e código limpo — Etapa 3
- **BE-A046** — Entrega e apresentação do painel — Etapa 4

Atividades não presenciais:

- **BE-NP2d — Uma tela a mais para a oficina** (5 h, entre as aulas 41 e 45). Escolher uma necessidade da oficina (1 h), desenhar a tela no papel (1 h) e programá-la no painel (3 h). Evidência: tela funcionando e desenho. Devolutiva na aula 45: entra na revisão em pares.

## 5. Capacidades técnicas

- **BE-CT03** — Aplicar técnicas de código limpo (clean code) *(PC p. 48)*
- **BE-CT06** — Definir os elementos de entrada, processamento e saída para a programação da aplicação web *(PC p. 48)*
- **BE-CT07** — Utilizar design patterns no desenvolvimento da aplicação web *(PC p. 48)*
- **BE-CT09** — Utilizar interações com base de dados para desenvolvimento de sistemas web *(PC p. 48)*
- **BE-CT10** — Transferir arquivos entre cliente e servidor por meio da aplicação web *(PC p. 48)*
- **BE-CT11** — Estabelecer envio de notificações entre cliente e servidor por meio de aplicação web *(PC p. 48)*
- **BE-CT12** — Desenvolver API (web services) para integração de dados entre plataformas *(PC p. 48)*
- **BE-CT13** — Desenvolver sistemas web de acordo com as regras de negócio estabelecidas *(PC p. 49)*

## 6. Capacidades socioemocionais

- **BE-CS03** — Demonstrar inteligência emocional *(PC p. 49)*

## 7. Conhecimentos (ementa, PC p. 48-50)

- 1.3 Características
- 1.4.3 Gerenciamento de dependências
- 2.3.1 Sintaxe básica
- 2.3.4 Coleção de objetos JSON
- 2.4.1 Sintaxe básica
- 3.3.2 Body parameters
- 3.4.6 Content-Type
- 3.5 Media Types
- 3.5.1 application
- 3.5.2 text
- 3.5.3 video
- 3.5.4 image
- 3.5.5 vnd
- 3.6.3 3XX - Redirecionamento
- 5.1 Diagrama de classes
- 6 Padrão de desenvolvimento MVC
- 6.1 Definição
- 6.2 Aplicabilidade
- 6.3 Design patterns
- 8.2 CRUD
- 8.3 Transferência de arquivos locais para ambiente servidor
- 8.4 Geração de relatórios
- 8.5 Manipulação de dados utilizando XML
- 8.6 Manipulação de dados utilizando JSON

## 8. Estratégia de aprendizagem desafiadora

Projeto — MSEP p. 118. Escolha conforme MSEP 3.2.1.5, Etapa 2, b) (p. 137).

## 9. Contextualização profissional

Metalúrgica Horizonte (empresa fictícia): fabricante de peças estampadas para a indústria de máquinas agrícolas, com linha de prensas, três turnos e equipe própria de TI industrial. É a mesma empresa de Lógica: lá a turma fez o Monitor de Turno; aqui ela constrói o sistema da oficina de manutenção.

A API está pronta, mas a oficina não trabalha com JSON: precisa de tela. Hoje as fotos das máquinas paradas ficam espalhadas nos celulares, o relatório do mês é digitado de novo e uma ordem urgente só é percebida quando alguém olha a lista. O fornecedor de peças ainda manda a tabela de itens em XML.

## 10. Desafio

Desenvolva, em quatro etapas, o painel web da oficina, usando o padrão MVC e as mesmas regras da API: (1) lista e cadastro completo; (2) fotos, relatório e troca de dados com o fornecedor; (3) avisos de ordem urgente e revisão de código entre duplas; (4) apresentação a uma banca que faz o papel da oficina. Decida o que aparece primeiro na tela e por quê.

## 11. Resultados esperados

- Painel web da oficina com cadastro completo
- Envio e entrega de arquivos
- Relatório mensal e troca de dados em XML e JSON
- Aviso de ordem urgente em tempo real
- Pull request revisado por outra dupla

## 12. Recursos disponíveis

- Visual Studio 2026 Community e .NET 10
- ASP.NET Core MVC e SignalR
- API e banco da SA4
- HTML e CSS produzidos em Linguagem de Marcação
- Arquivo XML do fornecedor (fictício)
- Imagens de teste (fictícias)
- Git e repositório da dupla no GitHub
- Quadro Kanban do projeto

## 13. Etapas de desenvolvimento

1. Etapa 1 (aulas 35 a 38): páginas, formulários e cadastro completo
2. Etapa 2 (aulas 39 a 42): arquivos, relatório, XML e JSON
3. Etapa 3 (aulas 43 a 45): avisos e revisão em pares
4. Etapa 4 (aula 46): apresentação à banca

## 14. Critérios de avaliação

Dicotômico = atende/não atende (escala de cotejo); gradual = rubrica com 4 níveis (MSEP p. 129-133). A conversão em menção ou nota depende do Regimento da unidade (PEN-04).

| Id | Tipo | Capacidades | Critério |
|---|---|---|---|
| BE-SA5-CR01 | Dicotômico | BE-CT13, BE-CT09 | O painel lista, abre, altera, conclui e cancela ordens no banco, obedecendo às mesmas regras da API. |
| BE-SA5-CR02 | Dicotômico | BE-CT06 | Os formulários mostram a mensagem de erro no campo certo e não gravam dado inválido. |
| BE-SA5-CR03 | Dicotômico | BE-CT10 | A foto é enviada, guardada e exibida; arquivo de tipo ou tamanho não permitido é recusado. |
| BE-SA5-CR04 | Dicotômico | BE-CT11 | Uma ordem urgente aberta pela API aparece nos painéis abertos sem recarregar a página. |
| BE-SA5-CR05 | Dicotômico | BE-CT12 | O sistema importa o XML do fornecedor e exporta o pedido em JSON com os dados corretos. |
| BE-SA5-CR06 | Gradual | BE-CT07, BE-CT03 | As responsabilidades estão separadas em Model, View e Controller, e o código melhorou depois da revisão (rubrica de 4 níveis). |
| BE-SA5-CR07 | Gradual | BE-CS03 | Inteligência emocional: dá e recebe a revisão com respeito e defende as escolhas sem se fechar às críticas (rubrica de 4 níveis). |

## 15. Instrumentos de avaliação

- Portfólio das entregas por etapa (MSEP p. 128)
- Prova prática e apresentação à banca (aula 46)
- Lista de verificação do painel
- Rubrica de organização do código
- Ficha de observação da inteligência emocional
- Autoavaliação e avaliação por pares

## 16. Evidências

- Commits e entregas das quatro etapas
- Pull request com os comentários da revisão
- Relatório gerado pelo sistema
- Arquivos importado e exportado
- Registro da apresentação

## 17. Orientações ao docente

- Treino antes do desafio, com exemplo do cotidiano: painel do campeonato, com tabela, foto do time e aviso de gol.
- O painel fica no mesmo projeto da API e usa o mesmo serviço: a turma vê que a regra está escrita em um lugar só.
- Front-End trata de JavaScript em paralelo. Na aula 43, o trecho de JavaScript do aviso é entregue pronto e comentado.
- Fotos: usar só as imagens fictícias do material, sem fotos de pessoas.
- Seguir as recomendações oficiais de envio de arquivos: limitar tipo e tamanho, trocar o nome e guardar fora da pasta do programa.

## 18. Estratégias de recuperação

Contínua: conferência de cada etapa com a dupla antes da seguinte. Paralela: refazer, no painel do campeonato, a função que não atingiu o critério (MSEP p. 157).

---
*Gerado por `_fontes/gerar_plano_be.py` a partir de `_fontes/proposta_be.py`. Alterações: registrar em `09_Historico_de_Alteracoes`.*
