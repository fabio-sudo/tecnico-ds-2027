// AT04 - Os tempos da corrida, com uma largada queimada (prática guiada)

using System.Globalization;

string[] linhas = File.ReadAllLines("tempos.csv");
double soma = 0;   // acumulador

for (int i = 1; i < linhas.Length; i++)
{
    string[] campos = linhas[i].Split(';');
    double segundos = Convert.ToDouble(campos[1], CultureInfo.InvariantCulture);
    Console.WriteLine($"{campos[0]}: {segundos:F1} s");
    soma = soma + segundos;
}

double media = soma / (linhas.Length - 1);
Console.WriteLine($"Média: {media:F1} s");
