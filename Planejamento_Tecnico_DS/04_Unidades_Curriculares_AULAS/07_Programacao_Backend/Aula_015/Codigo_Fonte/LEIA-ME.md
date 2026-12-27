# Código-fonte da Aula 15 (BE-A015)

O portal do campeonato, **pronto**, em C\# com o .NET 10. É a API da Aula 14 com páginas, arquivos e uma área só da arbitragem. Abra o `.csproj` no Visual Studio (Guia do Visual Studio, seção 10) e execute com **Ctrl + F5**.

| Pasta | O que é | Endereço | Onde é usada |
|---|---|---|---|
| `AT03_PortalDoCampeonato` | As fichas, o ao vivo e os arquivos do Campeonato do Bairro | `http://localhost:5080` | Demonstrações, AT03, AT04, AT05, AT07 e AT08 |

- **A janela preta é o servidor.** Ela mostra cada pedido, o código da resposta e o que o servidor fez. Fechar a janela desliga o portal.
- **As fichas ficam na memória.** Ao ligar de novo, tudo volta ao começo.
- **Há um erro de propósito** na média de gols: ele provoca o 500 da AT03, e a AT07 é o conserto. Os outros códigos de erro são respostas certas do portal.
- **O crachá da arbitragem é de mentira.** Ele está escrito no código só para a aula. Num sistema de verdade, segredo não fica no código nem no Git.
- **"Já existe um servidor ligado neste endereço"?** O site da Aula 13 e a API da Aula 14 usam a mesma porta. Feche a outra janela preta e execute de novo.
- O portal atende **só este computador** (`localhost`). Nada é publicado na internet nem na rede da escola.
- O código do projeto é assunto da Aula 17 em diante. Ninguém precisa entender hoje.
- Pessoas, times, dados, imagens e vídeo são **fictícios** e foram feitos para esta aula.
- Compilado e executado com o .NET SDK 10.0.100 em 27/12/2026. Os pedidos também foram enviados pelo Insomnia 13.5.0, sem conta.
