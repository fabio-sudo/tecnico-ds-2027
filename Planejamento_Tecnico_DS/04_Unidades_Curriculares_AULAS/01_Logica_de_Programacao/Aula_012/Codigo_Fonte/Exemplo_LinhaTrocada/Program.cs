// Exemplo: a linha trocada com a coluna
// Este programa para no meio, de propósito. A matriz tem 3 linhas (0, 1 e 2) e 4 colunas (0, 1, 2 e 3).

int[,] gols =
{
    { 2, 0, 3, 1 },
    { 1, 1, 0, 2 },
    { 0, 4, 1, 2 }
};

for (int time = 0; time < 3; time++)
{
    for (int rodada = 0; rodada < 4; rodada++)
    {
        Console.Write($"{gols[rodada, time],5}");
    }

    Console.WriteLine();
}
