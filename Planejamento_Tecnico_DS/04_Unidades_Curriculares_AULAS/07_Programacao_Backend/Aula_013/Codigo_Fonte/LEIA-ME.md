# Código-fonte da Aula 13 (BE-A013)

Dois servidores **prontos**, em C\# com o .NET 10. Hoje a turma executa e observa. Abra o `.csproj` no Visual Studio (Guia do Visual Studio, seção 10) e execute com **Ctrl + F5**.

| Pasta | O que é | Endereço | Onde é usado |
|---|---|---|---|
| `AT04_SiteDoCampeonato` | O placar do Campeonato do Bairro | `http://localhost:5080` | Demonstração, AT04, AT07 e AT08 |
| `AT05_OficinaNaWeb` | As ordens da oficina numa página | `http://localhost:5090` | AT05 |

- **A janela preta é o servidor.** Ela mostra cada pedido, com a hora e o código da resposta. Fechar a janela desliga o servidor.
- **Os dados** estão em `jogos.json` e `ordens.json`, na pasta do projeto. O servidor lê o arquivo a cada pedido: mude, salve e aperte F5.
- Na AT05, a dupla pode copiar o próprio `ordens.json` (Aula 12) por cima do que veio.
- **"Este servidor já está ligado em outra janela"?** Feche a outra janela preta e execute de novo.
- Os dois podem ficar ligados ao mesmo tempo: cada um tem a sua porta.
- Os servidores atendem **só este computador** (`localhost`). Nada é publicado na internet nem na rede da escola.
- O que está em `Program.cs` é assunto da Aula 17. Ninguém precisa entender o código hoje.
- Empresa, pessoas, times e dados são **fictícios**.
- Compilados e executados com o .NET SDK 10.0.100 em 26/12/2026.
