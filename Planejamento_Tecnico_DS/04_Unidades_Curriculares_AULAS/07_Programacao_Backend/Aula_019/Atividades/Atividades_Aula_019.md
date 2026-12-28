
# Aula 19 — Caderno de atividades

**Programação Back-End (BE) · SA4 — API de ordens de serviço**

> Empresa, pessoas, times e placares **fictícios**, criados para fins didáticos. Hoje começa o **projeto da dupla**: ele vai até a Aula 34. Crie a pasta `BE\Aula19`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Cada um por si | Individual, depois em dupla | 20 min | E2 |
| AT02 | A tabela de rotas da oficina | Em dupla | 40 min | E3 |
| AT03 | O quadro do projeto | Em dupla | 20 min | E4 |
| AT04 | A primeira rota do campeonato | Cada um no seu computador, junto com o docente | 45 min | E5 |
| AT05 | A API da oficina nasce | Em dupla | 65 min | E6 |
| AT06 | Complementar: as partidas | Individual | 20 min | Para quem terminar antes |
| AT07 | Apoio: complete o controller | Individual ou em dupla | 25 min | No lugar das Partes C e D da AT04, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- na pasta `Codigo_Fonte`: `AT04_ParaCopiar`, `AT05_ParaCopiar` e `AT07_CompleteOController`;
- em papel: o `Kit_do_Quadro_AT03`, um por dupla.

**Traga de casa:** a folha das rotas da oficina (AT06 da Aula 16) e a sua conta do GitHub.

**Duas frases para hoje:** *primeiro o combinado, depois o código.* E: *uma coisa, um controller.*

<div style="break-before: page"></div>

## O projeto em uma página

A Horizonte aprovou o *framework*. Agora ela quer a **API da oficina**: o serviço que guarda as ordens de manutenção e atende o painel do supervisor, as páginas de Front-End e, no próximo semestre, o aplicativo dos técnicos. A API é da **sua dupla**.

<img src="../img/etapas_da_sa4.png" alt="As quatro etapas do projeto. Etapa 1, Aulas 19 a 25: a API responde a tabela de rotas. Etapa 2, Aulas 26 a 29: as regras têm teste automático. Etapa 3, Aulas 30 a 33: as ordens ficam num banco de dados. Etapa 4, Aula 34: a dupla apresenta e entrega" width="560">

> **A regra que ninguém pode quebrar:** nenhuma ordem é concluída sem técnico e sem data.

**Como o projeto será avaliado.** São oito critérios. Vocês veem todos agora, no primeiro dia:

| | Com palavras simples | Quando |
|---|---|---|
| CR01 | Todas as rotas respondem com o código e o formato combinados | Etapa 1 e Aula 34 |
| CR02 | A tabela de rotas diz o que a API faz de verdade, e dado errado volta com 400 | Etapa 1 e Aula 34 |
| CR03 | As regras são cumpridas, e há teste para elas | Etapa 2 e Aula 34 |
| CR04 | O banco nasce do zero no computador de qualquer pessoa, e os dados não somem | Etapa 3 e Aula 34 |
| CR05 | Outra dupla baixa o projeto e põe para rodar **só lendo o README** | Aula 34 |
| CR06 | O desenho das classes é igual ao sistema | Etapa 2 e Aula 34 |
| CR07 | Cada parte do código faz uma coisa só, com nome claro | Da Aula 23 em diante |
| CR08 | A dupla se organiza: quadro em dia, entregas no prazo e novo plano quando atrasa | **Desde hoje** |

A minha dupla: ______________________________ e ______________________________

<div style="break-before: page"></div>

## AT01 — Cada um por si

Nome: ______________________________________

- **Contextualização:** uma pessoa faz a tela do campeonato. Outra faz a API. Cada uma no seu canto, sem conversar. Vai funcionar?
- **Objetivo:** descobrir por que a tela e a API precisam de um combinado **antes** do código.
- **Tempo estimado:** 20 min (sozinho 4, comparar 5, a turma 6, explicação 5).
- **Recursos:** lápis e papel. Computador fechado.
- **Conhecimentos envolvidos:** 2.2.1 Recursos; 2.2.2 Semântica da URL REST (PC p. 48).
- **Capacidades desenvolvidas:** BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48).
- **Requisitos:** a Aula 16. **Entregáveis:** esta folha.
- **Critérios de avaliação:** formativa, sem nota. Não existe resposta errada na parte 1.
- **Evidências esperadas:** a tabela preenchida e a frase da parte 3.

**1. Sozinho, sem conversar (4 min).** Que pedido faz cada coisa? O endereço começa depois de `localhost:5080`.

| O que a tela precisa | Método | O&nbsp;endereço&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | O&nbsp;que&nbsp;volta&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|
| Ver todos os jogadores do campeonato | <br><br> | | |
| Cadastrar uma partida nova | <br><br> | | |
| Ver só as partidas de sábado | <br><br> | | |

**2. Agora comparem, letra por letra (5 min).** O **mesmo** método e o **mesmo** endereço, sem uma letra diferente?

| | Igual | Diferente. O quê?&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|
| Os jogadores | <br> | |
| A partida nova | <br> | |
| As de sábado | <br> | |

Quantas duplas da turma ficaram iguais nas três? \_\_\_\_\_\_\_\_ de \_\_\_\_\_\_\_\_

**3.** Se eu fizesse a tela e você fizesse a API, ia funcionar? \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Por quê?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT02 — A tabela de rotas da oficina

Dupla: ______________________________ e ______________________________

- **Contextualização:** três equipes vão usar a API da oficina. Se cada uma imaginar um endereço, nada funciona. A tabela de rotas é o **combinado**: ela diz o que entra, o que a API faz e o que sai.
- **Objetivo:** definir a entrada, o processamento e a saída de cada rota da API.
- **Tempo estimado:** 40 min (escrever 25, trocar e conferir 10, fechar a da turma 5).
- **Recursos:** a folha da AT06 da Aula 16; o quadro de consulta da Aula 15; o Material Teórico, seções 2 e 3.
- **Conhecimentos envolvidos:** 2.2.1 Recursos; 2.2.2 Semântica da URL REST (PC p. 48).
- **Capacidades desenvolvidas:** BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48).
- **Requisitos:** a AT01. **Entregáveis:** a tabela da dupla, conferida por outra dupla.
- **Critérios de avaliação:** formativa. Prepara o BE-SA4-CR02 — "A tabela de entrada, processamento e saída corresponde à API, e dado inválido é recusado com 400."
- **Evidências esperadas:** as oito rotas e a lista T1 a T5 marcada.

**O que o supervisor contou:**

> "No painel eu quero ver todas as máquinas e todas as ordens. De manhã eu só me interesso pelas **abertas**. Quando clico numa ordem, quero ver **ela**, com tudo. Se o operador acha um defeito, ele abre uma ordem: diz a máquina e o problema, e o número quem dá é o sistema. Às vezes ele escreve errado, e a gente corrige a ordem **inteira**. Quando o técnico termina, a ordem é **concluída**: só muda a situação, e tem de dizer **quem** consertou e **quando**. E tem ordem aberta por engano, que precisa sair da lista."

**Quatro regras do nosso combinado:**

1. Todo endereço começa com `/api`.
2. O endereço diz a **coisa**, no plural: `equipamentos`, `ordens`. O **método** diz a ação.
3. **Uma** só? O número vai no caminho. **Algumas**? O filtro vai depois do `?`.
4. O `status` da ordem é uma destas três palavras: `Aberta`, `EmAndamento` ou `Concluida`.

<div style="break-before: page"></div>

**1. Completem a tabela (25 min).** As duas primeiras são o modelo. Em **Entra**, digam também **onde**: caminho, filtro ou corpo.

| Para... | Método&nbsp;e&nbsp;endereço&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Entra:&nbsp;o&nbsp;quê&nbsp;e&nbsp;onde&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | A&nbsp;API&nbsp;faz&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Sai:&nbsp;certo&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Sai:&nbsp;errado&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|---|---|
| ver os equipamentos | `GET /api/equipamentos` | nada | lista todos | 200 e a lista | — |
| ver as ordens | `GET /api/ordens` | nada | lista todas | 200 e a lista | — |
| ver só as **abertas** | <br><br><br><br><br> | | | | — |
| ver **uma**, a 12 | <br><br><br><br><br> | | | | |
| **abrir** uma ordem | <br><br><br><br><br> | | | | |
| **corrigir** a 12 inteira | <br><br><br><br><br> | | | | |
| **concluir** a 12 | <br><br><br><br><br> | | | | |
| **apagar** a 15 | <br><br><br><br><br> | | | | |

- Não há nenhuma ordem aberta hoje. O que sai: um erro ou uma lista vazia? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

**2. Troquem com outra dupla (10 min).** Vocês conferem a deles. Falta alguma coisa? Escrevam **em que linha**.

Quem conferiu: ______________________________ e ______________________________

| Item | Na tabela da outra dupla... | Sim | Falta, na linha de... |
|---|---|---|---|
| T1 | todo endereço começa com `/api` e diz a coisa, no plural, sem verbo. | | |
| T2 | o método combina com a ação de cada linha. | | |
| T3 | **Entra** diz o quê e **onde**: caminho, filtro ou corpo. | | |
| T4 | **A API faz** começa com um verbo. A de concluir cita o técnico e a data. | | |
| T5 | **Sai** tem o código, também quando dá errado. | | |

**3. A tabela da turma (5 min).** O docente mostra a versão final. Corrijam a de vocês com **outra cor**. A partir de hoje, a turma inteira usa os mesmos endereços.

O que mudou na nossa: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT03 — O quadro do projeto

Dupla: ______________________________ e ______________________________

- **Contextualização:** a API tem muita coisa para fazer, e vocês são dois. Sem um plano, os dois mexem na mesma parte, e uma parte ninguém faz.
- **Objetivo:** pôr as tarefas em ordem, dizer quando cada uma está pronta e quem faz.
- **Tempo estimado:** 20 min (explicação 4, arrumar 9, calendário 4, conferência 3).
- **Recursos:** o `Kit_do_Quadro_AT03` (12 cartões e 3 títulos), tesoura e a tabela da AT02.
- **Conhecimentos envolvidos:** 2.2.1 Recursos; 2.2.2 Semântica da URL REST (PC p. 48), lidos na tabela de rotas. Quadro de tarefas não está na ementa: entra como meio para a autogestão.
- **Capacidades desenvolvidas:** BE-CS01 — Demonstrar autogestão (PC p. 49).
- **Requisitos:** a AT02. **Entregáveis:** o quadro arrumado e esta folha.
- **Critérios de avaliação:** formativa. Primeira observação do BE-SA4-CR08, autogestão.
- **Evidências esperadas:** os 12 cartões em ordem e um cartão com nome para cada pessoa.

1. Recortem os cartões e ponham os três títulos no alto da mesa.
2. Todos os cartões começam em **A FAZER**. O que vem primeiro fica em cima. Perguntem: *este cartão precisa de outro pronto?*
3. Três cartões estão sem o **Pronto quando**. Completem, com a tabela de rotas na mão. O teste é: *outra pessoa consegue conferir só olhando?*
4. O docente mostra o calendário. Escrevam a aula em cada cartão.
5. Peguem os **dois primeiros**: um nome em cada. Eles vão para **FAZENDO**.

**Anotem:**

- Um cartão que só pode vir **depois** de outro: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ depois de \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ porque \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- "Pronto quando a rota funcionar." O que está errado com essa frase? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- Se a gente atrasar um cartão, a gente vai: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

| Os cartões de hoje | Quem | Pronto quando... |
|---|---|---|
| 1. | <br> | |
| 2. | <br> | |

<div style="break-before: page"></div>

## AT04 — A primeira rota do campeonato

Nome: ______________________________________

- **Contextualização:** antes da API da oficina, um treino com o campeonato. Na Aula 17, as rotas ficaram no `Program.cs`. Num projeto grande, cada coisa tem a sua classe: o ***controller***.
- **Objetivo:** criar um projeto de API, entender o *controller* e fazer as rotas dos times.
- **Tempo estimado:** 45 min (criar 10, olhar e limpar 6, a classe e o *controller* 16, a sua rota 8, conferência 5).
- **Recursos:** Visual Studio 2026; a pasta `AT04_ParaCopiar`; navegador; Material Teórico, seções 5 a 9.
- **Conhecimentos envolvidos:** 7.4 Criação de projetos utilizando *framework* (PC p. 50); 1.4.2 Recursos e interfaces (PC p. 48); 2.2.1 Recursos; 2.2.2 Semântica da URL REST (PC p. 48).
- **Capacidades desenvolvidas:** BE-CT05 — Preparar o ambiente necessário ao desenvolvimento back-end para a plataforma web (PC p. 48); BE-CT12 — Desenvolver API (*web services*) para integração de dados entre plataformas (PC p. 48).
- **Requisitos:** a Aula 17. **Entregáveis:** o projeto `ApiDoCampeonato`, com duas rotas.
- **Critérios de avaliação:** formativa, sem nota. O palpite é escrito **antes** do teste.
- **Evidências esperadas:** `/api/times` e `/api/times/lider` respondem em JSON.

#### Parte A — Criar o projeto de API (10 min)

1. **Criar um projeto**. Pesquise `API Web do ASP.NET Core` e escolha o modelo com esse nome, em **C#**. Cuidado com o vizinho, que termina em *(native AOT)*: não é ele.
2. Nome `ApiDoCampeonato`, pasta `BE\Aula19` e a caixa "mesmo diretório" **marcada**.
3. Em **Informações adicionais**, confira as três caixas da figura e clique em **Criar**.

<img src="../img/vs_criar_opcoes.png" alt="A janela Informações adicionais, com três marcas: 1, Configurar para HTTPS, desmarcada; 2, Habilitar o suporte a OpenAPI, desmarcada; 3, Usar controles, marcada" width="400">

<div style="break-before: page"></div>

| | A caixa | Como fica | Por quê |
|---|---|---|---|
| 1 | Configurar para HTTPS | **desmarcada** | Como na Aula 17: tudo fica neste computador |
| 2 | Habilitar o suporte a OpenAPI | **desmarcada** | Ela pede um pacote. É assunto da Aula 25 |
| 3 | Usar controles | **marcada** | São os *controllers* de hoje. A tradução ficou assim |

#### Parte B — Olhar e limpar (6 min)

1. **Ctrl + F5**. Desta vez, só a janela preta abre. Ache a porta: `http://localhost:`\_\_\_\_\_\_\_\_\_\_
2. Abra o navegador e escreva o endereço, com a **sua** porta e `/weatherforecast`. Que assunto tem aí? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. É um exemplo que vem no modelo. Feche a janela preta. No Gerenciador de Soluções, apague `WeatherForecast.cs` e, dentro de `Controllers`, `WeatherForecastController.cs`.

#### Parte C — A classe e o controller (16 min)

1. Botão direito no **projeto**, **Adicionar**, **Nova Pasta**: `Modelos`. Copie para ela o arquivo `Time.cs`, da pasta `AT04_ParaCopiar`. Abra e leia: já viu uma classe assim?
2. Botão direito na pasta `Controllers`, **Adicionar**, **Classe**: `TimesController.cs`.
3. Apague tudo o que veio no arquivo e escreva, junto com o docente:

```csharp
using ApiDoCampeonato.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace ApiDoCampeonato.Controllers
{
    [ApiController]
    [Route("api/times")]
    public class TimesController : ControllerBase
    {
        // cole aqui a lista do arquivo Times.txt

        [HttpGet]
        public List<Time> Listar()
        {
            return times;
        }
    }
}
```

<div style="break-before: page"></div>

4. Copie a lista do arquivo `Times.txt` para o lugar do comentário. Troque os times, se quiser.
5. **Antes de testar:** em que endereço esta lista vai aparecer? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. Execute e teste no navegador. Apareceu? \_\_\_\_\_\_\_\_\_\_\_\_ Em que formato? \_\_\_\_\_\_\_\_\_\_\_\_\_\_
7. Ligue a linha ao que ela diz:

| A linha | O número | O que ela diz |
|---|---|---|
| `[Route("api/times")]` | | 1. Este método atende o `GET` |
| `[HttpGet]` | | 2. O endereço da classe inteira |
| `return times;` | | 3. O que volta no corpo |

#### Parte D — A sua rota: quem lidera? (8 min)

8. A tela quer mostrar **só o líder**, em `/api/times/lider`. Embaixo do método `Listar`, complete:

```csharp
[HttpGet("____________")]
public Time Lider()
{
    return times.____________________________(time => time.Pontos).First();
}
```

9. Feche a janela preta, execute e teste. Quem lidera? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Quantos pontos? \_\_\_\_\_\_\_\_
10. A API devolveu **uma lista** ou **um time só**? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Como você sabe, olhando o JSON? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Conversem

- O endereço `/api/times/lider` está escrito inteiro em algum lugar? Que duas linhas formam ele? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- Você não mexeu no `Program.cs`. Quem achou o seu *controller*? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- As partidas vão para o `TimesController`? \_\_\_\_\_\_\_\_\_\_\_\_ Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Guarde os pedidos.** Abra o arquivo `ApiDoCampeonato.http`. Troque `/weatherforecast/` por `/api/times`. Copie as duas linhas do pedido para baixo do `###` e faça o do líder. Assim, na próxima vez, está tudo escrito.

<div style="break-before: page"></div>

## AT05 — A API da oficina nasce

Dupla: ______________________________ e ______________________________

- **Contextualização:** agora é o projeto de verdade. Ele nasce hoje com **uma** rota, no GitHub da dupla, e cresce até a Aula 34.
- **Objetivo:** criar o projeto da dupla, fazer a primeira rota da tabela e pôr tudo no GitHub, com os papéis do projeto.
- **Tempo estimado:** 65 min (combinar 3, Parte A 22, Parte B 14, Parte C 12, Parte D 6, conferência 8).
- **Recursos:** o seu projeto da AT04; a pasta `AT05_ParaCopiar`; a tabela da AT02; o quadro da AT03; Guia do Git, seções 21 a 28 e 38.
- **Conhecimentos envolvidos:** 7.4 Criação de projetos utilizando *framework* (PC p. 50); 2.2.1 Recursos; 2.2.2 Semântica da URL REST (PC p. 48).
- **Capacidades desenvolvidas:** BE-CT05 — Preparar o ambiente necessário ao desenvolvimento back-end para a plataforma web (PC p. 48); BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48); BE-CT12 — Desenvolver API (*web services*) para integração de dados entre plataformas (PC p. 48); BE-CS01 — Demonstrar autogestão (PC p. 49).
- **Requisitos:** a AT02, a AT03 e a AT04. **Entregáveis:** o repositório `api-da-oficina`.
- **Critérios de avaliação:** formativa. Lista G1 a G6, na última parte. É a primeira peça do portfólio da SA4.
- **Evidências esperadas:** o **quadro do projeto**, a **tabela de rotas** e o **projeto no GitHub**, funcionando nos dois computadores.

**Combinem:** a Pessoa 1 é quem tem o projeto no computador hoje. Na Aula 20, vocês trocam.

Pessoa 1: ______________________________ Pessoa 2: ______________________________

<img src="../img/projeto_da_dupla.png" alt="O caminho do projeto. 1, a Pessoa 1 cria e faz push para o GitHub. 2, a Pessoa 2 faz clone e executa. 3, a Pessoa 2 faz push. 4, a Pessoa 1 faz pull. No fim, as duas pessoas têm o mesmo projeto" width="500">

<div style="break-before: page"></div>

#### Parte A — A primeira rota (22 min, um computador)

A Pessoa 1 digita. A Pessoa 2 **dita e confere**, com a tabela de rotas e o código da AT04 na mão.

1. Projeto novo, do mesmo modelo da AT04: nome **`ApiDaOficina`**, pasta `BE`, as mesmas caixas. Apaguem o exemplo da previsão do tempo.
2. Criem a pasta `Modelos`. A classe `Equipamento` é com vocês. Olhem a lista em `Equipamentos.txt`: quais são os quatro dados de cada máquina, e de que tipo?

| O dado | `Id` | `Nome` | \_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_ |
|---|---|---|---|---|
| O tipo | `int` | | | |

3. Na pasta `Controllers`, criem o `EquipamentosController`. O endereço é o da **tabela**.
4. Executem e testem. Voltaram quantas máquinas? \_\_\_\_\_\_\_\_ Se deu erro, leiam a mensagem e procurem na seção 10 do Material Teórico.

#### Parte B — Cada um com um cartão (14 min, dois computadores)

**Pessoa 1 — o projeto no GitHub**

1. Copie o `README.md` da pasta `AT05_ParaCopiar` para a pasta do projeto. Complete a porta e os nomes.
2. Abra o Terminal na pasta que tem o `.csproj` e guarde a primeira versão:

```text
git init
dotnet new gitignore
git add .
git status
git commit -m "Primeira rota: GET /api/equipamentos"
```

3. No `git status`, `bin` e `obj` **não** podem aparecer. Apareceram? \_\_\_\_\_\_\_\_\_\_\_\_
4. No GitHub, crie o repositório `api-da-oficina`, **privado** e vazio. Ligue e envie (Guia do Git, seção 22):

```text
git remote add origin https://github.com/SEU-USUARIO/api-da-oficina.git
git branch -M main
git push -u origin main
```

5. Convide a Pessoa 2 (Guia do Git, seção 26).

<div style="break-before: page"></div>

**Pessoa 2 — os papéis do projeto**

1. Copie `ROTAS.md` e `QUADRO.md` da pasta `AT05_ParaCopiar` para o seu computador. Abra no Visual Studio, em **Arquivo**, **Abrir**, **Arquivo**.
2. Em `ROTAS.md`, passe a tabela da turma: troque cada `______`. Não mexa nas barras `|`: elas são as linhas da tabela.
3. Em `QUADRO.md`, escreva quem cuida de cada cartão e complete os três "pronto quando". Os dois cartões de hoje vão para **Fazendo**: recorte a linha e cole embaixo do título.
4. Aceite o convite do repositório.

#### Parte C — O projeto no outro computador (12 min)

**Pessoa 2**, com a Pessoa 1 do lado, **sem** pôr a mão:

1. No Terminal, na sua pasta `BE`: `git clone https://github.com/SEU-USUARIO/api-da-oficina.git`, com o usuário da Pessoa 1.
2. Siga o `README`, passo a passo, e execute. Funcionou só com o que está escrito? \_\_\_\_\_\_\_\_\_\_\_\_ O que faltou no texto? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Copie `ROTAS.md` e `QUADRO.md` para dentro da pasta clonada. Envie:

```text
git add .
git commit -m "Tabela de rotas e quadro do projeto"
git push
```

**Pessoa 1**, no seu computador: `git pull`. Que arquivos novos chegaram? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

#### Parte D — Pronto? (6 min)

Um confere o cartão do **outro**. Aconteceu o "Pronto quando"? O cartão vai para **FEITO**, na mesa e no `QUADRO.md`. Quem mexeu no arquivo faz o *commit* e o *push*. O outro faz o *pull*.

| Item | No projeto da dupla... | Nós | Docente |
|---|---|---|---|
| G1 | `GET /api/equipamentos` volta 200 e a lista, em JSON. | | |
| G2 | o repositório é **privado**, não tem `bin` nem `obj`, e há *commit* das **duas** pessoas. | | |
| G3 | a API roda nos **dois** computadores. No segundo, veio do `git clone`. | | |
| G4 | `ROTAS.md` tem as oito rotas, iguais às da tabela da turma. | | |
| G5 | `QUADRO.md` tem quem faz e o "pronto quando" de cada cartão, e os de hoje estão no lugar certo. | | |
| G6 | o `README` diz como executar, com a porta certa. | | |

**Não deu tempo?** O cartão fica em FAZENDO, e isso é informação, não é erro. Escrevam o novo plano:

O que falta: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Quem faz: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Até quando: \_\_\_\_\_\_\_\_\_\_\_\_

**Endereço do repositório:** `github.com/`\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT06 — Complementar: as partidas

Nome: ______________________________________

- **Contextualização:** campeonato tem time e tem **partida**. São duas coisas. Quantos *controllers*?
- **Objetivo:** criar um segundo *controller* sozinho, do modelo à rota.
- **Tempo estimado:** 20 min.
- **Recursos:** o seu projeto da AT04; o Material Teórico, seção 8.
- **Conhecimentos envolvidos:** 7.4 Criação de projetos utilizando *framework* (PC p. 50); 2.2.1 Recursos; 2.2.2 Semântica da URL REST (PC p. 48).
- **Capacidades desenvolvidas:** BE-CT12 — Desenvolver API (*web services*) para integração de dados entre plataformas (PC p. 48).
- **Requisitos:** a AT04 completa. **Entregáveis:** o projeto com o `PartidasController`. **Critérios de avaliação:** sem nota.
- **Evidências esperadas:** as duas rotas respondendo.

1. Primeiro o combinado. Complete **antes** de programar:

| Para... | Método e endereço&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Sai&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|
| ver as partidas | <br> | |
| ver só os empates | <br> | |

2. Crie a classe `Partida`, em `Modelos`: número, time da casa, gols da casa, time visitante e gols do visitante.
3. Crie o `PartidasController`, com pelo menos três partidas. Uma delas é um **empate**.
4. Faça a rota de todas e a rota dos empates. Lembre da Aula 10: `Where` e `ToList`.
5. Teste as duas. As rotas dos times continuam funcionando? \_\_\_\_\_\_\_\_\_\_\_\_
6. O que você **não** precisou mudar para a API ter mais uma coisa? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Pense:** `/api/partidas/empates` ou `/api/partidas?resultado=empate`? Qual você escolheria se amanhã pedissem as vitórias da casa também? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT07 — Apoio: complete o controller

Nome: ______________________________________

- **Contextualização:** o mesmo `TimesController` da AT04, com as linhas já escritas. Em cada item, uma linha está certa e a outra tem um engano comum.
- **Objetivo, conhecimentos, capacidades e critérios:** os da AT04. **Tempo estimado:** 25 min, no lugar das Partes C e D.
- **Recursos:** o projeto `AT07_CompleteOController`; Visual Studio; navegador.
- **Requisitos:** as Partes A e B da AT04. **Entregáveis:** o projeto e esta folha. **Evidências esperadas:** as duas rotas respondendo.

Copie `AT07_CompleteOController` para `BE\Aula19` e abra o `.csproj`. A porta deste projeto é **5080**. Abra `Controllers\TimesController.cs`. Em cada item, **leia as duas linhas**, escolha e tire as duas barras (`//`) da certa.

> **Escolha a do item 1 antes de ligar.** Sem endereço, o *controller* não funciona, e o servidor nem liga.

| | O que a linha faz | Eu escolhi | Teste | O que apareceu&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|---|
| 1 | O endereço dos times | ( ) 1ª&nbsp;&nbsp; ( ) 2ª | `/api/times` | <br><br> |
| 2 | Atende o `GET` | ( ) 1ª&nbsp;&nbsp; ( ) 2ª | `/api/times` | <br><br> |
| 3 | O endereço do líder | ( ) 1ª&nbsp;&nbsp; ( ) 2ª | escolha também o 4 | <br><br> |
| 4 | Quem tem **mais** pontos | ( ) 1ª&nbsp;&nbsp; ( ) 2ª | `/api/times/lider` | <br><br> |

**Agora sem linha pronta.** Faça a rota `/api/times/lanterna`, que devolve quem tem **menos** pontos. Copie aqui as duas linhas que você escreveu:

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Completem:

- `[Route("api/times")]` é o endereço da \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ inteira. `[HttpGet("lider")]` acrescenta um pedaço para um \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ só.
- Os times ficam no `TimesController`. As partidas ficariam no \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- Antes de mudar o código, eu fecho a \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## Fechamento — Antes de sair

Nome: ______________________________________

**Individual, 5 min.** Pinte ou marque uma cor por linha: verde, *eu explico para alguém*; amarelo, *entendi, mas não explico*; vermelho, *preciso ver de novo*.

| Eu... | Verde | Amarelo | Vermelho |
|---|---|---|---|
| digo o que entra, o que a API faz e o que sai de uma rota | | | |
| crio um projeto de API e uma rota num *controller* | | | |
| digo que linhas formam o endereço | | | |
| ponho o projeto no GitHub e pego no outro computador | | | |

**Uma pergunta, sem consultar.** O supervisor agora quer ver **só os tornos**. Escreva o pedido:

Método: \_\_\_\_\_\_\_\_\_\_\_\_ Endereço: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**A minha organização** (é o começo do CR08):

- O meu cartão para a Aula 20 é \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- Para dar conta, antes da próxima aula eu vou \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- Se a minha dupla faltar, o projeto está \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Hoje eu travei e resolvi com:&nbsp;&nbsp;&nbsp; ( ) o material&nbsp;&nbsp;&nbsp; ( ) a mensagem de erro&nbsp;&nbsp;&nbsp; ( ) uma pessoa da turma&nbsp;&nbsp;&nbsp; ( ) o docente&nbsp;&nbsp;&nbsp; ( ) não travei

Uma dúvida que ficou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Na Aula 20:** as ordens entram na API. A dupla faz `GET /api/ordens`, o filtro das abertas e a busca pelo número, com o 404. Traga o caderno e a sua conta do GitHub. Quem foi a Pessoa 1 hoje vira a Pessoa 2.
