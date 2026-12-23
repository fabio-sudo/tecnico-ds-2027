// Exemplo resolvido: os gols do craque em 4 jogos (contador e acumulador)
// O contador soma 1. O acumulador soma o valor.

int jogosComGol = 0;   // contador
int total = 0;         // acumulador

for (int jogo = 1; jogo <= 4; jogo++)
{
    Console.Write($"Gols no jogo {jogo}: ");
    int gols = Convert.ToInt32(Console.ReadLine());

    if (gols > 0)
    {
        jogosComGol = jogosComGol + 1;
    }

    total = total + gols;
}

Console.WriteLine($"Jogos com gol: {jogosComGol}");
Console.WriteLine($"Total de gols: {total}");
