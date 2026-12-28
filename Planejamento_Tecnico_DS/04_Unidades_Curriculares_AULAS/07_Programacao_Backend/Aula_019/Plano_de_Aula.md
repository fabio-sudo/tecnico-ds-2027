
# BE-A019 — Projeto da API: planejamento e primeira rota

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 28/12/2026 · **Validação:** aprovada pelo docente responsável em 28/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro no histórico.
>
> **Base:**
>
> - Plano de ensino de BE v0.1, aprovado em 24/12/2026.
> - BE-SA4, aprovada em 24/12/2026.
> - BE-A001 a BE-A018 v0.1, aprovadas entre 25 e 28/12/2026.
> - A decisão do docente em 27/12/2026: seguir no Back-End, na ordem do plano de ensino.
>
> **Formato:** o mesmo molde das aulas aprovadas, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a aula tem **duas frases**, uma para cada metade: "primeiro o combinado, depois o código" e "uma coisa, um controller";
> - a primeira metade é **no papel**: a tabela de rotas e o quadro do projeto;
> - depois do intervalo, cada pessoa cria uma API de **campeonato**, junto com o docente;
> - no fim, a dupla cria a API da **oficina**, que segue com ela até a Aula 34.
>
> Empresa, máquinas, pessoas, times e placares são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | BE-A019 |
| Número da aula | 19 de 52 da UC |
| Unidade curricular | Programação Back-End (BE), 225 h: 195 h presenciais e 30 h não presenciais (PC p. 22-23 e 48) |
| Módulo | Específico I (PC p. 22) |
| Semestre | 2º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 23/08/2027 (segunda-feira) no cronograma mestre (ENC-0116). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). No mesmo cronograma, a Aula 20 é em 25/08/2027. |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 71,25 h das 195 h presenciais da UC |
| Tema | A tabela de rotas, o quadro do projeto e a primeira rota com *controller* |
| Situação de aprendizagem | BE-SA4 — API de ordens de serviço. **Aula 1 de 16 da SA** (Aula 19 da UC). Abre o projeto e a Etapa 1. |
| Pré-requisitos | Método, endereço, códigos e corpo em JSON (Aulas 13 a 16); criar e ligar um projeto ASP.NET Core (Aula 17); classe, `List` e LINQ (Aulas 2 a 10); Git em dupla (Aulas 14 a 19 de Lógica). |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador ou notebook por aluno (PC p. 51). Só é usado depois do intervalo. |
| Ferramentas | Visual Studio 2026 Community com o .NET 10 e a parte de web; Terminal; navegador; Git e conta no GitHub; kit de cartões e caderno impressos. **Precisa de internet** só para o GitHub, na AT05; há um plano B. A confirmação dos softwares com a TI está pendente (PEN-05), e a das contas, também (PEN-10). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **explicar** por que o combinado vem antes do código;
- **definir** o que entra, o que a API faz e o que sai em cada rota da oficina, também quando dá errado;
- **pôr em ordem** as tarefas do projeto e dizer quando cada uma está pronta;
- **criar** um projeto de API com *controllers* e **ligar**;
- **escrever** uma rota que devolve uma lista e outra que devolve um item só;
- **montar** o endereço a partir das duas linhas do código, antes de testar;
- **guardar** o projeto da dupla no GitHub e **executar** no outro computador, só com o README;
- **assumir** uma tarefa com nome e prazo.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| BE-CT05 | Preparar o ambiente necessário ao desenvolvimento back-end para a plataforma web | PC p. 48 | Criar o projeto de API (AT04 e AT05) e fazer funcionar no segundo computador (AT05, Parte C) |
| BE-CT06 | Definir os elementos de entrada, processamento e saída para a programação da aplicação web | PC p. 48 | A tabela de rotas da oficina (AT02), depois do ensaio da AT01 |
| BE-CT12 | Desenvolver API (web services) para integração de dados entre plataformas | PC p. 48 | As primeiras rotas em C\# (AT04 e AT05) |

São as capacidades da linha BE-A019 do plano de ensino aprovado.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 7.4 | Criação de projetos utilizando *framework* | PC p. 50 | Desenvolvido: o modelo de API com *controllers* |
| 2.2.1 | Recursos | PC p. 48 | Desenvolvido: equipamento e ordem, cada um com o seu endereço |
| 2.2.2 | Semântica da URL REST | PC p. 48 | Desenvolvido: plural, sem verbo, número no caminho, filtro depois do `?` |
| 1.4.2 | Recursos e interfaces | PC p. 48 | Desenvolvido: opções do modelo, pastas do projeto, janela do servidor |

**Fora do recorte de hoje:** número no caminho e filtro **no código** (Aula 20); receber dados (Aula 21); mudar e apagar (Aula 22); regras no serviço (Aula 23); banco de dados (Aulas 24 e 30 a 33); documentação automática (Aula 25). Tudo isso já aparece na tabela e no quadro, como combinado.

### Capacidade socioemocional

**BE-CS01 — Demonstrar autogestão** (PC p. 49) é a capacidade da SA4. Hoje são anotados os **primeiros fatos**: quem pergunta pela ordem das tarefas, quem assume um cartão, quem avisa que vai atrasar. O nível sai da rubrica do BE-SA4-CR08, parcial no fim de cada etapa e final na Aula 34.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Planejamento e Organização do Trabalho | O quadro do projeto (AT03) e "a minha organização" (E7) |
| Relações Socioprofissionais | Dividir as tarefas e conferir o trabalho de outra dupla sem corrigir por ela (AT02 e AT05) |
| Leitura e Comunicação | Tirar as rotas da fala do supervisor (AT02); escrever um README que outra pessoa entenda (AT05) |
| Raciocínio Lógico e Análise de Dados | Descobrir que tarefa depende de outra (AT03) |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: tabela com muita escrita | Dislexia ou dificuldade motora | Escrever no computador, no `ROTAS.md`; a pessoa dita, e a dupla escreve |
| AT02: a fala do supervisor | Dificuldade de leitura | Alguém lê em voz alta, como está no roteiro |
| AT03: recortar e mover cartões | Dificuldade motora | Kit já recortado; a pessoa dita, e outra move |
| AT03: doze cartões de uma vez | Atenção ou organização | Começar com os cinco das rotas; os outros entram depois |
| Visual Studio: letra pequena | Baixa visão | **Ctrl** e roda do mouse no editor; Lupa do Windows; telas impressas, ampliadas |
| AT04: digitar o *controller* | Dificuldade motora, ou ritmo diferente | A AT07: o código quase pronto, com linhas para escolher |
| Projeto em dupla por 16 aulas | Dificuldade de convivência | O docente forma as duplas; papéis escritos; trio, quando ajudar |
| BE-SA4-CR08: organizar as entregas | Dificuldade de planejamento | Um cartão por vez, com lembrete marcado, combinado com a equipe pedagógica |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico; o recorte do kit usa tesoura.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Combinar as rotas antes de programar é **qualidade** e **usabilidade** para quem usa a API.
    - Exigir técnico e data para concluir uma ordem é **integridade**.
    - Manter o repositório privado é **segurança**.
- **Na indústria:** a equipe da API e a do site quase nunca são a mesma. O que as une é o contrato escrito, e o quadro mostra a todos o que falta.
- **Na oficina da Horizonte:** o supervisor já pediu o painel. A API é a base dele.

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 48 a 51 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Função F1 | PC p. 13 |
| Elementos do plano de aula | MSEP p. 143 |
| Projeto: etapas, entregas em prazos espaçados e redirecionamento | MSEP p. 118-119 |
| Exposição dialogada, atividade prática e trabalho em grupo | MSEP p. 121 |
| Estratégia desafiadora | MSEP p. 137 |
| Função formativa da avaliação | MSEP p. 125 |
| Instrumentos: ficha de observação, portfólio e autoavaliação | MSEP p. 127, 128 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Diagnóstico e mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E4 e E5.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+20 | 20 | O caminho de hoje (1); a dúvida da Aula 18 e a devolutiva (4); a API (3); as etapas (2); os critérios (4); as duplas e a troca de lugar (6) | Exposição dialogada |
| E2 | T+20 a T+40 | 20 | AT01: sozinho (4), comparar (5), a turma (6), o combinado (5) | Atividade em dupla; exposição dialogada |
| E3 | T+40 a T+80 | 40 | AT02: a fala e as regras (5), escrever (20), conferir a de outra dupla (10), a tabela da turma (5) | **Trabalho em grupo (planejamento)** |
| E4 | T+80 a T+100 | 20 | AT03: o quadro (4), arrumar (9), o calendário (4), conferência (3) | **Trabalho em grupo (planejamento)** |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+100 a T+145 | 45 | AT04: criar (10), olhar e limpar (6), a classe e o *controller* (16), a sua rota (8), conferência (5) | **Atividade prática guiada** |
| E6 | T+145 a T+210 | 65 | AT05: combinar (3), Parte A (22), Parte B (14), Parte C (12), Parte D (6), conferência (8) | Atividade prática, em dupla |
| E7 | T+210 a T+225 | 15 | O combinado (2); organizar o trabalho (3); a próxima aula (3); antes de sair (7) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 20 + 20 + 40 + 20 + 45 + 65 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- abertura do projeto (E1): 20 min;
- planejamento no papel (E2, E3 e E4): 80 min;
- prática guiada, individual (E5): 45 min;
- prática em dupla, no projeto (E6): 65 min;
- fechamento (E7): 15 min.

### E1 — O projeto (T+0 a T+20, 20 min)

- **Docente:** retoma a frase do semáforo que teve mais vermelhos na Aula 18; entrega a `Devolutiva_Individual_SA3`; apresenta o desafio, as quatro etapas e os oito critérios; anuncia as duplas.
- **Alunos:** conhecem o que será cobrado; escrevem os nomes da dupla e como se avisam em caso de falta.
- **Recursos:** slides 1 a 7; caderno (o projeto em uma página).
- **Resultado esperado:** todos sabem o que entregam, quando e com quem.

### E2 — Cada um por si (T+20 a T+40, 20 min)

- **Docente:** aplica a **AT01**; conta quantas duplas escreveram os mesmos endereços; mostra o molde entra, faz, sai.
- **Alunos:** escrevem três pedidos sem conversar; comparam letra por letra; dizem por que não funcionaria.
- **Recursos:** slides 8 a 12; caderno (AT01).
- **Resultado esperado:** a turma completa a frase: primeiro o combinado, depois o código.

### E3 — A tabela de rotas da oficina (T+40 a T+80, 40 min)

- **Docente:** lê a fala do supervisor com a turma; acompanha a **AT02** com perguntas; só mostra a versão final depois da conferência entre duplas.
- **Alunos:** escrevem seis rotas: método, endereço, o que entra, o que a API faz e o que sai; conferem a tabela de outra dupla com a lista T1 a T5; corrigem a própria.
- **Recursos:** slides 13 a 19; caderno (AT02).
- **Resultado esperado:** oito rotas iguais para a turma inteira.

### E4 — O quadro do projeto (T+80 a T+100, 20 min)

- **Docente:** apresenta o quadro e o "pronto quando"; acompanha a **AT03**; mostra o calendário da turma; anota os primeiros fatos de autogestão.
- **Alunos:** põem doze cartões em ordem; escrevem três "pronto quando"; assumem os dois cartões de hoje.
- **Recursos:** slides 20 a 25; `Atividades/Kit_do_Quadro_AT03.pdf`; caderno (AT03).
- **Resultado esperado:** dois cartões em FAZENDO, com nome.

### Intervalo (15 min, não letivo)

O slide 26 fica na tela. É a hora de entregar o Material Teórico e a AT07 a quem precisar.

### E5 — A primeira rota do campeonato (T+100 a T+145, 45 min)

- **Docente:** cria o projeto no projetor, junto com a turma, na **AT04**; espera todos na tela das três caixas; pede o palpite do endereço antes do teste.
- **Alunos:** criam a `ApiDoCampeonato`; veem a previsão do tempo; apagam o exemplo; escrevem o `TimesController`; fazem sozinhos a rota do líder.
- **Recursos:** slides 27 a 38; Visual Studio; navegador; pasta `AT04_ParaCopiar`; caderno (AT04).
- **Resultado esperado:** a lista dos times e o líder no navegador de cada pessoa.

### E6 — A API da oficina nasce (T+145 a T+210, 65 min)

- **Docente:** acompanha a **AT05**; confere cada dupla com a lista G1 a G6; ajuda quem precisa a escrever o novo plano.
- **Alunos:** criam a `ApiDaOficina` e a rota dos equipamentos; enviam ao GitHub; completam a tabela, o quadro e o README; a segunda pessoa clona e executa só com o README.
- **Recursos:** slides 39 a 48; Visual Studio; Terminal; GitHub; pasta `AT05_ParaCopiar`; caderno (AT05).
- **Resultado esperado:** o mesmo projeto funcionando nos dois computadores: a primeira peça do portfólio.

### E7 — Fechamento (T+210 a T+225, 15 min)

- **Docente:** volta ao número da AT01; ouve dois planos; anuncia a Aula 20; recolhe as folhas.
- **Alunos:** escolhem um cartão, uma ação e um lugar; marcam o semáforo; respondem à pergunta dos tornos; desligam os servidores e saem das contas.
- **Recursos:** slides 49 a 53; caderno (fechamento).
- **Resultado esperado:** o docente sabe por onde começar a Aula 20 e o que cada dupla deve.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 14 seções curtas:

1. o mapa dos botões;
2. entra, a API faz, sai;
3. montar uma tabela de rotas;
4. o quadro do projeto;
5. criar o projeto;
6. o que nasceu na pasta;
7. uma coisa, um *controller*;
8. um *controller* por partes;
9. do pedido ao método;
10. quando aparece um erro;
11. a pasta e os papéis do projeto;
12. para ir além: o endereço automático;
13. palavras novas;
14. confira o que você aprendeu.

O exemplo inteiro é de uma coleção de jogos. As atividades são de um campeonato e da oficina. Assim, o material ajuda sem dar a resposta. **Entregue no intervalo**, depois da AT03.

**Apresentação:** `Apresentacao.pptx`, 53 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Os slides 11, 12, 19, 24, 33 a 35, 37, 38 e 49 mostram respostas: só projete na conferência.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides, **depois da aula**.
- As demais respostas ficam nas anotações e no gabarito.

**Guias das ferramentas:** os do Visual Studio e do Git são os mesmos de Lógica, em `../../01_Logica_de_Programacao/Ferramentas/`, sem mudança. As telas do projeto de API estão no Guia do Docente, seção 4.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10 e a parte de web, Terminal, navegador e GitHub. |
| Como criar o projeto | Modelo **API Web do ASP.NET Core**, "Usar controles" marcada, HTTPS e OpenAPI desmarcados. Guia do Docente, seção 4, passos 1 a 5. |
| Passo a passo | Guia do Docente, seção 4 (as ferramentas) e seção 5, E5 e E6. |
| Código-fonte completo | `Material_do_Docente/Gabaritos/Codigo/`: um projeto para cada atividade (AT04, AT05, AT06 e AT07). |
| Explicação do código | Material Teórico, seções 7 a 9. |
| Resultado esperado | A API responde a lista dos equipamentos nos dois computadores da dupla. |
| Exemplos de entrada e saída | A entrada é o pedido. As saídas estão abaixo. |
| Possíveis erros e correção | Gabarito, seções 4 e 5; Material Teórico, seção 10; Guia do Docente, seção 7. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

O *controller* da oficina, no fim da AT05:

```csharp
using ApiDaOficina.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace ApiDaOficina.Controllers
{
    [ApiController]
    [Route("api/equipamentos")]
    public class EquipamentosController : ControllerBase
    {
        private List<Equipamento> equipamentos = new List<Equipamento>
        {
            new Equipamento(1, "PRENSA-02", "Prensa", 2015),
            new Equipamento(2, "PRENSA-05", "Prensa", 2019),
            new Equipamento(3, "PRENSA-08", "Prensa", 2012),
            new Equipamento(4, "PRENSA-11", "Prensa", 2021),
            new Equipamento(5, "TORNO-01", "Torno", 2025),
            new Equipamento(6, "TORNO-02", "Torno", 2026)
        };

        [HttpGet]
        public List<Equipamento> Listar()
        {
            return equipamentos;
        }
    }
}
```

O que as duas APIs responderam, na execução real de 28/12/2026:

| O pedido | A resposta |
|---|---|
| `GET /api/equipamentos` | 200 e a lista em JSON, com as seis máquinas |
| `GET /api/ordens` | 404: está combinada, e só é feita na Aula 20 |
| `GET /api/times` | 200 e a lista em JSON, com os quatro times |
| `GET /api/times/lider` | 200 e `{"id":3,"nome":"Laranja","pontos":9}` |
| `GET /api/time` | 404 |
| `POST /api/times` | 405 |

**Validação técnica (28/12/2026):**

- Todos os projetos do gabarito, o da AT07, o exemplo do Material Teórico e o plano B foram criados pelo modelo, compilados e executados com o .NET SDK 10.0.100. Os pedidos das atividades foram enviados e as respostas, conferidas (`_fontes/codigo_be_a019.py`).
- As janelas de criar o projeto são do **Visual Studio 2026 de verdade**. As respostas foram abertas no Microsoft Edge (`_fontes/capturas_be_a019.py`).
- Dezesseis erros comuns foram provocados de propósito, e as mensagens do gabarito foram copiadas da tela.
- O caminho do Git foi executado inteiro, com duas pessoas fictícias e uma pasta no lugar do GitHub: criar, enviar, clonar, **executar o clone**, enviar de volta e trazer. `bin` e `obj` ficaram fora.
- As telas em texto foram comparadas, linha por linha, com as execuções (`_fontes/confere_textos_be.py`).

**Não testado:**

- o convite e o clone pelo **site** do GitHub nesta aula: o caminho foi testado nas Aulas 15 a 19 de Lógica;
- o botão "Enviar solicitação" do arquivo `.http`, no Visual Studio;
- a edição Community do Visual Studio;
- o projeto criado **com** HTTPS ou com OpenAPI, dentro do Visual Studio;
- uma pasta da rede da escola no lugar da nuvem;
- os tempos com uma turma real.

**Falta uma tela:** a do Gerenciador de Soluções com as pastas do projeto. No lugar dela há um desenho.

**Pendente:** conferir no laboratório o modelo de API e o acesso ao GitHub (PEN-05), e as contas dos alunos (PEN-10), **antes da aula**.

## F. Atividades

`Atividades/Atividades_Aula_019.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Individual, depois em dupla: cada um por si (papel) | 20 min |
| AT02 | Em dupla: a tabela de rotas da oficina (papel) | 40 min |
| AT03 | Em dupla: o quadro do projeto (kit de cartões) | 20 min |
| AT04 | Prática guiada, individual: a primeira rota do campeonato (Visual Studio) | 45 min |
| AT05 | Prática em dupla: a API da oficina nasce (Visual Studio e GitHub) | 65 min |
| AT06 | Complementar, para quem terminar antes: as partidas | 20 min |
| AT07 | Apoio, para alunos com dificuldade: complete o *controller* | 25 min, no lugar das Partes C e D da AT04 |

**Atividade não presencial:** nenhuma começa hoje. A BE-NP2b, a coleção de testes, é entre as Aulas 22 e 25, e já aparece no quadro.

Anexos:

- `Atividades/Kit_do_Quadro_AT03.pdf` (2 folhas por dupla);
- a pasta `Codigo_Fonte/`, com o que não vale a pena digitar e os três papéis do projeto;
- as tabelas, as listas de verificação e a página de fechamento, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_019.md`. A avaliação é **formativa**, como está na linha BE-A019 do plano de ensino. Nenhum critério da SA4 é fechado hoje.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Tabela de rotas (BE-CT06): o começo do BE-SA4-CR02 | Formativa, em dupla | Lista T1 a T5, conferida por outra dupla | `ROTAS.md` |
| Projeto no GitHub, com a primeira rota (BE-CT05 e BE-CT12) | Formativa, em dupla; **primeira peça do portfólio** (MSEP p. 128) | Lista G1 a G6 | O repositório da dupla |
| Quadro do projeto e autogestão (BE-CS01): o começo do BE-SA4-CR08 | Formativa, **sem nível hoje** | Ficha de observação (MSEP p. 127) | `QUADRO.md` e fatos anotados |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página de fechamento do caderno |

**Para as 16 aulas da SA4:** `Avaliacao/Acompanhamento_SA4.md` reúne a ficha da autogestão, o portfólio das quatro etapas e os combinados de cada dupla.

**Recuperação:** contínua. Cada etapa é revista antes da seguinte (Critérios, seção 5; MSEP p. 157).

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 28/12/2026)

1. **O projeto usa *controllers* desde o primeiro dia.** As próximas aulas (regras, testes, documentação) são mais simples com cada coisa no seu lugar. O estilo da Aula 17 foi a porta de entrada, e continua certo.
2. **A primeira metade é sem computador.** A tabela e o quadro vêm antes do código.
3. **O treino é individual, e o projeto é em dupla.** Primeiro, cada um faz a rota do campeonato.
4. **Todo endereço começa com `/api` e usa o plural.** O status vai sem acento (`Concluida`), porque é o nome que estará no código.
5. **O endereço é escrito por extenso** (`"api/times"`), e não com `[controller]`. Dá para ler e achar. O outro jeito está no Material Teórico, seção 12.
6. **HTTPS e OpenAPI desmarcados.** O HTTPS, pelo mesmo motivo da Aula 17. O OpenAPI pede um pacote e entra na Aula 25, com a documentação.
7. **Os dados ficam numa lista dentro do *controller*, por enquanto.** As Aulas 21 e 24 resolvem isso.
8. **O repositório é privado, um por dupla,** com o nome `api-da-oficina`. A cada aula, os papéis trocam.
9. **O quadro é um arquivo, o `QUADRO.md`,** dentro do projeto. O histórico do Git mostra quando mudou.
10. **O projeto fica na pasta `BE`,** e não na `BE\Aula19`: ele vive até a Aula 34.
11. **A rubrica da autogestão tem quatro níveis,** é da pessoa, e tem um nível parcial no fim de cada etapa.
12. **O docente forma as duplas,** antes da aula, com o que viu na SA3.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a sequência didática, o assunto em uma página e a preparação;
    - o Visual Studio e o GitHub, passo a passo, com telas reais;
    - o passo a passo de cada atividade, o registro e os problemas de laboratório.
- `Gabaritos/Gabarito_Aula_019.md` — respostas de todas as atividades e do Material Teórico.
- `Gabaritos/Codigo/` — os projetos prontos.
- `Plano_B/` — criar pelo Terminal, o projeto pronto para quem perdeu o começo e o trabalho sem internet ou sem conta.
- `../Avaliacao/` — critérios e instrumentos da aula, com a recuperação, e o acompanhamento da SA4.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha BE-A019 do plano de ensino aprovado: BE-CT05, BE-CT06 e BE-CT12 (PC p. 48); BE-CS01 (PC p. 49); 1.4.2, 2.2.1 e 2.2.2 (PC p. 48); 7.4 (PC p. 50). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Projeto (p. 118-119), estratégias (p. 121), avaliação (p. 125, 127, 128, 129 e 129-133), estratégia desafiadora (p. 137), plano de aula (p. 143), diagnóstico e mediação (p. 152), feedback e recuperação (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 48 e 50). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: escrever as seis rotas (AT02), todos criarem o projeto ao mesmo tempo (AT04) e o convite do GitHub (AT05). Se faltar tempo, a Parte C da AT05 passa para o começo da Aula 20, com o novo plano escrito. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com 14 seções e figuras. |
| Existem exemplos práticos? | Sim: quatro projetos no gabarito, o exemplo dos jogos e o plano B, todos funcionando. |
| Existem atividades contextualizadas? | Sim: o campeonato, as partidas, a coleção de jogos e a oficina da Horizonte. |
| Os exemplos de código estão corretos? | Sim: compilados e executados em 28/12/2026 (seção E). A conferência no laboratório está pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: as listas T1 a T5 e G1 a G6 e a rubrica do BE-SA4-CR08. |
| Existem instrumentos de avaliação? | Sim: listas de verificação, ficha de observação, portfólio, semáforo e registro. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 28/12/2026. Livros do PC p. 51 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: o papel antes da tela, uma rota por vez, a mesma tarefa duas vezes; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: os endereços da Aula 16, o projeto da Aula 17, os pedidos da Aula 18, a classe e a lista das Aulas 2 a 10 e o Git em dupla de Lógica. |
| Está registrada no cronograma? | Sim, BE-A019 no cronograma mestre (ENC-0116, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 28/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 28/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
