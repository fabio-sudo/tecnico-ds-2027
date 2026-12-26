using Exemplo_SumulaDoJogo.Jogos;

// Exemplo: a classe Gol mora dentro da classe Partida

Partida jogo = new Partida("Azul x Verde");
jogo.MarcarGol("Bia", 8);
jogo.MarcarGol("Iara", 15);
jogo.MarcarGol("Bia", 31);

jogo.MostrarSumula();
