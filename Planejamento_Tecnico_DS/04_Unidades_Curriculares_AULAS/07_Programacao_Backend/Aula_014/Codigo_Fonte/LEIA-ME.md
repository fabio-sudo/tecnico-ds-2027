# Código-fonte da Aula 14 (BE-A014)

Uma API **pronta**, em C\# com o .NET 10. Hoje a turma liga e conversa com ela. Abra o `.csproj` no Visual Studio (Guia do Visual Studio, seção 10) e execute com **Ctrl + F5**.

| Pasta | O que é | Endereço | Onde é usada |
|---|---|---|---|
| `AT03_ApiDoCampeonato` | As fichas dos jogadores do Campeonato do Bairro | `http://localhost:5080/api/jogadores` | Demonstrações, AT03, AT04, AT05, AT07 e AT08 |

- **A janela preta é a API.** Ela mostra cada pedido, o código da resposta e o que o servidor fez. Fechar a janela desliga a API.
- **`http://localhost:5080`**, no navegador, mostra a artilharia. Aperte F5 depois de cada pedido para ver o efeito.
- **As fichas ficam na memória.** Ao ligar de novo, tudo volta ao começo. O `jogadores.json` nunca é alterado.
- **`Pedidos.http`** é o arquivo da AT05: dois pedidos prontos e quatro para escrever. No Visual Studio, *Enviar solicitação* fica em cima de cada pedido.
- **"Já existe um servidor ligado neste endereço"?** O site da Aula 13 usa a mesma porta. Feche a outra janela preta e execute de novo.
- A API atende **só este computador** (`localhost`). Nada é publicado na internet nem na rede da escola.
- O código do projeto é assunto da Aula 17 em diante. Ninguém precisa entender hoje.
- Pessoas, times e dados são **fictícios**.
- Compilada e executada com o .NET SDK 10.0.100 em 27/12/2026. Os pedidos também foram enviados pelo Postman 12.42.3, sem conta.
