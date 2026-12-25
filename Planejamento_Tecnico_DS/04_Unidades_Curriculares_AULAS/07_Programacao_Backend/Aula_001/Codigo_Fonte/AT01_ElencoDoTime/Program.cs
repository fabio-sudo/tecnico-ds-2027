// AT01 - O elenco do time em três vetores

string[] nomes = { "Ana", "Bia", "Caio", "Duda" };
int[] camisas = { 10, 4, 8, 11 };
int[] gols = { 7, 3, 5, 9 };
int total = 0;   // acumulador

for (int i = 0; i < nomes.Length; i++)
{
    Console.WriteLine($"{camisas[i]} - {nomes[i]}: {gols[i]} gols");
    total = total + gols[i];
}

Console.WriteLine($"Total: {total} gols");
