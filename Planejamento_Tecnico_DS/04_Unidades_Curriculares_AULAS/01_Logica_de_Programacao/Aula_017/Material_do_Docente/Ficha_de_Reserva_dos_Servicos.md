# Ficha de reserva: o que dizem as páginas dos três serviços

**LOG · SA4 · Aula 17 · AT05** · Uso do docente. **Entregue aos alunos só se a internet não funcionar.** Com internet, a pesquisa é a atividade.

> Resumo, com as nossas palavras, do que estava nas páginas oficiais em **24/12/2026**. Preço e plano mudam: reabra as páginas na véspera da aula. Na parte 6 do Quadro, o aluno copia o título, o endereço e a data **desta ficha** (24/12/2026), porque foi nesse dia que a página foi lida.

## Como usar sem internet

1. Recorte: uma ficha para cada pessoa do trio.
2. Cada um lê a sua, responde às três perguntas da AT05, Parte A, **com as próprias palavras**, e ensina o trio.
3. Quem recebe a carta 3 usa também o quadro "O site pode impedir?", no fim.

## GitHub

- **Pessoas.** O plano gratuito para contas pessoais permite trabalhar com um número ilimitado de colaboradores. Os repositórios públicos têm todos os recursos. Os privados também são ilimitados, mas com um conjunto menor de recursos.
- **Revisão.** A proposta para juntar uma mudança se chama *pull request* (na página em português, "solicitação de pull"). Antes de juntar, a equipe discute, examina e aprova.
- **Combina com.** O site acompanha todas as etapas de um projeto: planejar, criar, revisar, testar, entregar e operar. Um dos recursos é o GitHub Actions, para automatizar testes e entregas.
- **Fontes, lidas em 24/12/2026:**
    - *Planos do GitHub*. https://docs.github.com/pt/get-started/learning-about-github/githubs-plans
    - *Solicitações de pull*. https://docs.github.com/pt/pull-requests/reference/pull-requests
    - *O que é o GitHub?* https://docs.github.com/pt/get-started/start-your-journey/what-is-github

## Bitbucket

- **Pessoas.** O plano Free é gratuito para até 5 usuários, com repositórios públicos e privados ilimitados. Acima disso, há o plano Standard (US$ 3,65 por usuário, por mês) e o Premium (US$ 8 por usuário, por mês).
- **Revisão.** O pedido se chama *pull request*. O autor escolhe os revisores. Quem revisa recebe um aviso, comenta e, se estiver de acordo, clica em **Approve** (aprovar).
- **Combina com.** O Bitbucket é da Atlassian, a mesma empresa do Jira, que controla tarefas. Um repositório pode ser ligado a um projeto do Jira.
- **Fontes, lidas em 24/12/2026:**
    - *Precificação do Bitbucket*. https://www.atlassian.com/br/software/bitbucket/pricing
    - *Use pull requests for code review* (em inglês). https://support.atlassian.com/bitbucket-cloud/docs/use-pull-requests-for-code-review/
    - *Página inicial do Bitbucket*. https://www.atlassian.com/br/software/bitbucket

## Azure Repos

- **Pessoas.** O Azure Repos faz parte do Azure DevOps. Os cinco primeiros usuários de uma organização são gratuitos. Os repositórios Git privados são ilimitados. A partir do sexto usuário, cobra-se por pessoa (US$ 6 por mês).
- **Revisão.** O pedido se chama *pull request* (na página em português, "solicitação de pull"). Quem revisa passa pelas alterações, comenta e **vota** para aprovar ou rejeitar.
- **Combina com.** Os outros serviços do Azure DevOps: Azure Boards (planejar e acompanhar tarefas), Azure Pipelines (testar e entregar), Azure Test Plans e Azure Artifacts.
- **Fontes, lidas em 24/12/2026:**
    - *Perguntas frequentes sobre cobrança*. https://learn.microsoft.com/pt-br/azure/devops/organizations/billing/billing-faq?view=azure-devops
    - *Sobre solicitações de pull e permissões*. https://learn.microsoft.com/pt-br/azure/devops/repos/git/about-pull-requests?view=azure-devops
    - *O que é o Azure DevOps?* https://learn.microsoft.com/pt-br/azure/devops/user-guide/what-is-azure-devops?view=azure-devops
    - O preço por pessoa: *Preços do Azure DevOps Services*. https://azure.microsoft.com/pt-br/pricing/details/devops/azure-devops-services/

## O site pode impedir uma mudança sem aprovação? (carta 3)

A pergunta vale para um repositório **privado**, no plano **gratuito**.

| Serviço | O que a página diz | Fonte |
|---|---|---|
| **GitHub** | Revisor obrigatório e ramificação protegida, em repositório privado, aparecem entre os recursos do GitHub Pro, que é pago | *Planos do GitHub*, "GitHub Pro" |
| **Bitbucket** | Sem o plano Premium, o site avisa que falta uma aprovação, mas deixa juntar. Para impedir, é preciso o Premium | *Suggest or require checks before a merge*. https://support.atlassian.com/bitbucket-cloud/docs/suggest-or-require-checks-before-a-merge/ |
| **Azure Repos** | Existe a política "Exigir um número mínimo de revisores". A página não cita plano pago: **confirmar antes de decidir** | *Políticas de ramificação*. https://learn.microsoft.com/pt-br/azure/devops/repos/git/branch-policies-overview?view=azure-devops |
