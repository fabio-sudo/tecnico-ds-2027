// Exemplo: a posição que não existe
// Este programa para no meio, de propósito. O vetor tem 4 posições: 0, 1, 2 e 3.

int[] gols = { 2, 0, 3, 1 };

for (int i = 0; i <= gols.Length; i++)
{
    Console.WriteLine($"Jogo {i + 1}: {gols[i]}");
}
