
# Plano B — Aula 21 (BE-A021)

> **Uso exclusivo do docente.** Testado em 28/12/2026 com o .NET SDK 10.0.100 e o Git deste computador. Tente primeiro o caminho de sempre.

## 1. O Postman não abre, ou pede conta

Ninguém precisa criar conta. Hoje **o navegador não resolve sozinho**: o endereço da barra só faz `GET`. As saídas:

| Saída | Como | O que se perde |
|---|---|---|
| **O arquivo `.http`** | No Visual Studio, com a API ligada, escrever o pedido como na Parte D da AT03 e clicar em **Enviar solicitação** em cima dele | Nada: mostra o código, as etiquetas e o corpo. **Não testamos este botão**: ensaie antes |
| **O Terminal** | `curl.exe` com o corpo num arquivo | A resposta vem numa linha só |

Para o Terminal, a turma escreve o corpo no Bloco de Notas e salva como `nina.json`, na pasta do projeto. Depois:

```text
curl.exe -i -H "Content-Type: application/json" -d "@nina.json" http://localhost:5080/api/jogadores
```

A primeira linha da resposta tem o código: `HTTP/1.1 201 Created`. As aspas em volta de `@nina.json` são obrigatórias no PowerShell. Para um corpo errado, faça outro arquivo.

## 2. A dupla não tem as rotas da Aula 20

| Pasta | O que é | Quando usar |
|---|---|---|
| `ApiDaOficina_da_Aula20` | O projeto como ele devia estar no começo de hoje: equipamentos, as três rotas de ordens, os pedidos e os papéis | A dupla não terminou, ou perdeu a pasta |
| `ApiDaOficina_depois_da_Parte_A` | O mesmo, com `NovaOrdem.cs` e o `POST` que aceita tudo | A dupla passou dos 30 minutos na Parte A da AT04 |

**A dupla tem o repositório, e só o código está incompleto?** Copie os arquivos que faltam **por cima**, sem apagar a pasta `.git`, e faça o *commit* com a verdade: `git commit -m "Codigo de partida da Aula 21, do docente"`.

**A dupla não tem repositório nenhum?** Copie a pasta para `C:\BE`, com o nome `ApiDaOficina`, e siga a Parte B da AT05 da Aula 19, do `git init` ao `push`. São 10 minutos.

A porta dos dois projetos é a **5080**. Quem já tem o projeto continua com a porta de sempre.

## 3. Sem internet, ou sem GitHub

A saída é a mesma da Aula 19: uma **pasta no lugar da nuvem** (`../../../Aula_019/Material_do_Docente/Plano_B/LEIA-ME.md`, seção 3). O `pull` e o `push` funcionam igual.

**Sem tempo para isso?** A dupla faz as Partes A e B no **mesmo** computador, trocando de lugar, com um *commit* de cada pessoa. O `push` fica para quando a internet voltar: os *commits* sobem todos juntos. A Parte C vira uma lista: primeiro os pedidos, depois os papéis.

## 4. Só uma pessoa da dupla veio

- Quem veio usa a sua cópia. Se a última versão está no computador de quem faltou, e não no GitHub, use a pasta `ApiDaOficina_da_Aula20`.
- Junte duas pessoas sem dupla **só por hoje**. Cada uma trabalha no próprio projeto, e uma confere a outra.
- Escreva no `Acompanhamento_SA4`, folha 3, o que a pessoa que faltou vai fazer.

## 5. Se o tempo apertar

Corte nesta ordem:

1. a AT05 passa a ter só os pedidos 1, 3, 5, 7 e 8;
2. a Parte C da AT04 fica só com o `.http`; os papéis viram o primeiro cartão da Aula 22;
3. a Parte D da AT03 (os pedidos do campeonato) vira tarefa;
4. na AT02, a rodada 1 é feita por um grupo só, na frente da turma.

**Não corte** o momento em que a lista esquece a Nina (AT03, Parte B): é ele que explica o `static`. **Não corte** o teste do dado que falta, nem na AT03, nem na AT04. **Não corte** o fechamento.
