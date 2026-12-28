# Código-fonte da Aula 21 (BE-A021)

Hoje você **continua** os dois projetos da Aula 20: o seu campeonato e a API da oficina, que é da dupla. Quase tudo é digitado. Aqui está o que ajuda.

| Pasta | O que é | Onde é usada |
|---|---|---|
| `AT03_ApiDoCampeonato` | O projeto como ele ficou no fim da Aula 20: lista, busca e filtro. **Só para quem não tem o seu.** Atende em `http://localhost:5080` | AT03 |
| `AT05_Testes` | `TesteDaOutraDupla.http`: os sete primeiros pedidos do teste, prontos para enviar | AT05 |
| `AT07_CompleteOPost` | Um projeto com linhas para escolher. Atende em `http://localhost:5080` | AT07, por indicação do docente |
| `Exemplo_ApiDeJogos` | O exemplo inteiro do Material Teórico, seção 8. Atende em `http://localhost:5080/api/jogos` | Para ler e comparar |

- **A porta do seu projeto** é a mesma da Aula 20. Ela aparece na janela preta, em `Now listening on`.
- **No `TesteDaOutraDupla.http`, troque a porta da primeira linha** pela porta da API que você vai testar.
- **A janela preta é o servidor.** Feche antes de mudar o código. Dois projetos na mesma porta não ligam juntos.
- **Fechou a janela preta? A lista volta ao começo.** O que você criou estava na memória do programa.
- O `AT07_CompleteOPost` **só compila depois que você escolhe uma linha em cada um dos quatro itens**. Antes disso, os erros são esperados.
- Os pedidos prontos de cada projeto estão no arquivo que termina em `.http`.
- O servidor atende **só este computador** (`localhost`). Nada é publicado na internet nem na rede da escola.
- Empresa, máquinas, pessoas, times, jogos e ordens são **fictícios**.
- Compilado e executado com o .NET SDK 10.0.100 em 28/12/2026. Nenhum projeto precisa de pacote.
