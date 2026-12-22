# Projeto integrador — proposta inicial

**Situação:** proposta v0.1, aguardando validação. Empresa, dados e personagens são fictícios, criados para fins didáticos.
**Base:**

- briefing, seção 9 (sistema de gestão e monitoramento industrial);
- MSEP, projeto integrador (p. 119-120) e estratégia de projeto (p. 118);
- Plano de Curso, SAs como fio condutor (p. 27) e distribuição de Projetos de Software (p. 23, 24 e 26).

## 1. Ideia central

**Horizonte Monitor** é o sistema de monitoramento da produção da *Metalúrgica Horizonte*, empresa fictícia que fabrica peças estampadas e tem linha de prensas e três turnos. A cada UC o sistema ganha uma camada nova:

- os cálculos do turno feitos em LOG viram regras de negócio em C#;
- as leituras das prensas passam a ser gravadas no SQL Server;
- sensores com ESP32 publicam por MQTT;
- o supervisor acompanha tudo por um painel web;
- o técnico de manutenção recebe alertas no celular.

A mesma empresa aparece nas SAs de LOG, mas **nenhuma SA depende do projeto integrador para ser avaliada**. Cada UC continua avaliando as suas próprias capacidades nas suas SAs (MSEP p. 119-120). Além disso, cada UC terá desafios independentes, fora da Metalúrgica, para ampliar o repertório (seção 4).

## 2. Evolução por semestre (variante de 3 semestres, PC p. 23)

| Semestre | UC | Contribuição para o Horizonte Monitor | Entregável |
|---|---|---|---|
| 1º | LOG | Algoritmos dos indicadores do turno, classificação de alerta da prensa, monitor de turno em console com leitura de CSV (LOG-SA1 a SA3) | Programas em C# versionados no GitHub |
| 1º | REQ | Entrevista simulada com o supervisor e o técnico de manutenção, briefing, requisitos funcionais e não funcionais, histórias de usuário, *backlog* inicial, protótipo no Figma | Documento de requisitos e protótipo |
| 1º | SO | Preparação dos ambientes: máquina virtual Ubuntu para os serviços, usuários e permissões, firewall, política de senhas do projeto | Roteiro de instalação e configuração |
| 1º | RED | Topologia da rede da fábrica no Packet Tracer; endereçamento das prensas; primeiro contato com o ESP32 e com MQTT | Projeto de rede da planta |
| 1º | MAR | Primeiras telas estáticas do painel do turno, a partir do protótipo | Páginas HTML e CSS |
| 1º (fim) | BE | Modelo de domínio em C# orientado a objetos: Máquina, Leitura, Turno, Alerta; diagrama de classes | Biblioteca de classes e diagrama |
| 2º | BD | Modelo e banco SQL Server: máquinas, leituras, turnos, paradas e ordens de produção; normalização, procedimentos e permissões | Script do banco e dicionário de dados |
| 2º | BE | API REST em ASP.NET Core para máquinas, leituras e alertas; Entity Framework Core; autenticação | API documentada (OpenAPI) e coleção de testes |
| 2º | FE | Interface em JavaScript/TypeScript que consome a API, depois migrada para React | Painel web (versão 1) |
| 2º | MAR | Responsividade e acessibilidade das telas | Telas revisadas |
| 2º | PRJ (45 h) | Abertura do projeto: Scrum, *backlog* consolidado a partir de REQ, arquitetura, organização do repositório, *sprints* 0 e 1 | Plano do projeto e arquitetura |
| 3º | FE | Painel do supervisor em React: indicadores por turno, gráfico das leituras, lista de alertas | Painel web (versão 2) |
| 3º | MOB | Aplicativo .NET MAUI do técnico de manutenção: alertas, detalhes da máquina, registro de atendimento | Aplicativo Android |
| 3º | IOT | ESP32 com sensores de temperatura e vibração → MQTT (Mosquitto) → ingestão na API; alternativa via HTTP | Protótipo do coletor |
| 3º | TST | Plano e casos de teste; testes unitários (xUnit), de API e de interface; relatório | Relatório de testes |
| 3º | PRJ (75 h + 15 h NP) | Integração das partes; contêineres; integração contínua; documentação; treinamento do usuário (perfil 3.2, PC p. 17); apresentação final | Sistema integrado, manual e apresentação |

**Variante de 4 semestres (PC p. 24).** A ordem é a mesma, mas Projetos de Software fica em três semestres (S2, S3 e S4, com 45 h cada), como descreve a p. 26:

- **S2:** abertura e arquitetura;
- **S3:** integração da API com o front-end;
- **S4:** IoT, mobile, testes e entrega final.

## 3. Pontos de integração entre UCs

| De | Para | O que passa |
|---|---|---|
| LOG | BE | Regras de cálculo dos indicadores e dos alertas, já testadas, viram métodos do domínio |
| REQ | PRJ, FE, MOB | Requisitos, histórias de usuário e protótipos |
| BD | BE | Esquema do banco e procedimentos |
| BE | FE, MOB, IOT | Contrato da API (OpenAPI) |
| RED, SO | IOT, PRJ | Rede, broker MQTT, servidor e permissões |
| TST | PRJ | Plano de testes e defeitos registrados |

**Quando uma parte atrasa.** As UCs seguintes não ficam paradas:

- FE e MOB trabalham com uma API simulada (arquivo JSON) que segue o contrato OpenAPI;
- IoT publica em um broker local, mesmo que a API ainda não esteja pronta.

## 4. Desafios independentes (fora do projeto integrador)

Os temas abaixo são **sugestões** para os planos de ensino de cada UC. Eles ampliam o repertório para outros segmentos:

| UC | Desafio sugerido |
|---|---|
| LOG | Conversor de unidades para a ferramentaria; calculadora de custo de produção |
| SO | Rotina de *backup* automatizada para um escritório de contabilidade |
| RED | Rede de um laboratório escolar com segmentação e serviços |
| REQ | Levantamento de requisitos para uma ONG local |
| BD | Banco de dados de uma biblioteca ou do almoxarifado de ferramentas |
| MAR | Página acessível de um evento da escola |
| BE | API de agendamento de salas |
| FE | Portfólio pessoal do aluno |
| MOB | Aplicativo de checklist de EPI |
| IOT | Estação de monitoramento ambiental da escola |
| TST | Testar um sistema com defeitos inseridos de propósito |

## 5. Avaliação

- **Nas UCs.** Cada UC avalia as suas capacidades nas suas SAs, inclusive quando a SA usa o Horizonte Monitor. A nota de uma UC não depende do desempenho em outra.
- **Em Projetos de Software.** A UC avalia as capacidades da própria ementa (PC p. 63-64): integração, documentação técnica, dependências e implantação, além das 7 competências socioemocionais.
- **Evidências.** Repositório, documentação e apresentação ficam no portfólio da turma.

## 6. O que precisa ser validado

1. O tema (monitoramento industrial) e a empresa fictícia única para o projeto integrador.
2. Os papéis de cada UC na tabela da seção 2, que precisam ser aceitos pelos docentes de cada UC.
3. A coordenação entre docentes: reunião de alinhamento no início de cada semestre e um repositório modelo da turma.
4. As contas e a infraestrutura: GitHub, nuvem e kits ESP32 (PEN-10 e PEN-11).
