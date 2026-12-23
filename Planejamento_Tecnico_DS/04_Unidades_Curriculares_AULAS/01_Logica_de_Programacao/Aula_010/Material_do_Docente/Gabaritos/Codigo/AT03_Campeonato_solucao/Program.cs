// AT03 - O campeonato (prática guiada)
// Futsal da escola (fictício): 4 jogos. Conta as vitórias, soma os gols e calcula a média.

Console.WriteLine("CAMPEONATO DE FUTSAL DA ESCOLA");

int vitorias = 0;   // contador
int total = 0;      // acumulador: os gols do nosso time

for (int jogo = 1; jogo <= 4; jogo++)
{
    Console.WriteLine($"--- Jogo {jogo} ---");
    Console.Write("Nossos gols: ");
    int nossos = Convert.ToInt32(Console.ReadLine());
    Console.Write("Gols deles: ");
    int deles = Convert.ToInt32(Console.ReadLine());

    if (nossos > deles)
    {
        Console.WriteLine("Vitória!");
        vitorias = vitorias + 1;
    }

    total = total + nossos;
}

double media = total / 4.0;

Console.WriteLine();
Console.WriteLine($"Vitórias: {vitorias}");
Console.WriteLine($"Gols do nosso time: {total}");
Console.WriteLine($"Média de gols por jogo: {media:F1}");
