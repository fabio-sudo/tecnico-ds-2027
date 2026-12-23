// AT04 - Os tempos da corrida de 100 metros
// O cronômetro da pista grava os segundos com ponto.

string arquivo = "tempos.csv";
string[] linhas = File.ReadAllLines(arquivo);
double soma = 0;

for (int i = 1; i < linhas.Length; i++)
{
    string[] campos = linhas[i].Split(';');
    double segundos = Convert.ToDouble(campos[1]);

    Console.WriteLine($"{campos[0]}: {segundos:F1} s");
    soma = soma + segundos;
}

double media = soma / (linhas.Length - 1);   // sem contar o cabeçalho
Console.WriteLine($"Média: {media:F1} s");
