# Código-fonte da Aula 18 (BE-A018)

| Pasta | O que é | Onde é usada |
|---|---|---|
| `AT04_SalaDeEsportes` | A API pronta da sala de esportes da escola, em ASP.NET Core | AT04 (prova prática) e AT06 (complementar) |

**Como ligar:** copie a pasta para `BE\Aula18`, abra o arquivo `.csproj` no Visual Studio e aperte **Ctrl + F5**. A janela preta é o servidor: deixe aberta.

| O endereço | Para quem | O que faz |
|---|---|---|
| `http://localhost:5080` | Navegador | Pede o seu nome e o seu cartão. Depois, mostra a lista |
| `http://localhost:5080/comprovante` | Navegador | Mostra os pedidos que você fez |
| `http://localhost:5080/api/materiais` | Postman, Insomnia ou `Pedidos.http` | A API da prova |

- **O servidor anota cada pedido** à API: a hora, o método, o endereço, o corpo e o código. Com o nome preenchido, tudo vai para um arquivo `Comprovante_`, na pasta do projeto. Ele **não sai deste computador** sozinho.
- **O comprovante tem o seu nome.** Não mande esse arquivo para o GitHub.
- **Ligou de novo?** Os materiais voltam ao começo. O comprovante continua no mesmo arquivo, se o nome e o cartão forem os mesmos.
- **"Já existe um servidor ligado neste endereço":** feche a outra janela preta, talvez a de outra aula.
- `Pedidos.http` é para quem prefere fazer os pedidos dentro do Visual Studio. Ele vem só com o exemplo.
- O servidor atende **só este computador** (`localhost`). Nada é publicado na internet nem na rede da escola.
- A escola e os materiais são **fictícios**.
- Compilado e executado com o .NET SDK 10.0.100 em 27/12/2026.
