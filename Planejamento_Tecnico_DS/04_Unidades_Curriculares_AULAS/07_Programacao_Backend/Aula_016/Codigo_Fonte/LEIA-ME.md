# Código-fonte da Aula 16 (BE-A016)

A API do campeonato, **pronta**, em C\# com o .NET 10. O mesmo cadastro tem **duas portas**: a API antiga, com endereços mal desenhados, e a nova, no estilo REST. Abra o `.csproj` no Visual Studio (Guia do Visual Studio, seção 10) e execute com **Ctrl + F5**.

| Pasta | O que é | Endereço | Onde é usada |
|---|---|---|---|
| `AT03_DuasPortas` | Os times e os jogadores do Campeonato do Bairro, em JSON e em XML | `http://localhost:5080` | Demonstrações e AT03 a AT08 |
| `AT03_DuasPortas/Fichas` | Quatro fichas em XML, cada uma com um erro **de propósito**, e a carta SOAP | | AT05 e AT07 |

- **A janela preta é o servidor.** Ela mostra cada pedido, o código da resposta e o que o servidor fez. Fechar a janela desliga a API.
- **As fichas ficam na memória.** Ao ligar de novo, tudo volta ao começo. Apagou a ficha 4 pela porta antiga? É só ligar de novo.
- **A API antiga tem defeitos de propósito:** ações escritas no endereço, `GET` que apaga e erro com código 200. Não copie.
- **"Já existe um servidor ligado neste endereço"?** Os programas das Aulas 13, 14 e 15 usam a mesma porta. Feche a outra janela preta e execute de novo.
- A API atende **só este computador** (`localhost`). Nada é publicado na internet nem na rede da escola.
- O código do projeto é assunto da Aula 17 em diante. Ninguém precisa entender hoje.
- Pessoas, times e dados são **fictícios**.
- Compilado e executado com o .NET SDK 10.0.100 em 27/12/2026. Os pedidos também foram enviados pelo Insomnia 13.5.0, sem conta.
