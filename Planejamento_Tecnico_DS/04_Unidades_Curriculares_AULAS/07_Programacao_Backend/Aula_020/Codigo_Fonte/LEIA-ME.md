# Código-fonte da Aula 20 (BE-A020)

Hoje você **continua** os dois projetos da Aula 19: o seu campeonato e a API da oficina, que é da dupla. Aqui estão só as partes que não vale a pena digitar.

| Pasta | O que é | Onde é usada |
|---|---|---|
| `AT03_ParaCopiar` | A classe `Jogador.cs` e a lista dos jogadores, em `Jogadores.txt`. São os mesmos da Aula 14 | AT03 |
| `AT03_ApiDoCampeonato` | O projeto como ele ficou no fim da Aula 19. **Só para quem não tem o seu.** Atende em `http://localhost:5080` | AT03 |
| `AT04_ParaCopiar` | `OrdemDeServico.cs`, `StatusDaOrdem.cs` e a lista das ordens, em `Ordens.txt` | AT04 |
| `AT07_CompleteOController` | Um projeto com linhas para escolher. Atende em `http://localhost:5080` | AT07, por indicação do docente |
| `Exemplo_ApiDeJogos` | O exemplo inteiro do Material Teórico, seção 8. Atende em `http://localhost:5080/api/jogos` | Para ler e comparar |

- **A porta do seu projeto** é a mesma da Aula 19. Ela aparece na janela preta, em `Now listening on`.
- **A janela preta é o servidor.** Feche antes de mudar o código. Dois projetos na mesma porta não ligam juntos.
- O `AT07_CompleteOController` **só compila depois que você escolhe uma linha em cada um dos quatro itens**. Antes disso, os erros são esperados.
- Os pedidos prontos de cada projeto estão no arquivo que termina em `.http`.
- O servidor atende **só este computador** (`localhost`). Nada é publicado na internet nem na rede da escola.
- Empresa, máquinas, pessoas, times, jogos e ordens são **fictícios**.
- Compilado e executado com o .NET SDK 10.0.100 em 28/12/2026. Nenhum projeto precisa de pacote.
