// Exemplo resolvido: os tempos das voltas da corrida
// O vetor guarda todos os tempos. Depois, o programa mostra cada um e acha a melhor volta.

Console.Write("Quantas voltas? ");
int voltas = Convert.ToInt32(Console.ReadLine());

double[] tempos = new double[voltas];   // um lugar para cada volta

for (int i = 0; i < tempos.Length; i++)
{
    Console.Write($"Tempo da volta {i + 1}, em segundos: ");
    tempos[i] = Convert.ToDouble(Console.ReadLine());
}

double melhor = 999;    // qualquer tempo ganha dele
int melhorVolta = 1;    // até aparecer outra, a melhor é a primeira

Console.WriteLine();

for (int i = 0; i < tempos.Length; i++)
{
    if (tempos[i] <= 90)
    {
        Console.WriteLine($"Volta {i + 1}: {tempos[i]:F1} s - META");
    }
    else
    {
        Console.WriteLine($"Volta {i + 1}: {tempos[i]:F1} s");
    }

    if (tempos[i] < melhor)
    {
        melhor = tempos[i];
        melhorVolta = i + 1;
    }
}

Console.WriteLine($"Melhor volta: {melhorVolta}, com {melhor:F1} s");
