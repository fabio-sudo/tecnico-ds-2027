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

{{TABELA_TECNOLOGIAS}}

**Classificação:**

- **Citada no Plano de Curso:** aparece na ementa ou nas recomendações da UC.
- **Escolha do projeto compatível com a ementa:** atende a uma capacidade sem ser citada.
- **Enriquecimento curricular:** vai além das capacidades da UC e não é avaliada como conteúdo obrigatório.

Fontes: ver `06_Referencias/Referencias_Tecnicas.md`.
