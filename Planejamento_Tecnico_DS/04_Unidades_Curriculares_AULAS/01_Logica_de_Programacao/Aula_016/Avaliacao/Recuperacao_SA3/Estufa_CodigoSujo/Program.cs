// Monitor da Estufa, versão antiga: funciona, mas ninguém entende

int n = 0;
while (n < 1 || n > 6)
{
    Console.Write("Quantas leituras, de 1 a 6? ");
    if (!int.TryParse(Console.ReadLine(), out n))
    {
        n = 0;
    }
}

double[] v = new double[n];
double x = 0;
int y = 0;
for (int i = 0; i < n; i++)
{
    double t = -1;
    while (t < 0 || t > 120)
    {
        Console.Write($"Temperatura {i + 1}, de 0 a 120 °C: ");
        if (!double.TryParse(Console.ReadLine(), out t))
        {
            t = -1;
        }
    }
    v[i] = t;
    x = x + t;
    if (t < 60)
    {
        y = y + 1;
    }
}

Console.WriteLine("RESUMO DA ESTUFA");
Console.WriteLine($"Média: {x / n:F1} °C");
if (x / n < 60)
{
    Console.WriteLine("A estufa está fria.");
}
Console.WriteLine($"Leituras frias: {y}");
