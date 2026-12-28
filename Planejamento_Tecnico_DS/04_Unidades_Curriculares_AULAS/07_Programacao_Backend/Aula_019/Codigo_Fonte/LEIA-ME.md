# Código-fonte da Aula 19 (BE-A019)

Hoje nascem **dois projetos seus**: o treino, com o campeonato, e a API da oficina, que é da dupla. Aqui estão só as partes que não vale a pena digitar.

| Pasta | O que é | Onde é usada |
|---|---|---|
| `AT04_ParaCopiar` | A classe `Time.cs` e a lista dos times, em `Times.txt` | AT04 |
| `AT05_ParaCopiar` | A lista das máquinas, em `Equipamentos.txt`, e os três papéis do projeto para completar: `README.md`, `ROTAS.md` e `QUADRO.md` | AT05 |
| `AT07_CompleteOController` | Um projeto com linhas para escolher. Atende em `http://localhost:5080` | AT07, por indicação do docente |
| `Exemplo_ApiDeJogos` | O exemplo inteiro do Material Teórico, seção 8. Atende em `http://localhost:5080/api/jogos` | Para ler e comparar |

- **O navegador não abre sozinho** nestes projetos. Ligue com **Ctrl + F5** e escreva o endereço.
- **A janela preta é o servidor.** Feche antes de mudar o código.
- **A porta do seu projeto é sorteada** quando ele é criado. Ela aparece na janela preta, em `Now listening on`. Quem clona o seu projeto recebe a mesma porta.
- O `AT07_CompleteOController` compila, mas **só liga depois que você escolhe a linha do item 1**. Sem endereço, o servidor para com um erro: está certo.
- O servidor atende **só este computador** (`localhost`). Nada é publicado na internet nem na rede da escola.
- Empresa, máquinas, times, jogos e placares são **fictícios**.
- Compilado e executado com o .NET SDK 10.0.100 em 28/12/2026. Nenhum projeto precisa de pacote.
