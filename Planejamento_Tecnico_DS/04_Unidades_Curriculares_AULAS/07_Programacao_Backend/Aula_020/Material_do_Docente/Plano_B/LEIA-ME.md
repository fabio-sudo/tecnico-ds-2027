
# Plano B — Aula 20 (BE-A020)

> **Uso exclusivo do docente.** Testado em 28/12/2026 com o .NET SDK 10.0.100 e o Git deste computador. Tente primeiro o caminho de sempre.

## 1. O Postman não abre, ou pede conta

Ninguém precisa criar conta. Há três saídas, da mais simples para a mais trabalhosa:

| Saída | Como | O que se perde |
|---|---|---|
| **O navegador** | Escrever o endereço inteiro. Todos os pedidos de hoje são `GET` | O código não aparece na página. **F12**, aba **Rede**, e atualizar: o código está na coluna **Status** (Aula 13) |
| **O arquivo `.http`** | No Visual Studio, com a API ligada, clicar em **Enviar solicitação** em cima do pedido | Nada: mostra o código e o corpo. **Não testamos este botão**: ensaie antes |
| **O Terminal** | `curl -i` e o endereço entre aspas | A resposta vem numa linha só |

```text
curl -i "http://localhost:5080/api/ordens/99"
```

A primeira linha da resposta tem o código: `HTTP/1.1 404 Not Found`. As aspas são obrigatórias quando há `?` ou `&`.

> No Windows PowerShell, `curl` sozinho é outro comando. Escreva `curl.exe`.

## 2. A dupla não tem o projeto da Aula 19

| Pasta | O que é | Quando usar |
|---|---|---|
| `ApiDaOficina_da_Aula19` | O projeto como ele devia estar no começo de hoje: equipamentos, rotas, quadro e README | A dupla não terminou, ou perdeu a pasta |
| `ApiDaOficina_depois_da_Parte_A` | O mesmo, com `GET /api/ordens` e `GET /api/ordens/12` | A dupla passou dos 35 minutos na Parte A da AT04 |

**A dupla tem o repositório, e só o código está incompleto?** Copie os arquivos que faltam **por cima**, sem apagar a pasta `.git`, e faça o *commit* com a verdade: `git commit -m "Codigo de partida da Aula 20, do docente"`.

**A dupla não tem repositório nenhum?** Copie a pasta para `C:\BE`, com o nome `ApiDaOficina`, e siga a Parte B da AT05 da Aula 19, do `git init` ao `push`. São 10 minutos.

A porta dos dois projetos é a **5080**. Quem já tem o projeto continua com a porta de sempre.

## 3. Sem internet, ou sem GitHub

A saída é a mesma da Aula 19: uma **pasta no lugar da nuvem** (`../../../Aula_019/Material_do_Docente/Plano_B/LEIA-ME.md`, seção 3). O `pull` e o `push` funcionam igual.

**Sem tempo para isso?** A dupla faz as Partes A e B no **mesmo** computador, trocando de lugar, com um *commit* de cada pessoa. O `push` fica para quando a internet voltar: os *commits* sobem todos juntos. A Parte C vira uma lista: primeiro os pedidos, depois os papéis.

## 4. Só uma pessoa da dupla veio

- Quem veio usa a sua cópia. Se a última versão está no computador de quem faltou, e não no GitHub, use a pasta `ApiDaOficina_da_Aula19`.
- Junte duas pessoas sem dupla **só por hoje**. Cada uma trabalha no próprio projeto, e uma confere a outra.
- Escreva no `Acompanhamento_SA4`, folha 3, o que a pessoa que faltou vai fazer.

## 5. Se o tempo apertar

Corte nesta ordem:

1. a AT05 passa a ter só os pedidos 3, 5 e 7;
2. a Parte C da AT04 fica só com o `.http`; os papéis viram o primeiro cartão da Aula 21;
3. a Parte D da AT03 (os pedidos do campeonato) vira tarefa.

**Não corte** o teste do 99, nem na AT03, nem na AT04: é o centro da aula. **Não corte** o fechamento.
