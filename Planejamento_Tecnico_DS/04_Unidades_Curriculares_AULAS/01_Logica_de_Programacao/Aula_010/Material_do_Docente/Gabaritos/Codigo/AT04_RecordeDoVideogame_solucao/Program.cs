// AT04 - O recorde do videogame (junto com o docente)
// O programa lê os pontos de 5 partidas e guarda o recorde: a maior pontuação.

Console.WriteLine("RANKING DA RODADA");

int recorde = 0;   // o menor valor possível: qualquer pontuação ganha dele

for (int partida = 1; partida <= 5; partida++)
{
    Console.Write($"Pontos na partida {partida}: ");
    int pontos = Convert.ToInt32(Console.ReadLine());

    if (pontos > recorde)
    {
        recorde = pontos;
        Console.WriteLine("Novo recorde!");
    }
}

Console.WriteLine($"Recorde da rodada: {recorde}");
