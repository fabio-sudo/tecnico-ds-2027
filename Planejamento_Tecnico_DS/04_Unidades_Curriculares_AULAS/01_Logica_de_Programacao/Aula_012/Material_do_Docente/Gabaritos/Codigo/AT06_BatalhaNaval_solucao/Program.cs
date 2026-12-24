// AT06 - Batalha naval no computador (complementar)
// linha: 0 a 3; coluna: 0 a 4. No mapa, 1 é navio e 0 é água.

int[,] mapa =
{
    { 0, 1, 0, 0, 0 },
    { 0, 0, 0, 1, 0 },
    { 1, 0, 0, 0, 1 },
    { 0, 0, 1, 0, 1 }
};
int acertos = 0;

for (int tiro = 1; tiro <= 5; tiro++)
{
    int linha = -1;    // ainda não escolheu
    int coluna = -1;   // ainda não escolheu

    while (linha < 0 || linha > 3)
    {
        Console.Write($"Tiro {tiro}, linha de 0 a 3: ");
        linha = Convert.ToInt32(Console.ReadLine());
    }

    while (coluna < 0 || coluna > 4)
    {
        Console.Write($"Tiro {tiro}, coluna de 0 a 4: ");
        coluna = Convert.ToInt32(Console.ReadLine());
    }

    if (mapa[linha, coluna] == 1)
    {
        Console.WriteLine("Acertou!");
        acertos = acertos + 1;
        mapa[linha, coluna] = 0;   // o navio afundou
    }
    else
    {
        Console.WriteLine("Água.");
    }
}

Console.WriteLine($"Acertos: {acertos} em 5 tiros");
