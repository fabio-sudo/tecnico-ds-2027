# Código-fonte da Aula 12 (BE-A012)

Projetos de console em C\# com o .NET 10. Abra o arquivo `.csproj` no Visual Studio (Guia do Visual Studio, seção 10) e execute com **Ctrl + F5**.

| Pasta | O que é | Onde é usado |
|---|---|---|
| `Exemplo_ChegouONinja` | O time da Aula 9, já com o ninja | Depois da AT01, para consultar na prova |
| `AT05_Modelo_README` | O modelo do `README.md` da oficina, com lacunas | AT05 |
| `AT06_PainelDaOficina` | Ponto de partida da AT06: lê o `ordens.json` da oficina, com 11 ordens | AT06 |

- **Para o docente:** o `Exemplo_ChegouONinja` traz a resposta da AT01, e o `AT06_PainelDaOficina` traz a ordem 111 do cartão X. Entregue o primeiro **depois** do jogo e o segundo **depois** da prova.
- **Execute pelo Visual Studio.** Os programas que leem um `.json` procuram o arquivo três pastas acima de `bin\Debug\net10.0`. Com `dotnet run`, no Terminal, a conta começa em outro lugar, e aparece `FileNotFoundException`.
- A AT02 continua o repositório da **dupla**, com o projeto `SA1_CadastroDaOficina` como ficou na Aula 11.
- O arquivo de peças do diagrama está em `../Atividades/drawio/AT02_Pecas_v5.drawio`.
- Empresa, pessoas, equipamentos, ordens e personagens são **fictícios**.
- Os projetos foram compilados e executados com o .NET SDK 10.0.100 em 26/12/2026.
