// Exemplo resolvido: ler um arquivo de texto
// Cada linha do arquivo vira um lugar do vetor.

string[] linhas = File.ReadAllLines("elenco.csv");

Console.WriteLine($"O arquivo tem {linhas.Length} linhas.");

for (int i = 0; i < linhas.Length; i++)
{
    Console.WriteLine($"linhas[{i}]: {linhas[i]}");
}
