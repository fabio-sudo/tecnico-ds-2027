// Exemplo resolvido: separar os campos de cada linha
// O Split corta a linha no ponto e vírgula. Cada pedaço vira um lugar do vetor campos.

string[] linhas = File.ReadAllLines("elenco.csv");
int total = 0;

for (int i = 1; i < linhas.Length; i++)   // começa na 1: a linha 0 é o cabeçalho
{
    string[] campos = linhas[i].Split(';');
    int gols = Convert.ToInt32(campos[2]);   // o texto vira número

    Console.WriteLine($"{campos[0]}, camisa {campos[1]}: {gols} gols");
    total = total + gols;
}

Console.WriteLine($"Total: {total} gols");
