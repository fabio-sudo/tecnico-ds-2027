// AT04 - O ranking da rodada
// Os pontos das 5 partidas já estão no vetor. O programa mostra todos, mas não diz qual foi a melhor partida.

int[] pontos = { 1200, 900, 2500, 1800, 2100 };

for (int i = 0; i < pontos.Length; i++)
{
    Console.WriteLine($"Partida {i + 1}: {pontos[i]}");
}
