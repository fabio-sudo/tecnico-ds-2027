// Exemplo resolvido: o arquivo pode faltar
// O arquivo campeonato.csv não existe, de propósito.

string arquivo = "campeonato.csv";

if (File.Exists(arquivo))
{
    string[] linhas = File.ReadAllLines(arquivo);
    Console.WriteLine($"{linhas.Length} linhas lidas.");
}
else
{
    Console.WriteLine($"Arquivo {arquivo} não encontrado. Confira o nome e a pasta.");
}
