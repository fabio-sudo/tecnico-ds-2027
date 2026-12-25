# Proposta de sequência tecnológica

**Situação:** proposta, aguardando validação. As versões, licenças e políticas de suporte foram consultadas nas páginas oficiais em 15/12/2026 (Swagger UI, Insomnia e SignalR, em 24/12/2026, com a aprovação do plano de ensino de Back-End), e a coluna "Verificação" diz como cada uma foi conferida. Para tecnologias que serão usadas só em 2028, a versão será confirmada perto do início da UC.

## 1. Critérios usados

1. **Prioridade do Plano de Curso.** Toda tecnologia está ligada a uma capacidade ou conhecimento da ementa, com página. As recomendações metodológicas das ementas citam ferramentas como *exemplos* ("recomenda-se"); não são obrigações. Quando o projeto escolhe outra ferramenta, ela é classificada como **escolha do projeto compatível com a ementa**, nunca como exigência do Plano.
2. **Exigências do briefing.** C# em LOG e em Back-End; SQL Server e SSMS em Banco de Dados; HTML5, CSS3, JavaScript e TypeScript em Front-End; .NET MAUI como preferência em Mobile; ESP32, MQTT e HTTP em IoT.
3. **Progressão.** Nenhuma tecnologia avançada antes da base:
   - TypeScript depois de JavaScript;
   - framework depois do DOM;
   - Entity Framework depois de SQL;
   - Docker depois de Sistemas Operacionais e Redes;
   - nuvem só em IoT e Projetos.
4. **Estabilidade.** Versões com suporte durante o período do curso (fev/2027 a jun/2028 na variante de 3 semestres) e licença compatível com o uso em sala de aula.
5. **Uma linguagem principal.** C# vai de LOG a Mobile e Testes. Isso reduz a carga cognitiva e aprofunda a linguagem.

## 2. Sequência por semestre (variante de 3 semestres, PC p. 23)

| Semestre | UC | Tecnologias, em ordem de introdução |
|---|---|---|
| 1º | LOG | Pseudocódigo e fluxograma (draw.io) → C# com .NET 10 em aplicação console → Visual Studio 2026 Community, .NET CLI e depurador → Git local → GitHub |
| 1º | SO | Windows e Ubuntu LTS em máquinas virtuais → terminal (PowerShell e bash) → usuários, permissões, firewall e PSI → WSL2 (enriquecimento) |
| 1º | RED | Endereçamento e protocolos (HTTP/HTTPS, MQTT) → Cisco Packet Tracer → primeiro contato com ESP32 (arquitetura de hardware em IoT) |
| 1º | REQ | Briefing, requisitos funcionais e não funcionais → Design Thinking → Scrum e Kanban (GitHub Projects ou Trello) → casos de uso UML → protótipo no Figma |
| 1º | MAR | HTML5 semântico → CSS3 (box model, flexbox, grid) → VS Code → do protótipo no Figma para a página |
| 1º (fim) | BE | C# orientado a objetos: classes, encapsulamento, herança, coleções, JSON, diagrama de classes (draw.io) |
| 2º | BD | Modelagem conceitual e lógica → normalização → SQL Server 2025 Developer e SSMS 22 → DDL, DML e consultas → visões, procedimentos e permissões → comparação com banco não relacional (emulador do Cosmos DB, enriquecimento) |
| 2º | BE | HTTP e REST, com Postman e Insomnia → ASP.NET Core 10 Web API → Swagger e OpenAPI → xUnit → Entity Framework Core 10 com SQL Server, depois de BD ter tratado SQL → MVC → envio de arquivos e avisos com SignalR → autenticação, autorização e OWASP Top 10 → publicação na rede do laboratório |
| 2º | FE | JavaScript moderno → DOM e eventos → fetch consumindo a API de BE → TypeScript → React com Vite (início) |
| 2º | MAR | Responsividade e acessibilidade |
| 2º | PRJ | Scrum aplicado ao projeto integrador, GitHub Projects e documentação |
| 3º | FE | React com TypeScript: componentes, estado, rotas e consumo de API; acessibilidade e UX |
| 3º | MOB | .NET MAUI com emulador Android → consumo da API → armazenamento local → testes unitários (xUnit) → empacotamento |
| 3º | IOT | ESP32 com Arduino core (C/C++) → sensores → MQTT com Mosquitto → HTTP para a API em C# → MQTTnet no back-end → integração em nuvem, se houver contas |
| 3º | TST | Plano e casos de teste → xUnit → testes de API (Postman) → testes de interface (Playwright) → relatório |
| 3º | PRJ | Docker (SQL Server e Mosquitto em contêiner) → GitHub Actions (CI) → publicação, em Azure se houver contas → apresentação |

Na variante de 4 semestres (PC p. 24) a ordem é a mesma, só muda a distribuição pelos semestres: BE no 2º e no 3º; FE e MOB no 3º e no 4º; IoT e TST no 4º.

## 3. Front-End: React ou Angular

| Critério | React 19 (com Vite e TypeScript) | Angular 22 |
|---|---|---|
| Natureza | Biblioteca de interface; rotas e estado vêm de bibliotecas à parte | Framework completo: rotas, formulários, HTTP e injeção de dependência inclusos |
| Conceitos necessários para o primeiro app | Componentes, props, estado, efeitos | Componentes, templates, injeção de dependência, serviços, roteador, *signals* e RxJS |
| Relação com JavaScript | JSX fica perto do JavaScript que o aluno acabou de aprender | Exige TypeScript e decoradores desde o início |
| Afinidade com C# | Média | Alta (classes, injeção de dependência, tipagem) |
| Ciclo de versões | Sem calendário fixo de fim de suporte; 19.3 publicado em set/2026 | Uma versão principal por ano a partir da 22 (jun/2026), com 24 meses de suporte ativo + LTS |
| Licença | MIT | MIT |
| Encaixe na carga de FE (150 h, das quais boa parte vai para JavaScript, DOM e TypeScript) | Bom: sobra tempo para consumir a API, acessibilidade e UX (capacidades de FE, PC p. 52) | Apertado: a curva de entrada consome as horas de framework |

**Recomendação: React com TypeScript e Vite.** Os motivos:

- **Carga horária.** FE tem 150 h, e uma parte grande vai para JavaScript, DOM e TypeScript antes do framework. Com React, o tempo que sobra cabe nas capacidades da ementa de usar frameworks (capacidade 7, PC p. 52), consumir APIs, acessibilidade e UX.
- **Integração.** O front-end se integra com a API em ASP.NET Core sem acoplar as duas tecnologias.
- **Quando Angular faria sentido.** Se a unidade tiver docentes e materiais já consolidados em Angular, ele continua compatível com a ementa e pode ser adotado pela coordenação.
- **O que entra como enriquecimento.** Next.js e bibliotecas de estado global não entram no conteúdo obrigatório.

## 4. Pontos de atenção

- **.NET MAUI.** A política oficial dá suporte ao MAUI 10 até 11/05/2027, então ele não cobre a UC de Mobile, que acontece em 2028. A versão deve ser definida no 2º semestre de 2027, consultando a política de suporte do MAUI. A UC exige virtualização de hardware nos computadores para o emulador Android; o desenvolvimento para iOS exige Mac e fica fora do escopo.
- **.NET 10 (LTS).** O suporte vai até 14/11/2028 e cobre todo o curso nas duas variantes. O .NET 11, lançado em 10/11/2026, é STS e não é necessário.
- **Visual Studio 2026 Community.** É gratuito para estudantes e sala de aula, conforme a página oficial, e só roda no Windows. O uso no laboratório deve ser confirmado com a TI da unidade (PEN-05). A alternativa é o VS Code com o C# Dev Kit. O módulo da SA1, feito antes do briefing, usava o VS Code e será ajustado depois da aprovação.
- **SQL Server 2025.** A edição Developer é gratuita para uso não produtivo, o que inclui desenvolvimento e ensino. A Express é gratuita e limita o banco a 50 GB e o buffer pool a 1.410 MB. A recomendação é a Developer no laboratório.
- **Postman.** Desde março de 2026, o plano gratuito vale para um único usuário e não permite criar equipes. Para o aluno usar individualmente, isso basta. Para trabalho em equipe, a alternativa é usar arquivos `.http` no Visual Studio e versioná-los no Git.
- **Docker Desktop.** É gratuito para educação e pequenas empresas, mas a política de licença da instituição precisa ser confirmada. A alternativa é o Docker Engine no WSL2 (Apache 2.0).
- **Contas de alunos.** GitHub Education, Azure for Students, Figma Education e Cisco Networking Academy dependem da política da unidade (PEN-10). Sem contas de nuvem, a publicação e o IoT usam um broker MQTT e uma API locais.
- **Simulação de IoT.** Se faltarem kits de ESP32 (PEN-11), um simulador como o Wokwi pode servir de alternativa. **Verificação pendente**: a ferramenta ainda não foi avaliada.

## 5. Tecnologias, classificação e verificação

| Código | Tecnologia | Classificação | UCs | Relação com o Plano | Versão de referência | Licença e suporte | Verificação |
|---|---|---|---|---|---|---|---|
| TEC-DOTNET | C# e .NET 10 (LTS) — SDK | Escolha do projeto compatível com a ementa | LOG, BE, MOB, TST | LOG conhecimento 2 Linguagem de programação (p. 29); BE capacidade 8 Definir os frameworks (p. 48) | .NET 10 (LTS), lançado em 11/11/2025 | Código aberto (MIT). Suporte oficial até 14/11/2028 | Verificada na política oficial; SDK 10.0.100 instalado e testado neste computador |
| TEC-VS | Visual Studio 2026 Community (versão 18.x) | Escolha do projeto compatível com a ementa | LOG, BE, MOB, TST | LOG capacidade 13 Utilizar o IDE e conhecimento 4 (p. 30); MOB recomendação cita Visual Studio (p. 56) | Visual Studio 2026 (18.x) | Gratuito para estudantes, sala de aula e indivíduos (página oficial). Uso no laboratório: confirmar os termos com a TI da unidade | Licença verificada na página oficial; não instalado neste computador |
| TEC-CLI | .NET CLI e terminal integrado | Escolha do projeto compatível com a ementa | LOG, BE | LOG conhecimento 4.3 Recursos e interfaces (p. 30) | Incluída no SDK do .NET 10 | MIT | Instalada e testada neste computador |
| TEC-GIT | Git | Citada no Plano de Curso | LOG, BE, FE, MOB, PRJ | LOG capacidade 14 e conhecimento 6 (p. 30) | Git 2.51 | Código aberto (GPLv2) | Instalado e testado neste computador (2.51.2) |
| TEC-GITHUB | GitHub (com comparação Bitbucket e Azure Repos) | Citada no Plano de Curso | LOG, BE, FE, MOB, PRJ | LOG conhecimentos 7.1.1 a 7.1.3, 7.2 e 7.3 (p. 30) | Serviço em nuvem | Plano gratuito; GitHub Education para estudantes | Página oficial respondeu (HTTP 200) |
| TEC-DRAWIO | draw.io (diagrams.net) | Escolha do projeto compatível com a ementa | LOG, REQ, BE, PRJ | LOG capacidade 4 Fluxogramas (p. 29); BE capacidade 2 Diagramas de classe (p. 48) | Web e desktop | Código aberto (Apache 2.0) | Usado neste computador (capturas do módulo SA1) |
| TEC-PSEUDO | Fluxogramas e pseudocódigo | Citada no Plano de Curso | LOG | LOG capacidades 1 e 4; conhecimentos 1.1 a 1.3 (p. 29) | — | — | Conteúdo da ementa |
| TEC-VM | Máquinas virtuais (Hyper-V ou VirtualBox) com Windows e Ubuntu LTS | Escolha do projeto compatível com a ementa | SO | SO capacidade 2 Instalar SO em máquinas virtuais (p. 38) | Ubuntu LTS vigente | Hyper-V incluso no Windows Pro/Education; VirtualBox GPLv3 | Página oficial respondeu (HTTP 200) |
| TEC-WSL | WSL2 (Linux no Windows) | Enriquecimento curricular | SO, BE | Relacionado a SO capacidades 3 e 4 (p. 38) | WSL 2 | Gratuito (Windows) | Página oficial respondeu (HTTP 200) |
| TEC-PT | Cisco Packet Tracer | Escolha do projeto compatível com a ementa | RED | RED capacidades 1, 2, 3 e 5 (p. 35) | Versão vigente na Cisco Networking Academy | Gratuito com conta na Networking Academy | Página oficial respondeu (HTTP 200) |
| TEC-MQTT | MQTT com broker Eclipse Mosquitto | Citada no Plano de Curso | RED, IOT | RED conhecimento 2.3 (p. 35); IoT conhecimento 4.1 (p. 58) | MQTT 3.1.1/5.0; Mosquitto 2.x | Mosquitto: EPL 2.0/EDL 1.0 | Páginas oficiais responderam (HTTP 200) |
| TEC-ESP32 | ESP32 com Arduino core (C/C++) | Citada no Plano de Curso | RED, IOT | IoT recomendação cita ESP32, Arduino IDE, PlatformIO e C/C++ (p. 59); RED capacidade 4 (p. 35) | arduino-esp32 3.3.x | LGPL 2.1 (arduino-esp32) | Documentação oficial respondeu (HTTP 200) |
| TEC-HTML | HTML5 e CSS3 | Citada no Plano de Curso | MAR, FE | MAR conhecimentos 4 HTML (p. 44) e 5 Estilização (p. 46) | Padrões vivos (WHATWG/W3C) | Padrão aberto | MDN respondeu (HTTP 200) |
| TEC-VSCODE | Visual Studio Code | Citada no Plano de Curso | MAR, FE, IOT | Recomendações de MAR (p. 47), FE (p. 53) e IoT (p. 59) | Versão mensal vigente | Gratuito | Instalado neste computador |
| TEC-FIGMA | Figma | Escolha do projeto compatível com a ementa | REQ, MAR, FE, MOB | MAR capacidade 8 e FE capacidade 3 Ferramentas gráficas (p. 44 e 52) | Serviço em nuvem | Plano Education para estudantes e educadores (elegibilidade a confirmar) | Página oficial respondeu (HTTP 200) |
| TEC-SQLSERVER | SQL Server 2025 (Developer ou Express) | Citada no Plano de Curso | BD, BE, PRJ | BD recomendação cita SQLserver (p. 43); BD capacidades 1 a 13 (p. 41) | SQL Server 2025 (17.x) | Developer: gratuito, uso não produtivo. Express: gratuito, banco até 50 GB e buffer pool de 1.410 MB | Verificada na documentação oficial |
| TEC-SSMS | SQL Server Management Studio 22 | Escolha do projeto compatível com a ementa | BD, BE | BD capacidade 2 Configurar o ambiente (p. 41) | SSMS 22 (GA) | Gratuito | Verificada nas notas de versão oficiais |
| TEC-COSMOS | Azure Cosmos DB (emulador local) | Enriquecimento curricular | BD | Ligado a BD capacidade 1 (relacionais e não relacionais, p. 41) | Emulador local | Emulador gratuito | Página oficial respondeu (HTTP 200) |
| TEC-ASPNET | ASP.NET Core 10 (Web API e MVC) | Escolha do projeto compatível com a ementa | BE, PRJ | BE conhecimentos 6 MVC e 7 Frameworks (p. 50); capacidade 12 API (p. 48) | ASP.NET Core 10 | MIT | Página oficial respondeu (HTTP 200) |
| TEC-EFCORE | Entity Framework Core 10 | Escolha do projeto compatível com a ementa | BE, PRJ | BE capacidade 9 e conhecimento 8 Persistência de dados (p. 48-50) | EF Core 10 | MIT | Página oficial respondeu (HTTP 200) |
| TEC-OPENAPI | OpenAPI no ASP.NET Core | Escolha do projeto compatível com a ementa | BE | BE conhecimento 5.2 Documentação de API (p. 50) | Microsoft.AspNetCore.OpenApi 10 | MIT | Página oficial respondeu (HTTP 200) |
| TEC-POSTMAN | Postman | Citada no Plano de Curso | BE, MOB, TST | BE conhecimento 5.2.2 Postman (p. 50) | Aplicativo desktop vigente | Plano gratuito limitado a 1 usuário desde março/2026 (sem equipes) | Verificada na documentação oficial |
| TEC-SWAGGER | Swagger UI no ASP.NET Core | Citada no Plano de Curso | BE | BE conhecimento 5.2.1 Swagger (p. 50) | Swashbuckle.AspNetCore 10.2.3 | MIT | Página oficial respondeu (HTTP 200) em 24/12/2026; testado neste computador com o .NET 10 |
| TEC-INSOMNIA | Insomnia | Citada no Plano de Curso | BE | BE conhecimento 5.2.3 Insomnia (p. 50) | Aplicativo desktop vigente | Uso sem conta: a confirmar no laboratório (PEN-05) | Página oficial respondeu (HTTP 200) em 24/12/2026; não instalado neste computador |
| TEC-SIGNALR | SignalR (ASP.NET Core) | Escolha do projeto compatível com a ementa | BE | BE capacidade 11 Estabelecer envio de notificações entre cliente e servidor (p. 48) | ASP.NET Core SignalR 10 | MIT | Página oficial respondeu (HTTP 200) em 24/12/2026; canal de avisos testado neste computador |
| TEC-OWASP | OWASP Top 10 | Escolha do projeto compatível com a ementa | SO, BE, TST | BE recomendação cita autenticação, autorização e criptografia (p. 51); SO capacidade 8 (p. 38) | Edição vigente | Conteúdo aberto | Página oficial respondeu (HTTP 200) |
| TEC-JS | JavaScript moderno (ECMAScript) | Citada no Plano de Curso | FE, MOB | FE conhecimento 1 JavaScript (p. 52) | ECMAScript vigente | Padrão aberto | MDN respondeu (HTTP 200) |
| TEC-TS | TypeScript | Escolha do projeto compatível com a ementa | FE | FE capacidades 5 e 7 (p. 52) | TypeScript 5.x ou superior vigente | Apache 2.0 | Página oficial respondeu (HTTP 200) |
| TEC-REACT | React 19 com Vite (recomendado) | Escolha do projeto compatível com a ementa | FE, PRJ | FE capacidade 7 Interfaces com frameworks e conhecimento 3 (p. 52) | React 19.3 (set/2026) | MIT | Blog oficial consultado |
| TEC-ANGULAR | Angular 22 (alternativa avaliada) | Escolha do projeto compatível com a ementa | FE | FE capacidade 7 (p. 52) | Angular 22 (jun/2026); ciclo anual a partir da v22 | MIT | Página oficial respondeu (HTTP 200) |
| TEC-MAUI | .NET MAUI | Escolha do projeto compatível com a ementa | MOB | MOB capacidades 1 a 11 (p. 55); recomendação cita Visual Studio (p. 56) | Versão vigente em 2028 | MIT. MAUI 10: suporte até 11/05/2027 — não cobre a UC (2028) | Verificada na política oficial |
| TEC-ANDROID | Android SDK e emulador | Escolha do projeto compatível com a ementa | MOB | MOB capacidades 2 e 10 (p. 55) | Versão instalada com a carga de trabalho MAUI | Gratuito | Página oficial respondeu (HTTP 200) |
| TEC-XUNIT | xUnit.net | Escolha do projeto compatível com a ementa | BE, MOB, TST | TST capacidades 3 e 4 (p. 61); MOB capacidade 9 (p. 55); perfil 1.2.2 (p. 14) | Versão vigente | Apache 2.0 | Página oficial respondeu (HTTP 200) |
| TEC-PLAYWRIGHT | Playwright para .NET | Escolha do projeto compatível com a ementa | TST | TST capacidades 3 a 5 (p. 61) | Versão vigente | Apache 2.0 | Página oficial respondeu (HTTP 200) |
| TEC-SCRUM | Scrum | Citada no Plano de Curso | REQ, PRJ | REQ conhecimento 5 (p. 32) | Guia do Scrum 2020 | Conteúdo aberto (CC BY-SA) | Página oficial respondeu (HTTP 200) |
| TEC-KANBAN | Kanban (GitHub Projects ou Trello) | Citada no Plano de Curso | REQ, LOG, PRJ | REQ conhecimento 6 (p. 33); recomendação cita Trello e Miro (p. 33) | Serviço em nuvem | Planos gratuitos | Página oficial respondeu (HTTP 200) |
| TEC-DT | Design Thinking | Citada no Plano de Curso | REQ | REQ capacidade 4 e conhecimento 7 (p. 32-33) | — | — | Conteúdo da ementa |
| TEC-UML | UML (casos de uso e diagrama de classes) | Citada no Plano de Curso | REQ, BE, PRJ | Perfil 1.4.1 (p. 15); BE capacidade 2 (p. 48) | UML 2.5 | Especificação OMG | Conteúdo do perfil e da ementa |
| TEC-DOCKER | Docker (Engine ou Desktop) | Enriquecimento curricular | SO, BE, IOT, PRJ | Ligado a BE capacidade 14 Publicar a aplicação web (p. 49) e ao perfil 3.1 (p. 16) | Versão vigente | Docker Desktop gratuito para educação e pequenas empresas; uso institucional a confirmar. Docker Engine: Apache 2.0 | Licença verificada na página oficial |
| TEC-AZURE | Microsoft Azure (App Service e serviços IoT) | Escolha do projeto compatível com a ementa | BE, IOT, PRJ | IoT capacidade 5 Integrar a automação em plataforma na nuvem e conhecimento 5.1 (p. 58); BE capacidade 14 (p. 49) | Serviço em nuvem | Depende de contas e créditos (ex.: Azure for Students) — a confirmar | Pendente: disponibilidade de contas na unidade |
| TEC-GHACTIONS | GitHub Actions (CI/CD) | Enriquecimento curricular | BE, TST, PRJ | Perfil padrão 3.1.7 Utilizando ferramentas de CI/CD (p. 17); sem capacidade explícita nas UCs | Serviço | Gratuito em repositórios públicos (limites por plano) | Página oficial respondeu |
| TEC-PBI | Power BI Desktop | Enriquecimento curricular | BD, PRJ | Sem capacidade explícita; apoio a indicadores do projeto integrador | Versão da Microsoft Store | Gratuito; Windows 10 ou superior, 64 bits | Requisitos verificados; instalado neste computador (2.160) |
| TEC-MQTTNET | MQTTnet (cliente MQTT em C#) | Enriquecimento curricular | IOT, BE | Ligado a IoT capacidade 4 Implementar protocolos (p. 58) | Versão vigente no NuGet | MIT | Validação técnica pendente |

**Classificação:**

- **Citada no Plano de Curso:** aparece na ementa ou nas recomendações da UC.
- **Escolha do projeto compatível com a ementa:** atende a uma capacidade sem ser citada.
- **Enriquecimento curricular:** vai além das capacidades da UC e não é avaliada como conteúdo obrigatório.

Fontes: ver `06_Referencias/Referencias_Tecnicas.md`.
