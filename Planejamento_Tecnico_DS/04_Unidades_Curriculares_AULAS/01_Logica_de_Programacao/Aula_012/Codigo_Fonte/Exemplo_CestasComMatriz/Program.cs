// Exemplo resolvido: as cestas de três jogadoras, com uma matriz
// linha: jogadora (3); coluna: jogo (4)

int[,] cestas =
{
    { 4, 9, 2, 7 },
    { 6, 3, 8, 5 },
    { 1, 10, 0, 12 }
};

for (int linha = 0; linha < 3; linha++)
{
    for (int coluna = 0; coluna < 4; coluna++)
    {
        Console.Write($"{cestas[linha, coluna],4}");
    }

    Console.WriteLine();
}
