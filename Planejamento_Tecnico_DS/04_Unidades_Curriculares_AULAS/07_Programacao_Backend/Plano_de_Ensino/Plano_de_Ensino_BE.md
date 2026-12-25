# Plano de Ensino — Programação Back-End (BE)

> **APROVADO v0.1** pelo docente responsável em 24/12/2026 (MSEP 3.2.1.5, Etapa 3, p. 144). Ciência das coordenações: pendente (PEN-13).

| Campo | Valor | Fonte |
|---|---|---|
| Curso | Técnico em Desenvolvimento de Sistemas | PC p. 4 |
| Unidade curricular | Programação Back-End | PC p. 22 e 48 |
| Módulo | Específico I | PC p. 22 |
| Carga horária | 225 h = 195 h presenciais + 30 h não presenciais | PC p. 22 e 23 |
| Semestres | 1º: 45 h + 10 h não presenciais · 2º: 150 h + 20 h não presenciais | PC p. 23 |
| Encontros | 52 × 225 min: 12 no 1º semestre e 40 no 2º (datas simuladas, PEN-01) | Cronograma mestre |
| Docente | (preencher) | — |
| Responsáveis pela validação | (pendente, PEN-13) | — |

## O plano em resumo

No 1º semestre a turma aprende a programar com objetos e faz o sistema da oficina de manutenção em console. No 2º, esse mesmo sistema vai para a web: primeiro a API, depois o banco de dados, depois o painel na tela. No fim, ele ganha login e é publicado na rede do laboratório.

| SA | Título | Estratégia | Aulas | Horas (presenciais + não presenciais) | Peso |
|---|---|---|---|---|---|
| SA1 | Da planilha ao objeto: o cadastro da oficina | Situação-problema | A01 a A06 | 22,5 + 5 = 27,5 | 12% |
| SA2 | Uma oficina, muitos equipamentos | Situação-problema | A07 a A12 | 22,5 + 5 = 27,5 | 12% |
| SA3 | Qual framework a Horizonte deve adotar? | Pesquisa aplicada | A13 a A18 | 22,5 + 5 = 27,5 | 12% |
| SA4 | API de ordens de serviço | Projeto | A19 a A34 | 60 + 10 = 70 | 32% |
| SA5 | Painel da oficina | Projeto | A35 a A46 | 45 + 5 = 50 | 22% |
| SA6 | O sistema que qualquer um abria | Estudo de caso | A47 a A52 | 22,5 + 0 = 22,5 | 10% |
| **Total** | | | **52 encontros** | **195 + 30 = 225** | **100%** |

Em cada situação de aprendizagem, o assunto novo aparece primeiro em um treino com exemplo do cotidiano e só depois no desafio da oficina:

- **SA1:** ficha de um jogador de futebol ou de um personagem de videogame.
- **SA2:** personagens de um jogo em que todos atacam, cada um do seu jeito.
- **SA3:** pedir um lanche no balcão (cliente, garçom e cozinha) e consultar a API de um campeonato.
- **SA4:** API de um campeonato, com times, partidas e placares.
- **SA5:** painel do campeonato, com tabela, foto do time e aviso de gol.
- **SA6:** conta de jogo invadida por causa de senha fraca ou repetida.

### Decisões aprovadas

| N.º | Decisão | Proposta |
|---|---|---|
| 1 | As seis situações de aprendizagem e as estratégias | Duas situações-problema no 1º semestre; pesquisa aplicada, dois projetos e um estudo de caso no 2º |
| 2 | Um sistema só, do começo ao fim | A oficina de manutenção da Metalúrgica Horizonte começa em console, vira API, ganha painel e termina protegida e publicada |
| 3 | Tecnologias | C# e .NET 10, ASP.NET Core (API e MVC), Entity Framework Core 10 com SQL Server, SignalR, Swagger, Postman e Insomnia, no Visual Studio 2026 Community. SignalR, Swagger UI e Insomnia entraram na sequência tecnológica com a aprovação |
| 4 | Pesos | 12/12/12/32/22/10, acompanhando as horas, como em Lógica |
| 5 | Horas não presenciais | Seis atividades de 5 h, cada uma com roteiro, evidência e devolutiva em aula. A plataforma e o registro dependem da coordenação (PEN-09) |
| 6 | Publicação da aplicação | Só na rede local do laboratório, com dados fictícios. Nada vai para a internet nem para a nuvem |

## Etapa 1 — Análise prévia (MSEP p. 136)

### a) Análise do Plano de Curso

- **Competência geral (PC p. 13):** Desenvolver, testar e implantar sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, integridade e segurança da informação.
- **Objetivo da UC (PC p. 48):** Desenvolver capacidades técnicas e socioemocionais que permitem desenvolver sistemas promovendo a interação de aplicação entre cliente e servidor e outros sistemas computacionais, realizando persistência de dados.
- **Subfunções relacionadas (proposta da equipe, não explícita no Plano):** 1.2 Codificar programas (PC p. 14) — POO, clean code, frameworks e API (padrões 1.2.1 a 1.2.5); 1.4 Modelar sistemas (PC p. 15) — Diagramas de classe (padrão 1.4.1); 1.1 Realizar interação com banco de dados (PC p. 14) — Interação com base de dados (capacidade 9); 3.1 Validar a implantação de sistemas computacionais (PC p. 16) — Publicação da aplicação web (capacidade 14).
- **Ambiente pedagógico (PC p. 51):** Laboratório de Desenvolvimento de Sistemas (com um computador/notebook por aluno) preferencialmente distribuído em ilhas ou Sala de aula com notebooks para cada aluno; Laboratório de Desenvolvimento Web e Mobile(um workstation por aluno); Ambiente colaborativo - Coworking; Biblioteca.
- **Recomendações metodológicas (PC p. 51):** Recomenda-se ao professor a utilização das seguintes especificações para programação: Linguagens de programação back-end, como Python, Java, JavaScript, PHP e Ruby. Frameworks back-end, como Django, Laravel, Spring Boot e Rails. Bancos de dados, como MySQL, PostgreSQL, MongoDB e DynamoDB. APIs, como REST e SOAP. Segurança web, como autenticação, autorização e criptografia. Recomenda-se o uso de softwares específicos como: Visual Studio Code, Sublime, Brackts, Notepad++, Eclipse, entre outros.
- **Referências do Plano (PC p. 51):** no fim deste documento.

**Por que C# (DIV-06).** As capacidades da UC não fixam linguagem: pedem orientação a objetos, frameworks, API, banco de dados e publicação (PC p. 48-49). Python, Java, JavaScript, PHP e Ruby aparecem nas recomendações, como exemplos (PC p. 51). O briefing define C# para o Back-End, a turma já programa em C# desde Lógica e uma das referências básicas da UC trata de ASP.NET MVC. C# com ASP.NET Core é, portanto, escolha do projeto compatível com a ementa, e não exigência do Plano. Os frameworks recomendados são estudados e comparados na SA3.

### b) Análise da unidade curricular

**14 capacidades técnicas** (PC p. 48-49):

- **BE-CT01** — Utilizar o paradigma da programação orientada a objetos *(PC p. 48)*
- **BE-CT02** — Elaborar diagramas de classe *(PC p. 48)*
- **BE-CT03** — Aplicar técnicas de código limpo (clean code) *(PC p. 48)*
- **BE-CT04** — Identificar as características de programação back-end em ambiente web *(PC p. 48)*
- **BE-CT05** — Preparar o ambiente necessário ao desenvolvimento back-end para a plataforma web *(PC p. 48)*
- **BE-CT06** — Definir os elementos de entrada, processamento e saída para a programação da aplicação web *(PC p. 48)*
- **BE-CT07** — Utilizar design patterns no desenvolvimento da aplicação web *(PC p. 48)*
- **BE-CT08** — Definir os frameworks a serem utilizados no desenvolvimento da aplicação web *(PC p. 48)*
- **BE-CT09** — Utilizar interações com base de dados para desenvolvimento de sistemas web *(PC p. 48)*
- **BE-CT10** — Transferir arquivos entre cliente e servidor por meio da aplicação web *(PC p. 48)*
- **BE-CT11** — Estabelecer envio de notificações entre cliente e servidor por meio de aplicação web *(PC p. 48)*
- **BE-CT12** — Desenvolver API (web services) para integração de dados entre plataformas *(PC p. 48)*
- **BE-CT13** — Desenvolver sistemas web de acordo com as regras de negócio estabelecidas *(PC p. 49)*
- **BE-CT14** — Publicar a aplicação web *(PC p. 49)*

**4 capacidades socioemocionais** (PC p. 49):

- **BE-CS01** — Demonstrar autogestão *(PC p. 49)*
- **BE-CS02** — Demonstrar pensamento analítico *(PC p. 49)*
- **BE-CS03** — Demonstrar inteligência emocional *(PC p. 49)*
- **BE-CS04** — Demonstrar autonomia *(PC p. 49)*

**98 itens de conhecimento** (PC p. 48-51), em 9 blocos:

- 1 Ambiente de desenvolvimento web
- 2 Web Services
- 3 Protocolo HTTP
- 4 Programação orientada a objetos
- 5 Documentação
- 6 Padrão de desenvolvimento MVC
- 7 Frameworks
- 8 Persistência de dados
- 9 Publicação da aplicação desenvolvida

**Conhecimentos instrumentais** (usados como meio, sem constar nominalmente da ementa): listas e LINQ, exceções, programação assíncrona, injeção de dependência, DTO, testes unitários e de integração, CORS, login e token. A segurança é recomendação do Plano (PC p. 51); os testes unitários estão no perfil profissional (padrão 1.2.2, PC p. 14); os demais vêm do briefing. Ficam nas orientações ao docente.

**Exigências do briefing e onde aparecem:**

| Exigência | Aulas |
|---|---|
| C# e .NET em versão LTS suportada | Todas (.NET 10, com suporte oficial até 14/11/2028) |
| Programação orientada a objetos; classes, objetos, propriedades e métodos | A01 a A06 |
| Encapsulamento, herança, abstração e polimorfismo | A03, A08 e A09 |
| Collections | A07 |
| LINQ | A10 e A33 |
| Tratamento de exceções | A03, A11 e A27 |
| Programação assíncrona | A32 |
| ASP.NET Core | A17 em diante |
| APIs REST | A16 e A19 a A34 |
| Entity Framework Core | A24 e A30 a A33 |
| Injeção de dependência | A23 e A24 |
| DTOs | A21 |
| Validação de dados | A03, A21 e A37 |
| Autenticação e autorização | A48 e A49 |
| OpenAPI | A25 |
| Princípios SOLID | A09 e A23, na prática e sem decorar siglas |
| Boas práticas de arquitetura | A23, A24, A35 e A45 |
| Testes unitários e de integração | A26 e A28 |
| Segurança e documentação de aplicações | A25 e A47 a A49 |

**Relação com outras unidades curriculares.** BE começa no 1º semestre, antes do fim de Lógica (DIV-04). A ordem das aulas foi montada para cada assunto chegar depois da base de que precisa:

| UC | O que BE precisa ou entrega | Situação no cronograma simulado |
|---|---|---|
| Lógica (LOG) | Vetores e leitura de arquivo antes da A01; métodos (LOG-A014) antes da A02; GitHub (LOG-A015) antes da A03 | Atendido no cronograma simulado: BE-A001 em 07/05/2027, depois da LOG-A013 |
| Linguagem de Marcação (MAR) | HTML e CSS básicos antes da A36 | Atendido: MAR abre no 1º semestre e termina antes da A31 |
| Banco de Dados (BD) | Criar tabelas com chaves e fazer SELECT, INSERT, UPDATE e DELETE até a A32 (06/10/2027) | BD terá 9 aulas dadas até essa data. Vira requisito do plano de ensino de BD, ainda não elaborado |
| Front-End (FE) | Consome a API a partir da A27 (20/09/2027) | FE terá 7 aulas dadas até essa data. Vira ponto de encontro dos dois planos |
| Projetos de Software (PRJ) | Usa a API e o painel como base do projeto integrador | PRJ começa por volta da A31. Combinar o uso no plano de PRJ |

### c) Análise do perfil da turma

**Pendente (PEN-07).** O diagnóstico é feito duas vezes (MSEP p. 125 e 152): na A01, sobre variáveis, decisões, repetição e vetores de Lógica; na A13, na volta das férias, sobre objetos, classes e listas. O resultado ajusta o treino e forma as duplas. Também se verifica quem tem computador fora da escola, por causa das atividades não presenciais.

## Etapa 2 — Situações de aprendizagem e planos de aula (MSEP p. 137-142)

### a) Capacidades e conhecimentos e b) estratégias desafiadoras (p. 137)

| SA | Estratégia | Capacidades técnicas | Socioemocional | Itens de conhecimento |
|---|---|---|---|---|
| SA1 | Situação-problema (MSEP p. 116) | CT01, CT02, CT03 | CS02 | 12 |
| SA2 | Situação-problema (MSEP p. 116) | CT01, CT02, CT03 | CS03 | 15 |
| SA3 | Pesquisa aplicada (MSEP p. 114-115) | CT04, CT05, CT06, CT08 | CS04 | 58 |
| SA4 | Projeto (MSEP p. 118) | CT02, CT03, CT05, CT06, CT07, CT09, CT12, CT13 | CS01 | 38 |
| SA5 | Projeto (MSEP p. 118) | CT03, CT06, CT07, CT09, CT10, CT11, CT12, CT13 | CS03 | 24 |
| SA6 | Estudo de caso (MSEP p. 116-117) | CT05, CT12, CT13, CT14 | CS02 | 7 |

As quatro estratégias da MSEP são usadas. A pesquisa aplicada fica na escolha do framework, porque a capacidade 8 pede justamente definir o framework. Os itens de conhecimento se repetem entre as SAs: são apresentados em uma e praticados em outras.

### c) Contextualização e desafio (p. 138)

Descritos em cada SA (campos 9 e 10, pasta `Situacoes_de_Aprendizagem`).

### d) Estratégias de ensino (p. 139; exemplos nas p. 121-124)

Exposição dialogada, demonstração, atividade prática guiada, desafio, trabalho em grupo, dinâmica de grupo, gameficação, revisão em pares, seminário, painel temático e pesquisa orientada. As atividades não presenciais aproveitam a ideia da sala de aula invertida (MSEP p. 124): o aluno pratica fora e a aula parte do que ele trouxe. A estratégia de cada aula está nas tabelas do item h).

### e) Recursos didáticos e ambientes (p. 140)

Ambientes do Plano (PC p. 51): laboratórios com um computador por aluno, coworking e biblioteca. Recursos das seis SAs (campo 12):

- Visual Studio 2026 Community e .NET 10 *(SA1, SA2, SA3, SA4, SA5, SA6)*
- draw.io *(SA1, SA2, SA4)*
- Git e repositório do aluno no GitHub *(SA1)*
- Projeto inicial com o cadastro em vetores paralelos (entregue pronto) *(SA1)*
- Planilha da oficina com dados fictícios *(SA1)*
- Git e repositório da dupla no GitHub *(SA2, SA4, SA5)*
- Projeto com a sequência de if (entregue pronto) *(SA2)*
- Arquivos JSON de exemplo, um deles com erro *(SA2)*
- Cartões com as perguntas do supervisor *(SA2)*
- API do campeonato (entregue pronta, roda no computador do aluno) *(SA3)*
- Postman e Insomnia *(SA3)*
- Ferramentas do desenvolvedor do navegador (F12) *(SA3)*
- Documentação oficial dos frameworks *(SA3)*
- Biblioteca e ambiente de coworking *(SA3)*
- ASP.NET Core e Entity Framework Core 10 *(SA4)*
- SQL Server e SQL Server Management Studio *(SA4)*
- Swagger, Postman e Insomnia *(SA4)*
- xUnit *(SA4)*
- Quadro Kanban do projeto *(SA4, SA5)*
- Projeto de teste de integração (entregue pronto, para completar) *(SA4)*
- ASP.NET Core MVC e SignalR *(SA5)*
- API e banco da SA4 *(SA5)*
- HTML e CSS produzidos em Linguagem de Marcação *(SA5)*
- Arquivo XML do fornecedor (fictício) *(SA5)*
- Imagens de teste (fictícias) *(SA5)*
- Narrativa do caso (texto do docente) *(SA6)*
- Lista OWASP Top 10 *(SA6)*
- Sistema da SA5 *(SA6)*
- Postman *(SA6)*
- Computador do laboratório que fará o papel de servidor *(SA6)*

**A confirmar com a TI da unidade (PEN-05):** instalação do SQL Server e do Management Studio, uso do Postman e do Insomnia sem conta e liberação de um computador para servir o sistema na rede do laboratório. Alternativas já previstas: o SQL Server LocalDB, que pode ser instalado com o Visual Studio, e os arquivos `.http` do próprio Visual Studio.

### f) Critérios de avaliação (p. 141) e g) instrumentos (p. 142)

São 35 critérios, listados no campo 14 de cada SA: 25 dicotômicos (atende ou não atende) e 10 graduais, com rubrica de 4 níveis (MSEP p. 129-133). Os instrumentos são prova prática, lista de verificação, ficha de observação, portfólio, relatório e autoavaliação (MSEP p. 126-129).

O peso de cada SA acompanha as horas: SA1 12%, SA2 12%, SA3 12%, SA4 32%, SA5 22%, SA6 10%. A conversão em nota ou conceito, a forma de registrar o resultado no fim do 1º semestre e as regras de aprovação dependem do Regimento Comum (RE 20/22) e da Proposta Pedagógica da unidade (PC p. 69; PEN-04).

**Funções da avaliação (MSEP p. 125):** diagnóstica na A01 e na A13; formativa em todas as aulas; somativa nas aulas A06, A12, A18, A34, A46 e A52. **Recuperação (MSEP p. 157):** contínua durante as SAs, paralela no fim de cada SA e com tempo reservado na A12, no fim do 1º semestre, e na A52, no fim da UC.

**Evidências de aprendizagem** (campo 16 de cada SA):

- Projeto no repositório, com commits por aula *(SA1)*
- Arquivo do diagrama e a imagem exportada *(SA1)*
- Tabela de casos de teste *(SA1)*
- Repositório da dupla com commits dos dois integrantes *(SA2)*
- Arquivo JSON gerado pelo programa *(SA2)*
- Diagrama atualizado *(SA2)*
- Registro da apresentação *(SA2, SA4, SA5)*
- Parecer com as fontes *(SA3)*
- Ficha de coleta da pesquisa *(SA3)*
- Coleção do Postman *(SA3)*
- Projeto ASP.NET Core no repositório *(SA3)*
- Commits e entregas das quatro etapas *(SA4, SA5)*
- Coleção do Postman com o resultado da execução *(SA4)*
- Resultado dos testes *(SA4)*
- Pasta de migrations *(SA4)*
- Quadro do projeto *(SA4)*
- Pull request com os comentários da revisão *(SA5)*
- Relatório gerado pelo sistema *(SA5)*
- Arquivos importado e exportado *(SA5)*
- Parecer técnico *(SA6)*
- Coleção do Postman com as respostas 401 e 403 *(SA6)*
- Roteiro de publicação *(SA6)*
- Registro do sistema aberto em outro computador *(SA6)*

### h) Aulas (p. 142)

As capacidades e os conhecimentos usam os códigos da ementa. As horas abaixo do número da aula são a carga horária presencial acumulada.

#### SA1 — Da planilha ao objeto: o cadastro da oficina (A01 a A06, 22,5 h + 5 h não presenciais)

| Aula | Tema | O que a turma faz | Entregável | Capacidades e conhecimentos | Estratégias e avaliação |
|---|---|---|---|---|---|
| **A01**<br>3,75 h | Classes e objetos: dos vetores soltos à ficha da máquina<br>*Nível: baixa* | Trocar os vetores paralelos de máquinas por uma classe Maquina e criar três objetos | Projeto da oficina com a classe Maquina | CT01, CS02<br>4, 4.1, 4.3, 4.3.4, 4.4 | Dinâmica de grupo; exposição dialogada; atividade prática guiada<br>**Avaliação:** diagnóstica (retomada de Lógica) e formativa |
| **A02**<br>7,5 h | Métodos e construtor: o objeto que sabe fazer<br>*Nível: baixa* | Dar à máquina os métodos que registram uma leitura e devolvem a situação dela | Classe Maquina com construtor e métodos | CT01, CT03<br>4.3, 4.3.5, 4.4 | Exposição dialogada; atividade prática guiada<br>**Avaliação:** formativa (observação) |
| **A03**<br>11,25 h | Encapsulamento: o dado protegido<br>*Nível: média* | Provocar um dado absurdo na máquina e impedir que ele entre, com propriedades e validação | Classe Maquina que recusa dado inválido | CT01, CT03<br>4.3.6, 4.3.4 | Demonstração; atividade prática; desafio<br>**Avaliação:** formativa (lista de verificação) |
| **A04**<br>15 h | Enumerações e organização em pacotes: a ordem de serviço<br>*Nível: média* | Criar a classe OrdemDeServico com o status em uma enumeração e separar as classes em pastas e namespaces | Classe OrdemDeServico e projeto organizado | CT01, CT03<br>4.7, 4.2, 4.3 | Exposição dialogada; atividade prática<br>**Avaliação:** formativa |
| **A05**<br>18,75 h | Diagrama de classes no draw.io<br>*Nível: média* | Desenhar no draw.io o diagrama das classes já programadas e conferir com o código do colega | Diagrama de classes (versão 1) | CT02, CT01<br>5, 5.1, 4.8 | Demonstração; atividade prática; revisão em pares<br>**Avaliação:** formativa (lista de verificação do diagrama) |
| **A06**<br>22,5 h | Entrega da SA1: cadastro da oficina<br>*Nível: média* | Terminar o cadastro, testar com a tabela de casos e entregar com o diagrama | Programa da SA1, diagrama e tabela de testes | CT01, CT02, CT03, CS02<br>4.1, 4.3, 4.3.6, 5.1 | Atividade prática; avaliação prática; feedback<br>**Avaliação:** somativa da SA1 (prova prática) e autoavaliação |

#### SA2 — Uma oficina, muitos equipamentos (A07 a A12, 22,5 h + 5 h não presenciais)

| Aula | Tema | O que a turma faz | Entregável | Capacidades e conhecimentos | Estratégias e avaliação |
|---|---|---|---|---|---|
| **A07**<br>26,25 h | Objetos que se juntam: composição, agregação e listas<br>*Nível: média* | Ligar a ordem aos seus serviços (composição) e a equipe aos seus técnicos (agregação), usando `List<T>` | Ordem com serviços e equipe com técnicos | CT01, CT02<br>4.8, 4.8.2, 4.8.3 | Dinâmica de grupo; exposição dialogada; atividade prática guiada<br>**Avaliação:** formativa |
| **A08**<br>30 h | Herança e classe abstrata: prensa e torno são equipamentos<br>*Nível: média* | Criar a classe abstrata Equipamento e fazer Prensa e Torno herdarem dela | Hierarquia de equipamentos e diagrama atualizado | CT01, CT02<br>4.8.1, 4.3.1 | Exposição dialogada; atividade prática guiada<br>**Avaliação:** formativa |
| **A09**<br>33,75 h | Polimorfismo e interface: o mesmo pedido, respostas diferentes<br>*Nível: alta* | Pedir a inspeção de uma lista de equipamentos em que cada tipo responde do seu jeito | Inspeção polimórfica com a interface IInspecionavel | CT01, CT03<br>4.6, 4.5 | Demonstração; atividade prática; desafio<br>**Avaliação:** formativa |
| **A10**<br>37,5 h | Consultas na lista (LINQ), classe interna e tipo anônimo<br>*Nível: média* | Responder a cinco perguntas do supervisor filtrando e agrupando a lista de ordens | Consultas da oficina | CT01, CT03<br>4.3.2, 4.3.3 | Demonstração; atividade prática; gameficação<br>**Avaliação:** formativa (cartões de pergunta e resposta) |
| **A11**<br>41,25 h | JSON: salvar e carregar os objetos<br>*Nível: média* | Ler um arquivo JSON, corrigir um arquivo com erro e gravar as ordens para não perder nada ao fechar | Sistema que guarda e recupera as ordens | CT01, CT03<br>2.3, 2.3.1, 2.3.2, 2.3.3, 2.3.4, 8.6 | Exposição dialogada; atividade prática guiada<br>**Avaliação:** formativa |
| **A12**<br>45 h | Entrega da SA2, apresentação e recuperação do semestre<br>*Nível: alta* | Apresentar o sistema da oficina em dupla e recuperar os critérios em aberto do semestre | Sistema da oficina em console, no GitHub | CT01, CT02, CT03, CS03<br>4.8, 4.8.1, 4.5, 4.6, 8.6 | Avaliação prática; seminário (apresentações curtas); recuperação<br>**Avaliação:** somativa da SA2 e recuperação das SAs 1 e 2 |

#### SA3 — Qual framework a Horizonte deve adotar? (A13 a A18, 22,5 h + 5 h não presenciais)

| Aula | Tema | O que a turma faz | Entregável | Capacidades e conhecimentos | Estratégias e avaliação |
|---|---|---|---|---|---|
| **A13**<br>48,75 h | O que acontece quando o navegador pede uma página<br>*Nível: baixa* | Encenar cliente e servidor, observar pedidos reais no navegador (F12) e abrir a pesquisa da SA3 | Mapa do caminho de um pedido e pergunta da pesquisa | CT04, CS04<br>1, 1.1, 1.2, 1.3, 3, 3.1 | Dinâmica de grupo; exposição dialogada; pesquisa orientada<br>**Avaliação:** diagnóstica (retomada do 1º semestre) e formativa |
| **A14**<br>52,5 h | Métodos HTTP e parâmetros: conversando com uma API pronta<br>*Nível: média* | Usar o Postman para listar, criar, trocar e apagar dados da API do campeonato, entregue pronta | Coleção do Postman com um pedido de cada método | CT04, CT06<br>3.2, 3.2.1, 3.2.2, 3.2.3, 3.2.4, 3.2.5, 3.2.6, 3.3, 3.3.1, 3.3.2, 5.2.2 | Demonstração; atividade prática guiada<br>**Avaliação:** formativa |
| **A15**<br>56,25 h | Códigos de status, cabeçalhos e tipos de mídia<br>*Nível: média* | Provocar cada família de código de status e ler os cabeçalhos da resposta no Insomnia | Quadro de consulta: código, significado e quem precisa agir | CT04<br>3.4, 3.4.1, 3.4.2, 3.4.3, 3.4.4, 3.4.5, 3.4.6, 3.4.7, 3.4.8, 3.5, 3.5.1, 3.5.2, 3.5.3, 3.5.4, 3.5.5, 3.6, 3.6.1, 3.6.2, 3.6.3, 3.6.4, 3.6.5, 5.2.3 | Gameficação; demonstração; atividade prática<br>**Avaliação:** formativa (jogo dos códigos) |
| **A16**<br>60 h | Web services: REST, JSON e XML<br>*Nível: média* | Corrigir endereços mal desenhados e ler o mesmo dado em JSON e em XML | Tabela de rotas corrigida e comparação JSON × XML | CT04, CT06<br>2, 2.1, 2.2, 2.2.1, 2.2.2, 2.3, 2.4, 2.4.1, 2.4.2, 2.4.3 | Exposição dialogada; trabalho em grupo; atividade prática<br>**Avaliação:** formativa |
| **A17**<br>63,75 h | Framework na prática: o primeiro projeto ASP.NET Core<br>*Nível: média* | Preparar o ambiente, criar o projeto, rodar, instalar um pacote e reconhecer o que o framework entrega pronto | Primeiro projeto web executando | CT05, CT08<br>7, 7.1, 7.3, 7.4, 1.4, 1.4.1, 1.4.2, 1.4.3 | Exposição dialogada; atividade prática guiada<br>**Avaliação:** formativa (lista de verificação do ambiente) |
| **A18**<br>67,5 h | Entrega da SA3: parecer sobre o framework<br>*Nível: média* | Comparar ASP.NET Core com dois frameworks do Plano de Curso e defender a recomendação | Parecer técnico com fontes e prova prática de HTTP | CT04, CT05, CT06, CT08, CS04<br>7, 7.1, 7.2, 7.3, 7.4, 2.1, 3.1 | Painel temático; avaliação prática; feedback<br>**Avaliação:** somativa da SA3 (parecer e prova prática) e autoavaliação |

#### SA4 — API de ordens de serviço (A19 a A34, 60 h + 10 h não presenciais)

| Aula | Tema | O que a turma faz | Entregável | Capacidades e conhecimentos | Estratégias e avaliação |
|---|---|---|---|---|---|
| **A19**<br>71,25 h | Projeto da API: planejamento e primeira rota<br>*Nível: média* | Montar a tabela de entrada, processamento e saída, o quadro do projeto e a primeira rota | Quadro do projeto, tabela de rotas e projeto no GitHub | CT05, CT06, CT12, CS01<br>7.4, 2.2.1, 2.2.2, 1.4.2 | Exposição dialogada; trabalho em grupo (planejamento); atividade prática guiada<br>**Avaliação:** formativa |
| **A20**<br>75 h | GET: listar e buscar ordens<br>*Nível: média* | Listar as ordens, buscar por número, filtrar por status e responder 404 quando não existe | Rotas GET testadas no Postman | CT12, CT06<br>3.2.1, 3.3.1, 3.6.2, 3.6.4 | Demonstração; atividade prática guiada<br>**Avaliação:** formativa (coleção do Postman) |
| **A21**<br>78,75 h | POST: abrir uma ordem com dados validados<br>*Nível: média* | Receber só os dados necessários (DTO), recusar dado inválido com 400 e responder 201 | Rota POST com validação | CT12, CT06<br>3.2.2, 3.3.2, 3.4.6, 3.4.7, 3.6.2, 3.6.4 | Exposição dialogada; atividade prática<br>**Avaliação:** formativa (coleção do Postman) |
| **A22**<br>82,5 h | PUT, PATCH e DELETE: o ciclo completo da ordem<br>*Nível: média* | Alterar, concluir e cancelar ordens, escolhendo o método certo para cada caso | CRUD completo em memória | CT12, CT13<br>3.2.3, 3.2.4, 3.2.5, 8.2 | Atividade prática; desafio<br>**Avaliação:** formativa (coleção do Postman) |
| **A23**<br>86,25 h | Regras de negócio no serviço: injeção de dependência<br>*Nível: alta* | Tirar as regras do controller e levá-las para um serviço recebido por interface | ServicoDeOrdens com a regra de conclusão | CT13, CT07, CT03<br>4.5, 6.3 | Demonstração; atividade prática guiada; revisão em pares<br>**Avaliação:** formativa (revisão em pares) |
| **A24**<br>90 h | Padrão Repository e banco de dados de memória<br>*Nível: alta* | Instalar o Entity Framework Core, guardar as ordens em banco de memória e trocar a lista pelo repositório | Repositório de ordens em memória | CT07, CT09, CT03<br>8, 8.7, 6.3, 1.4.3 | Exposição dialogada; atividade prática guiada<br>**Avaliação:** formativa |
| **A25**<br>93,75 h | Documentação da API: Swagger, Postman e Insomnia — Etapa 1<br>*Nível: média* | Publicar a documentação no Swagger do próprio projeto e testar a API de um colega só pela documentação | Etapa 1: API em memória documentada | CT12, CS01<br>5.2, 5.2.1, 5.2.2, 5.2.3 | Demonstração; atividade prática; revisão em pares<br>**Avaliação:** formativa (portfólio, etapa 1) |
| **A26**<br>97,5 h | Testes unitários das regras de negócio<br>*Nível: média* | Escrever testes com xUnit para as regras da ordem e ver um teste falhar antes de corrigir | Projeto de testes com as regras da ordem | CT13, CT03<br>4.3.5, 4.5 | Exposição dialogada; atividade prática guiada<br>**Avaliação:** formativa (testes passando) |
| **A27**<br>101,25 h | A API pronta para o Front-End: erros padronizados e CORS<br>*Nível: alta* | Padronizar as respostas de erro e liberar a página do Front-End, observando o pedido OPTIONS | Respostas de erro padronizadas e CORS configurado | CT12, CT03<br>3.2.6, 3.6.4, 3.6.5 | Demonstração; atividade prática<br>**Avaliação:** formativa |
| **A28**<br>105 h | Teste de integração: a API inteira à prova<br>*Nível: alta* | Completar um projeto de teste pronto, que sobe a API e confere as rotas principais | Três testes de integração passando | CT12, CT13<br>3.2.1, 3.2.2, 3.6, 5.2.2 | Atividade prática guiada; desafio<br>**Avaliação:** formativa (testes passando) |
| **A29**<br>108,75 h | O modelo do sistema: diagrama e relacionamentos — Etapa 2<br>*Nível: média* | Atualizar o diagrama de classes e combinar as tabelas com o que a turma já fez em Banco de Dados | Etapa 2: testes, erros e diagrama atualizado | CT02, CT13, CS01<br>5.1, 4.8, 4.8.2, 4.8.3 | Trabalho em grupo; atividade prática; revisão em pares<br>**Avaliação:** formativa (portfólio, etapa 2) |
| **A30**<br>112,5 h | Conexão com o SQL Server<br>*Nível: alta* | Conectar a API ao SQL Server e guardar o endereço do banco fora do código | API conectada ao banco | CT09, CT05<br>8, 8.1, 1.4.1 | Demonstração; atividade prática guiada<br>**Avaliação:** formativa (lista de verificação do ambiente) |
| **A31**<br>116,25 h | Migrations: o banco também tem versão<br>*Nível: alta* | Criar o banco por migrations, acrescentar uma coluna e recriar tudo do zero em outra máquina | Migrations no repositório | CT09<br>8.8 | Exposição dialogada; atividade prática guiada<br>**Avaliação:** formativa |
| **A32**<br>120 h | CRUD no banco e chamadas assíncronas<br>*Nível: alta* | Trocar o repositório de memória pelo do SQL Server, com async e await, sem mexer no controller | CRUD gravando no SQL Server | CT09, CT12<br>8.2, 8.1 | Demonstração; atividade prática<br>**Avaliação:** formativa (coleção do Postman) |
| **A33**<br>123,75 h | Relacionamentos e consultas no banco — Etapa 3<br>*Nível: alta* | Trazer a ordem com a máquina e o técnico e responder às perguntas do supervisor com LINQ | Etapa 3: API com banco e consultas | CT09, CT13<br>8.2, 4.8.2, 4.8.3 | Atividade prática; desafio<br>**Avaliação:** formativa (portfólio, etapa 3) |
| **A34**<br>127,5 h | Entrega e apresentação da API — Etapa 4<br>*Nível: alta* | Clonar o projeto de outra dupla, rodar pelo README, executar a coleção e apresentar a própria API | API de ordens de serviço completa | CT02, CT03, CT05, CT06, CT07, CT09, CT12, CT13, CS01<br>2.2, 3.6, 5.2, 8.2, 8.8 | Seminário (apresentações); avaliação prática<br>**Avaliação:** somativa da SA4 (portfólio e prova prática) e autoavaliação |

#### SA5 — Painel da oficina (A35 a A46, 45 h + 5 h não presenciais)

| Aula | Tema | O que a turma faz | Entregável | Capacidades e conhecimentos | Estratégias e avaliação |
|---|---|---|---|---|---|
| **A35**<br>131,25 h | Padrão MVC: quem faz o quê<br>*Nível: média* | Separar Model, View e Controller e abrir a primeira página do painel da oficina | Primeira página do painel | CT07, CT13<br>6, 6.1, 6.2, 6.3 | Dinâmica de grupo; exposição dialogada; atividade prática guiada<br>**Avaliação:** formativa |
| **A36**<br>135 h | Views com HTML e CSS: a lista de ordens na tela<br>*Nível: média* | Montar a lista de ordens com o HTML e o CSS de Linguagem de Marcação, com cor e texto para cada status | Lista de ordens no painel | CT13, CT06<br>6.2, 6.1 | Demonstração; atividade prática guiada<br>**Avaliação:** formativa |
| **A37**<br>138,75 h | Formulários: entrada, validação e redirecionamento<br>*Nível: média* | Abrir uma ordem pelo formulário, mostrar o erro ao lado do campo e redirecionar depois de gravar | Formulário de abertura de ordem | CT06, CT13<br>3.6.3, 3.3.2, 6.1 | Exposição dialogada; atividade prática<br>**Avaliação:** formativa (lista de verificação) |
| **A38**<br>142,5 h | O cadastro completo no painel — Etapa 1<br>*Nível: alta* | Completar alterar, concluir e cancelar no painel, com o mesmo serviço que a API usa | Etapa 1: painel com cadastro completo | CT09, CT13, CT07<br>8.2, 6.2, 6.3 | Atividade prática; desafio<br>**Avaliação:** formativa (portfólio, etapa 1) |
| **A39**<br>146,25 h | Envio de arquivos: a foto da máquina parada<br>*Nível: alta* | Enviar a foto da ordem para o servidor, limitando tipo e tamanho e trocando o nome do arquivo | Foto anexada à ordem | CT10<br>8.3, 3.5, 3.5.4 | Demonstração; atividade prática guiada<br>**Avaliação:** formativa (lista de verificação) |
| **A40**<br>150 h | Baixar arquivos: o tipo de mídia certo<br>*Nível: média* | Entregar a foto, o manual e a planilha ao navegador com o tipo de mídia correto | Área de arquivos da ordem | CT10<br>8.3, 3.5.1, 3.5.2, 3.5.3, 3.5.5, 3.4.6 | Atividade prática; desafio<br>**Avaliação:** formativa |
| **A41**<br>153,75 h | Relatórios: o resumo do mês<br>*Nível: média* | Gerar o relatório de ordens por máquina, pronto para imprimir, e a versão em CSV | Relatório mensal da oficina | CT09, CT13<br>8.4 | Exposição dialogada; atividade prática<br>**Avaliação:** formativa |
| **A42**<br>157,5 h | JSON e XML: trocando dados com o fornecedor — Etapa 2<br>*Nível: alta* | Importar a lista de peças em XML enviada pelo fornecedor e exportar o pedido em JSON | Etapa 2: arquivos, relatório e troca de dados | CT10, CT12<br>8.5, 8.6, 2.4.1, 2.3.1 | Demonstração; atividade prática guiada<br>**Avaliação:** formativa (portfólio, etapa 2) |
| **A43**<br>161,25 h | Notificações: o servidor que avisa<br>*Nível: alta* | Comparar perguntar toda hora com ser avisado e abrir o canal de avisos com SignalR | Canal de avisos entre servidor e painel | CT11<br>1.3, 1.4.3 | Dinâmica de grupo; demonstração; atividade prática guiada<br>**Avaliação:** formativa |
| **A44**<br>165 h | Aviso de ordem urgente no painel<br>*Nível: alta* | Avisar todos os painéis abertos quando uma ordem urgente chega pela API | Aviso de ordem urgente funcionando | CT11, CT13<br>1.3, 2.3.4 | Atividade prática; desafio<br>**Avaliação:** formativa (teste com dois navegadores) |
| **A45**<br>168,75 h | Revisão em pares e código limpo — Etapa 3<br>*Nível: média* | Revisar o pull request de outra dupla e melhorar o próprio código a partir dos comentários | Etapa 3: avisos e código revisado | CT03, CT07, CS03<br>6.3, 5.1 | Revisão em pares; atividade prática; feedback<br>**Avaliação:** formativa (portfólio, etapa 3) |
| **A46**<br>172,5 h | Entrega e apresentação do painel — Etapa 4<br>*Nível: alta* | Apresentar o painel a uma banca de colegas que faz o papel da oficina | Painel da oficina completo | CT03, CT06, CT07, CT09, CT10, CT11, CT12, CT13, CS03<br>6, 8.2, 8.3, 8.4 | Seminário (apresentações); avaliação prática<br>**Avaliação:** somativa da SA5 (portfólio e prova prática) e autoavaliação |

#### SA6 — O sistema que qualquer um abria (A47 a A52, 22,5 h)

| Aula | Tema | O que a turma faz | Entregável | Capacidades e conhecimentos | Estratégias e avaliação |
|---|---|---|---|---|---|
| **A47**<br>176,25 h | Estudo de caso: o sistema que qualquer um abria<br>*Nível: média* | Analisar o caso, localizar as falhas na lista OWASP Top 10 e procurar as mesmas falhas no próprio sistema | Quadro de análise do caso | CT13, CS02<br>1.3, 3.4.8 | Estudo de caso; trabalho em grupo; pesquisa orientada<br>**Avaliação:** formativa |
| **A48**<br>180 h | Login no painel: senha guardada com segurança<br>*Nível: alta* | Guardar a senha embaralhada (hash), entrar, sair e fechar o painel para quem não entrou | Painel com login | CT13<br>3.4, 8.2 | Demonstração; atividade prática guiada<br>**Avaliação:** formativa (lista de verificação) |
| **A49**<br>183,75 h | Quem pode o quê: papéis no painel e token na API<br>*Nível: alta* | Separar técnico e supervisor e proteger a API com token de teste, observando 401 e 403 | Rotas protegidas por papel | CT12, CT13<br>3.4.8, 3.6.4 | Exposição dialogada; atividade prática guiada<br>**Avaliação:** formativa (coleção do Postman) |
| **A50**<br>187,5 h | Publicação: preparar e colocar no servidor do laboratório<br>*Nível: alta* | Gerar a versão publicada, configurar o ambiente e abrir o sistema de outro computador da rede | Sistema aberto pela rede do laboratório | CT14, CT05<br>9 | Exposição dialogada; demonstração; atividade prática guiada<br>**Avaliação:** formativa (lista de verificação da publicação) |
| **A51**<br>191,25 h | Publicar uma versão nova sem perder os dados<br>*Nível: alta* | Publicar uma correção com migration, conferir os dados e escrever o roteiro de publicação | Segunda versão publicada e roteiro | CT14, CT13<br>9, 8.8 | Atividade prática; trabalho em grupo<br>**Avaliação:** formativa |
| **A52**<br>195 h | Parecer do caso, recuperação e fechamento da UC<br>*Nível: média* | Defender o parecer, demonstrar o sistema protegido e recuperar os critérios em aberto | Parecer técnico e sistema publicado na rede local | CT05, CT12, CT13, CT14, CS02<br>9, 3.4.8 | Painel temático; avaliação prática; recuperação<br>**Avaliação:** somativa da SA6; recuperação paralela; autoavaliação da UC |

Cada aula tem o próprio plano (seções A a I do briefing) e é aprovada uma a uma.

### Atividades não presenciais (30 h)

O quadro do Plano prevê 10 h no 1º semestre e 20 h no 2º (PC p. 23), mas não diz como cumpri-las (DIV-02). A proposta é dividir em seis atividades de 5 h, com roteiro impresso ou em PDF. Quem não tiver computador fora da escola usa o laboratório, o coworking ou a biblioteca em horário a combinar com a coordenação.

- **BE-NP1a — Minha ficha: um cadastro com o meu tema** (5 h, entre as aulas 3 e 5). Ler o roteiro (1 h), criar duas classes protegidas sobre um tema escolhido, como time, jogo ou coleção (3 h), e desenhar as duas classes à mão ou no draw.io (1 h). Evidência: projeto no repositório e desenho das classes. Devolutiva na aula 5: o desenho é a base do diagrama.
- **BE-NP1b — Personagens: cada um do seu jeito** (5 h, entre as aulas 9 e 11). Ler o roteiro (1 h), completar um projeto com três tipos de personagem que respondem de formas diferentes (3 h) e explicar por escrito o que é comum e o que é próprio (1 h). Evidência: projeto no repositório e explicação de meia página. Devolutiva na aula 11: conversa em duplas.
- **BE-NP2a — Coleta da pesquisa sobre frameworks** (5 h, entre as aulas 14 e 17). Escolher dois frameworks do Plano (1 h), preencher a ficha de coleta com dados das páginas oficiais (3 h) e registrar as fontes com data de acesso (1 h). Evidência: ficha de coleta com as fontes. Devolutiva na aula 17: a ficha é conferida antes do parecer.
- **BE-NP2b — A coleção de testes da minha API** (5 h, entre as aulas 22 e 25). Escrever os casos certos e errados de cada rota (2 h), montar a coleção do Postman (2 h) e anotar os defeitos encontrados (1 h). Evidência: coleção exportada no repositório e lista de defeitos. Devolutiva na aula 25: a coleção entra na Etapa 1.
- **BE-NP2c — README e perguntas do supervisor** (5 h, entre as aulas 31 e 34). Escrever o README de instalação (2 h), seguir o próprio README em uma pasta limpa (1 h) e responder a três perguntas do supervisor com consultas (2 h). Evidência: README e consultas no repositório. Devolutiva na aula 34: outra dupla testa o README.
- **BE-NP2d — Uma tela a mais para a oficina** (5 h, entre as aulas 41 e 45). Escolher uma necessidade da oficina (1 h), desenhar a tela no papel (1 h) e programá-la no painel (3 h). Evidência: tela funcionando e desenho. Devolutiva na aula 45: entra na revisão em pares.

## Conferência da proposta

Feita pelo programa `proposta_be.py`, que compara a proposta com a ementa e com o quadro oficial:

- 45 h + 10 h no 1º semestre e 150 h + 20 h no 2º, iguais ao quadro do Plano (PC p. 23). Total: 225 h.
- 14 de 14 capacidades técnicas e 4 de 4 socioemocionais aparecem em aula, têm critério de avaliação e são verificadas na aula de entrega da SA.
- 98 de 98 itens de conhecimento aparecem em pelo menos uma aula. Nenhum código fora da ementa.
- Nenhuma situação de aprendizagem atravessa a virada do semestre.

**Teste técnico prévio (24/12/2026).** Um protótipo pequeno, feito fora do material, confirmou que página MVC, rotas da API (respostas 200, 201, 400 e 404), envio de arquivo, canal do SignalR e Swagger funcionam juntos em um só projeto do .NET 10, e que a versão publicada é gerada. **Ainda não testados:** Entity Framework Core com SQL Server, testes com xUnit e de integração, login, token e acesso pela rede. Serão testados na preparação das aulas correspondentes.

## Etapa 3 — Validação (MSEP p. 144)

| Item | Responsável | Data | Parecer | Status |
|---|---|---|---|---|
| Plano de ensino de BE v0.1 | Docente responsável | 24/12/2026 | Aprovado sem ajustes: 6 SAs e estratégias; um sistema só, da oficina, do console à publicação; ASP.NET Core, Entity Framework Core com SQL Server, SignalR, Swagger, Postman e Insomnia; pesos 12/12/12/32/22/10; seis atividades não presenciais de 5 h; publicação só na rede do laboratório. Ciência das coordenações pendente (PEN-13). | Aprovado |
| Plano de ensino de BE v0.1 | (coordenação técnica) | | | Ciência pendente (PEN-13) |
| Plano de ensino de BE v0.1 | (coordenação pedagógica) | | | Ciência pendente (PEN-13) |

## Referências bibliográficas

Do Plano de Curso (PC p. 51). Disponibilidade na biblioteca: **verificar** (PEN-12). As obras são de linguagens e versões anteriores às usadas aqui; servem para os conceitos, e o código segue a documentação oficial.

**Básicas**

- ALVES, W. P. Programação orientada a objetos com Java 8. São Paulo: SENAI-SP Editora, 2017.
- ARAUJO, Kleitor F. C. Java EE 5: Guia Prático: Scriptlets, Servlets e JavaBeans. São Paulo: Érica, 2007.
- OLIVIERO, Carlos A. J. Faça um site: PHP 5.2 com MySQL 5.0: Comércio Eletrônico. São Paulo: Érica, 2010.
- SANCHES, Fabrício; ALTHMANN, Fábio. Desenvolvimento web com ASP.NET MVC. São Paulo: Editora Casa do Código, 2013.

**Complementares**

- SALVADOR, Fábio B. Programando em PHP: Integração com MySQL. São Paulo: Editora Viena, 2012.
- ALVES, William Pereira. Java para WEB: Desenvolvimento de Aplicações. São Paulo: Érica, 2015.
- NIEDERAUER, Juliano. Desenvolvendo Websites com PHP. São Paulo: Novatec, 2011.
- ALVES, Wesley Machado. Microsoft ASP: Recursos, Técnicas de Programação e Acesso a Dados. São Paulo: Érica, 2000.

Documentação técnica oficial: ver `../Referencias.md`.

## Histórico do plano

- **v0.1 (24/12/2026):** proposta inicial, para validação. Aprovada em 24/12/2026, sem ajustes.

---
*Gerado por `_fontes/gerar_plano_be.py` a partir de `_fontes/proposta_be.py`. Alterações: registrar em `09_Historico_de_Alteracoes`.*
