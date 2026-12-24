# BE-SA3 — Qual framework a Horizonte deve adotar?

> **Status de produção:** Proposta aguardando validação do docente responsável · **Versão:** v0.1 · **Categoria:** proposta da equipe. Empresas, pessoas e dados fictícios, criados para fins didáticos.

## 1. Identificação

| Campo | Valor |
|---|---|
| Código | BE-SA3 |
| Título | Qual framework a Horizonte deve adotar? |
| Estratégia | Pesquisa aplicada (MSEP p. 114-115) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 2º (variante 3S, PC p. 23) |

## 2. Unidade curricular

Programação Back-End (BE), 225 h, PC p. 48-51.

## 3. Carga horária

22,5 h presenciais (6 encontros de 225 min) + 5 h não presenciais = 27,5 h.

## 4. Aulas relacionadas

- **BE-A013** — O que acontece quando o navegador pede uma página
- **BE-A014** — Métodos HTTP e parâmetros: conversando com uma API pronta
- **BE-A015** — Códigos de status, cabeçalhos e tipos de mídia
- **BE-A016** — Web services: REST, JSON e XML
- **BE-A017** — Framework na prática: o primeiro projeto ASP.NET Core
- **BE-A018** — Entrega da SA3: parecer sobre o framework

Atividades não presenciais:

- **BE-NP2a — Coleta da pesquisa sobre frameworks** (5 h, entre as aulas 14 e 17). Escolher dois frameworks do Plano (1 h), preencher a ficha de coleta com dados das páginas oficiais (3 h) e registrar as fontes com data de acesso (1 h). Evidência: ficha de coleta com as fontes. Devolutiva na aula 17: a ficha é conferida antes do parecer.

## 5. Capacidades técnicas

- **BE-CT04** — Identificar as características de programação back-end em ambiente web *(PC p. 48)*
- **BE-CT05** — Preparar o ambiente necessário ao desenvolvimento back-end para a plataforma web *(PC p. 48)*
- **BE-CT06** — Definir os elementos de entrada, processamento e saída para a programação da aplicação web *(PC p. 48)*
- **BE-CT08** — Definir os frameworks a serem utilizados no desenvolvimento da aplicação web *(PC p. 48)*

## 6. Capacidades socioemocionais

- **BE-CS04** — Demonstrar autonomia *(PC p. 49)*

## 7. Conhecimentos (ementa, PC p. 48-50)

- 1 Ambiente de desenvolvimento web
- 1.1 Definição
- 1.2 Histórico
- 1.3 Características
- 1.4 Ambiente de desenvolvimento
- 1.4.1 Instalação e configuração
- 1.4.2 Recursos e interfaces
- 1.4.3 Gerenciamento de dependências
- 2 Web Services
- 2.1 Definição
- 2.2 REST
- 2.2.1 Recursos
- 2.2.2 Semântica da URL REST
- 2.3 Padrão JSON
- 2.4 XML
- 2.4.1 Sintaxe básica
- 2.4.2 Tipos de dados
- 2.4.3 Formatação
- 3 Protocolo HTTP
- 3.1 Definição
- 3.2 Métodos HTTP
- 3.2.1 GET
- 3.2.2 POST
- 3.2.3 PUT
- 3.2.4 DELETE
- 3.2.5 PATCH
- 3.2.6 OPTIONS
- 3.3 Tipos de passagem de parâmetros
- 3.3.1 Query parameters
- 3.3.2 Body parameters
- 3.4 Cabeçalhos HTTP
- 3.4.1 Host
- 3.4.2 Accept
- 3.4.3 User-Agent
- 3.4.4 Request Method
- 3.4.5 Accept-Language
- 3.4.6 Content-Type
- 3.4.7 application/json
- 3.4.8 Authorization
- 3.5 Media Types
- 3.5.1 application
- 3.5.2 text
- 3.5.3 video
- 3.5.4 image
- 3.5.5 vnd
- 3.6 Códigos de status
- 3.6.1 1XX - Informacionais
- 3.6.2 2XX - Códigos de sucesso
- 3.6.3 3XX - Redirecionamento
- 3.6.4 4XX - Erros originados no cliente
- 3.6.5 5XX - Erros originados no servidor
- 5.2.2 Postman
- 5.2.3 Insomnia
- 7 Frameworks
- 7.1 Definição
- 7.2 Modelos e tipos
- 7.3 Instalação e configuração
- 7.4 Criação de projetos utilizando framework

## 8. Estratégia de aprendizagem desafiadora

Pesquisa aplicada — MSEP p. 114-115. Escolha conforme MSEP 3.2.1.5, Etapa 2, b) (p. 137).

## 9. Contextualização profissional

Metalúrgica Horizonte (empresa fictícia): fabricante de peças estampadas para a indústria de máquinas agrícolas, com linha de prensas, três turnos e equipe própria de TI industrial. É a mesma empresa de Lógica: lá a turma fez o Monitor de Turno; aqui ela constrói o sistema da oficina de manutenção.

O sistema da oficina funciona, mas só no computador onde foi instalado. O supervisor quer abrir pelo navegador, o Front-End quer consumir os dados e a TI não quer escolher uma ferramenta "porque está na moda". A equipe já programa em C#, os servidores são Windows e o sistema precisa ter suporte por vários anos.

## 10. Desafio

Investigue como a web funciona e responda, com base em fontes confiáveis: qual framework back-end a Horizonte deve adotar? Compare o ASP.NET Core com dois dos frameworks citados no Plano de Curso (Django, Laravel, Spring Boot ou Rails) usando critérios definidos pela equipe. Diga também em que situação você recomendaria outro. Teste a escolha criando e rodando um primeiro projeto.

## 11. Resultados esperados

- Parecer técnico de uma a duas páginas, com critérios, comparação, recomendação e fontes
- Coleção do Postman usada para explorar uma API pronta
- Primeiro projeto ASP.NET Core rodando

## 12. Recursos disponíveis

- API do campeonato (entregue pronta, roda no computador do aluno)
- Postman e Insomnia
- Ferramentas do desenvolvedor do navegador (F12)
- Visual Studio 2026 Community e .NET 10
- Documentação oficial dos frameworks
- Biblioteca e ambiente de coworking

## 13. Etapas de desenvolvimento

1. Entender o pedido e a resposta e formular a pergunta da pesquisa (aula 13)
2. Explorar uma API pronta: métodos, status, cabeçalhos e formatos (aulas 14 a 16)
3. Coletar informações em fontes oficiais (atividade não presencial)
4. Preparar o ambiente e testar o framework (aula 17)
5. Analisar, escrever e defender o parecer (aula 18)

## 14. Critérios de avaliação

Dicotômico = atende/não atende (escala de cotejo); gradual = rubrica com 4 níveis (MSEP p. 129-133). A conversão em menção ou nota depende do Regimento da unidade (PEN-04).

| Id | Tipo | Capacidades | Critério |
|---|---|---|---|
| BE-SA3-CR01 | Dicotômico | BE-CT04, BE-CT06 | Envia à API pronta os pedidos solicitados e explica a entrada, o processamento, a saída e o código de status de cada um. |
| BE-SA3-CR02 | Dicotômico | BE-CT05 | O ambiente está pronto: o projeto ASP.NET Core é criado, roda e recebe um pacote sem ajuda. |
| BE-SA3-CR03 | Dicotômico | BE-CT08 | O parecer compara três frameworks em pelo menos quatro critérios e recomenda um deles com argumentos ligados ao contexto da empresa. |
| BE-SA3-CR04 | Dicotômico | BE-CT08, BE-CS04 | Toda afirmação do parecer tem fonte identificada, com preferência para a documentação oficial. |
| BE-SA3-CR05 | Gradual | BE-CS04 | Autonomia: busca, seleciona e confere as informações antes de pedir a resposta (rubrica de 4 níveis). |

## 15. Instrumentos de avaliação

- Relatório: parecer técnico (MSEP p. 127-128)
- Prova prática de HTTP (aula 18)
- Lista de verificação do ambiente
- Ficha de observação da autonomia
- Autoavaliação

## 16. Evidências

- Parecer com as fontes
- Ficha de coleta da pesquisa
- Coleção do Postman
- Projeto ASP.NET Core no repositório

## 17. Orientações ao docente

- Treino antes do desafio, com exemplo do cotidiano: pedir um lanche no balcão (cliente, garçom e cozinha) e consultar a API de um campeonato.
- Pesquisa aplicada (MSEP p. 114-115): há pergunta, critérios, coleta, análise e aplicação. O parecer pode recomendar outro framework, desde que os argumentos sustentem a recomendação. O curso segue com ASP.NET Core nos dois casos.
- A aula 15 tem muitos itens da ementa. Eles são reconhecidos em um quadro de consulta e praticados aos poucos nas SAs seguintes; não devem ser decorados.
- SOAP é citado nas recomendações do Plano (PC p. 51): na aula 16, só comparar com REST, sem desenvolver.
- Verificar com antecedência se o Postman e o Insomnia abrem no laboratório sem exigir conta. A alternativa são os arquivos .http do Visual Studio.

## 18. Estratégias de recuperação

Contínua: conferência da ficha de coleta antes da análise. Paralela: refazer a exploração da API com outro conjunto de pedidos e reescrever a parte do parecer que não atingiu o critério (MSEP p. 157).

---
*Gerado por `_fontes/gerar_plano_be.py` a partir de `_fontes/proposta_be.py`. Alterações: registrar em `09_Historico_de_Alteracoes`.*
