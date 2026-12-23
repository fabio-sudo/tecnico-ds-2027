// AT04 - O recorde do videogame (junto com o docente)
// O programa lê os pontos de 5 partidas, mas não guarda o recorde.

Console.WriteLine("RANKING DA RODADA");

for (int partida = 1; partida <= 5; partida++)
{
    Console.Write($"Pontos na partida {partida}: ");
    int pontos = Convert.ToInt32(Console.ReadLine());
}
