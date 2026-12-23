// Demonstração do docente (E2): de três vetores para uma matriz
// Ponto de partida: um vetor e um laço para cada jogadora. A matriz é escrita ao vivo, no lugar dos três.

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
