// AT04 - Os tempos da corrida, com uma largada queimada (prática guiada)

using System.Globalization;

string[] linhas = File.ReadAllLines("tempos.csv");
double soma = 0;   // acumulador
int validos = 0;   // contador: só os tempos que valem

for (int i = 1; i < linhas.Length; i++)
{
    string[] campos = linhas[i].Split(';');

    if (double.TryParse(campos[1], CultureInfo.InvariantCulture, out double segundos))
    {
        Console.WriteLine($"{campos[0]}: {segundos:F1} s");
        soma = soma + segundos;
        validos = validos + 1;
    }
    else
    {
        Console.WriteLine($"Linha {i + 1} ignorada: {linhas[i]}");
    }
}

double media = soma / validos;
Console.WriteLine($"Média: {media:F1} s");
