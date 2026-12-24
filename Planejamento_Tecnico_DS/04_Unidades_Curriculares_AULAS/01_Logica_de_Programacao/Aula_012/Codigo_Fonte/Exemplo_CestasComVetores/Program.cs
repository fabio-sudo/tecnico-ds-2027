// Exemplo resolvido: as cestas de três jogadoras, um vetor para cada uma
// Três vetores, três laços iguais. E se fossem 10 jogadoras?

int[] ana = { 4, 9, 2, 7 };
int[] bia = { 6, 3, 8, 5 };
int[] lia = { 1, 10, 0, 12 };

for (int jogo = 0; jogo < 4; jogo++)
{
    Console.Write($"{ana[jogo],4}");
}

Console.WriteLine();

for (int jogo = 0; jogo < 4; jogo++)
{
    Console.Write($"{bia[jogo],4}");
}

Console.WriteLine();

for (int jogo = 0; jogo < 4; jogo++)
{
    Console.Write($"{lia[jogo],4}");
}

Console.WriteLine();
