// AT03 - Os gols jogo a jogo (prática guiada)
// O programa soma os gols, mas esquece quantos foram em cada jogo.

int total = 0;   // acumulador

for (int jogo = 1; jogo <= 4; jogo++)
{
    Console.Write($"Gols no jogo {jogo}: ");
    int gols = Convert.ToInt32(Console.ReadLine());

    total = total + gols;
}

Console.WriteLine($"Total de gols: {total}");
