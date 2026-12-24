int[,] p = { { 12, 18, 21 }, { 9, 14, 10 }, { 20, 15, 19 } };
Console.WriteLine("MÉDIA DE PONTOS NO BASQUETE");

double a = (p[0, 0] + p[0, 1] + p[0, 2]) / 3.0;

if (a >= 15)
{
    Console.WriteLine($"Ana: média {a:F1} - na meta");
}
else
{
    Console.WriteLine($"Ana: média {a:F1} - abaixo da meta");
}

double a2 = (p[1, 0] + p[1, 1] + p[1, 2]) / 3.0;

if (a2 >= 15)
{
    Console.WriteLine($"Bia: média {a2:F1} - na meta");
}
else
{
    Console.WriteLine($"Bia: média {a2:F1} - abaixo da meta");
}

double aux = (p[2, 0] + p[2, 1] + p[2, 2]) / 3.0;

if (aux >= 15)
{
    Console.WriteLine($"Leo: média {aux:F1} - na meta");
}
else
{
    Console.WriteLine($"Leo: média {aux:F1} - abaixo da meta");
}
