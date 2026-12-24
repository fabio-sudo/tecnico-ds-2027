// Exemplo resolvido: o número com ponto
// O relógio grava os quilômetros com ponto. O Windows em português usa vírgula.

using System.Globalization;

string[] linhas = File.ReadAllLines("treino.csv");

for (int i = 1; i < linhas.Length; i++)
{
    string[] campos = linhas[i].Split(';');
    double errado = Convert.ToDouble(campos[1]);
    double certo = Convert.ToDouble(campos[1], CultureInfo.InvariantCulture);

    Console.WriteLine($"Dia {campos[0]}: no arquivo está {campos[1]}. Errado: {errado:F1} km. Certo: {certo:F1} km.");
}
