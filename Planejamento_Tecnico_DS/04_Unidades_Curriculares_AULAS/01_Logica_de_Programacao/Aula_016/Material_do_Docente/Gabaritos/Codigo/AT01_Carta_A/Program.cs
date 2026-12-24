// Média de pontos no basquete

const int MetaDePontos = 15;
const double Partidas = 3;

int[,] pontos = { { 12, 18, 21 }, { 9, 14, 10 }, { 20, 15, 19 } };

Console.WriteLine("MÉDIA DE PONTOS NO BASQUETE");

double mediaDeAna = (pontos[0, 0] + pontos[0, 1] + pontos[0, 2]) / Partidas;

if (mediaDeAna >= MetaDePontos)
{
    Console.WriteLine($"Ana: média {mediaDeAna:F1} - na meta");
}
else
{
    Console.WriteLine($"Ana: média {mediaDeAna:F1} - abaixo da meta");
}

double mediaDeBia = (pontos[1, 0] + pontos[1, 1] + pontos[1, 2]) / Partidas;

if (mediaDeBia >= MetaDePontos)
{
    Console.WriteLine($"Bia: média {mediaDeBia:F1} - na meta");
}
else
{
    Console.WriteLine($"Bia: média {mediaDeBia:F1} - abaixo da meta");
}

double mediaDeLeo = (pontos[2, 0] + pontos[2, 1] + pontos[2, 2]) / Partidas;

if (mediaDeLeo >= MetaDePontos)
{
    Console.WriteLine($"Leo: média {mediaDeLeo:F1} - na meta");
}
else
{
    Console.WriteLine($"Leo: média {mediaDeLeo:F1} - abaixo da meta");
}
