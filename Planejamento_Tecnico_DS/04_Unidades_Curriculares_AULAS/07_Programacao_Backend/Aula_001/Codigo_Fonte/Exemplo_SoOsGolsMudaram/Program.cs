// Exemplo: alguém organizou só os gols, do maior para o menor

string[] nomes = { "Ana", "Bia", "Caio", "Duda" };
int[] camisas = { 10, 4, 8, 11 };
int[] gols = { 9, 7, 5, 3 };
int total = 0;   // acumulador

for (int i = 0; i < nomes.Length; i++)
{
    Console.WriteLine($"{camisas[i]} - {nomes[i]}: {gols[i]} gols");
    total = total + gols[i];
}

Console.WriteLine($"Total: {total} gols");
