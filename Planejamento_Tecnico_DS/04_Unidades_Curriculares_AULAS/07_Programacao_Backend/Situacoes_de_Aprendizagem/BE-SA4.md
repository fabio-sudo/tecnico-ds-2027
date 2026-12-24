# BE-SA4 — API de ordens de serviço

> **Status de produção:** Proposta aguardando validação do docente responsável · **Versão:** v0.1 · **Categoria:** proposta da equipe. Empresas, pessoas e dados fictícios, criados para fins didáticos.

## 1. Identificação

| Campo | Valor |
|---|---|
| Código | BE-SA4 |
| Título | API de ordens de serviço |
| Estratégia | Projeto (MSEP p. 118) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 2º (variante 3S, PC p. 23) |

## 2. Unidade curricular

Programação Back-End (BE), 225 h, PC p. 48-51.

## 3. Carga horária

60 h presenciais (16 encontros de 225 min) + 10 h não presenciais = 70 h.

## 4. Aulas relacionadas

- **BE-A019** — Projeto da API: planejamento e primeira rota
- **BE-A020** — GET: listar e buscar ordens
- **BE-A021** — POST: abrir uma ordem com dados validados
- **BE-A022** — PUT, PATCH e DELETE: o ciclo completo da ordem
- **BE-A023** — Regras de negócio no serviço: injeção de dependência
- **BE-A024** — Padrão Repository e banco de dados de memória
- **BE-A025** — Documentação da API: Swagger, Postman e Insomnia — Etapa 1
- **BE-A026** — Testes unitários das regras de negócio
- **BE-A027** — A API pronta para o Front-End: erros padronizados e CORS
- **BE-A028** — Teste de integração: a API inteira à prova
- **BE-A029** — O modelo do sistema: diagrama e relacionamentos — Etapa 2
- **BE-A030** — Conexão com o SQL Server
- **BE-A031** — Migrations: o banco também tem versão
- **BE-A032** — CRUD no banco e chamadas assíncronas
- **BE-A033** — Relacionamentos e consultas no banco — Etapa 3
- **BE-A034** — Entrega e apresentação da API — Etapa 4

Atividades não presenciais:

- **BE-NP2b — A coleção de testes da minha API** (5 h, entre as aulas 22 e 25). Escrever os casos certos e errados de cada rota (2 h), montar a coleção do Postman (2 h) e anotar os defeitos encontrados (1 h). Evidência: coleção exportada no repositório e lista de defeitos. Devolutiva na aula 25: a coleção entra na Etapa 1.
- **BE-NP2c — README e perguntas do supervisor** (5 h, entre as aulas 31 e 34). Escrever o README de instalação (2 h), seguir o próprio README em uma pasta limpa (1 h) e responder a três perguntas do supervisor com consultas (2 h). Evidência: README e consultas no repositório. Devolutiva na aula 34: outra dupla testa o README.

## 5. Capacidades técnicas

- **BE-CT02** — Elaborar diagramas de classe *(PC p. 48)*
- **BE-CT03** — Aplicar técnicas de código limpo (clean code) *(PC p. 48)*
- **BE-CT05** — Preparar o ambiente necessário ao desenvolvimento back-end para a plataforma web *(PC p. 48)*
- **BE-CT06** — Definir os elementos de entrada, processamento e saída para a programação da aplicação web *(PC p. 48)*
- **BE-CT07** — Utilizar design patterns no desenvolvimento da aplicação web *(PC p. 48)*
- **BE-CT09** — Utilizar interações com base de dados para desenvolvimento de sistemas web *(PC p. 48)*
- **BE-CT12** — Desenvolver API (web services) para integração de dados entre plataformas *(PC p. 48)*
- **BE-CT13** — Desenvolver sistemas web de acordo com as regras de negócio estabelecidas *(PC p. 49)*

## 6. Capacidades socioemocionais

- **BE-CS01** — Demonstrar autogestão *(PC p. 49)*

## 7. Conhecimentos (ementa, PC p. 48-51)

- 1.4.1 Instalação e configuração
- 1.4.2 Recursos e interfaces
- 1.4.3 Gerenciamento de dependências
- 2.2 REST
- 2.2.1 Recursos
- 2.2.2 Semântica da URL REST
- 3.2 Métodos HTTP
- 3.2.1 GET
- 3.2.2 POST
- 3.2.3 PUT
- 3.2.4 DELETE
- 3.2.5 PATCH
- 3.2.6 OPTIONS
- 3.3.1 Query parameters
- 3.3.2 Body parameters
- 3.4.6 Content-Type
- 3.4.7 application/json
- 3.6 Códigos de status
- 3.6.2 2XX - Códigos de sucesso
- 3.6.4 4XX - Erros originados no cliente
- 3.6.5 5XX - Erros originados no servidor
- 4.3.5 Métodos
- 4.5 Interface
- 4.8 Relacionamentos de objetos
- 4.8.2 Agregação
- 4.8.3 Composição
- 5.1 Diagrama de classes
- 5.2 Documentação de API
- 5.2.1 Swagger
- 5.2.2 Postman
- 5.2.3 Insomnia
- 6.3 Design patterns
- 7.4 Criação de projetos utilizando framework
- 8 Persistência de dados
- 8.1 Conexão com base de dados
- 8.2 CRUD
- 8.7 Banco de dados de memória
- 8.8 Versionamento do banco de dados

## 8. Estratégia de aprendizagem desafiadora

Projeto — MSEP p. 118. Escolha conforme MSEP 3.2.1.5, Etapa 2, b) (p. 137).

## 9. Contextualização profissional

Metalúrgica Horizonte (empresa fictícia): fabricante de peças estampadas para a indústria de máquinas agrícolas, com linha de prensas, três turnos e equipe própria de TI industrial. É a mesma empresa de Lógica: lá a turma fez o Monitor de Turno; aqui ela constrói o sistema da oficina de manutenção.

Com o framework escolhido, a Horizonte aprovou o projeto. A primeira entrega é a API da oficina: o serviço que guarda as ordens e atende o painel do supervisor, as páginas feitas em Front-End e, no próximo semestre, o aplicativo dos técnicos. Uma regra é inegociável: nenhuma ordem pode ser concluída sem técnico e sem data.

## 10. Desafio

Desenvolva, em quatro etapas com entregas parciais, a API de ordens de serviço: (1) rotas funcionando com os dados em memória e documentadas; (2) regras testadas, erros padronizados e modelo do banco; (3) dados no SQL Server, com o banco versionado; (4) entrega, em que outra dupla baixa, roda e testa a API usando só o que está escrito.

## 11. Resultados esperados

- API de ordens de serviço com CRUD, regras de negócio e SQL Server
- Documentação no Swagger e coleção do Postman
- Projeto de testes
- Migrations e README no repositório
- Diagrama de classes do sistema
- Apresentação da dupla

## 12. Recursos disponíveis

- Visual Studio 2026 Community e .NET 10
- ASP.NET Core e Entity Framework Core 10
- SQL Server e SQL Server Management Studio
- Swagger, Postman e Insomnia
- xUnit
- draw.io
- Git e repositório da dupla no GitHub
- Quadro Kanban do projeto
- Projeto de teste de integração (entregue pronto, para completar)

## 13. Etapas de desenvolvimento

1. Etapa 1 (aulas 19 a 25): API em memória, com regras no serviço e documentação
2. Etapa 2 (aulas 26 a 29): testes, erros padronizados e modelo do sistema
3. Etapa 3 (aulas 30 a 33): SQL Server, migrations, CRUD e consultas
4. Etapa 4 (aula 34): teste cruzado entre duplas e apresentação

## 14. Critérios de avaliação

Dicotômico = atende/não atende (escala de cotejo); gradual = rubrica com 4 níveis (MSEP p. 129-133). A conversão em menção ou nota depende do Regimento da unidade (PEN-04).

| Id | Tipo | Capacidades | Critério |
|---|---|---|---|
| BE-SA4-CR01 | Dicotômico | BE-CT12 | Todas as rotas da coleção respondem com o código de status e o formato combinados. |
| BE-SA4-CR02 | Dicotômico | BE-CT06 | A tabela de entrada, processamento e saída corresponde à API, e dado inválido é recusado com 400. |
| BE-SA4-CR03 | Dicotômico | BE-CT13 | As regras de negócio são cumpridas e têm teste: não se conclui ordem sem técnico e sem data. |
| BE-SA4-CR04 | Dicotômico | BE-CT09 | O banco é criado do zero só com as migrations do repositório, e os dados continuam lá depois de reiniciar a API. |
| BE-SA4-CR05 | Dicotômico | BE-CT05 | Outra dupla baixa o projeto e o coloca para rodar seguindo apenas o README. |
| BE-SA4-CR06 | Dicotômico | BE-CT02 | O diagrama de classes corresponde ao modelo do sistema e às tabelas. |
| BE-SA4-CR07 | Gradual | BE-CT07, BE-CT03 | Controller, serviço e repositório têm cada um a sua responsabilidade, com nomes claros e sem repetição (rubrica de 4 níveis). |
| BE-SA4-CR08 | Gradual | BE-CS01 | Autogestão: mantém o quadro em dia, cumpre as entregas parciais e replaneja quando atrasa (rubrica de 4 níveis). |

## 15. Instrumentos de avaliação

- Portfólio das entregas por etapa (MSEP p. 128)
- Prova prática e teste cruzado (aula 34)
- Lista de verificação da API
- Rubrica de organização do código
- Ficha de observação da autogestão
- Autoavaliação

## 16. Evidências

- Commits e entregas das quatro etapas
- Coleção do Postman com o resultado da execução
- Resultado dos testes
- Pasta de migrations
- Quadro do projeto
- Registro da apresentação

## 17. Orientações ao docente

- Treino antes do desafio, com exemplo do cotidiano: API de um campeonato, com times, partidas e placares.
- Depende de Banco de Dados: até a aula 32, a turma precisa ter criado tabelas com chaves e feito SELECT, INSERT, UPDATE e DELETE naquela unidade. Se atrasar, adiantar as aulas 35 e 36 e voltar.
- O banco de memória do Entity Framework Core é passo didático. A documentação oficial diz para não usá-lo fora de teste e, mesmo em teste, recomenda outras opções. Isso deve ser dito à turma.
- Testes, injeção de dependência e programação assíncrona não estão nominalmente na ementa. Entram como meio, por exigência do briefing; os testes unitários também estão no perfil profissional (padrão 1.2.2, PC p. 14).
- A senha do banco nunca vai para o repositório.

## 18. Estratégias de recuperação

Contínua: cada etapa é revista antes da seguinte, com devolutiva por critério. Paralela: roteiro individual para refazer a etapa não atingida em um projeto menor, com prazo combinado (MSEP p. 157).

---
*Gerado por `_fontes/gerar_plano_be.py` a partir de `_fontes/proposta_be.py`. Alterações: registrar em `09_Historico_de_Alteracoes`.*
