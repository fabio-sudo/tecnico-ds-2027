// AT03 - A tabela do campeonato (prática guiada)
// Um vetor e um laço para cada time. Com 3 times, já são três laços iguais.

int[] gols1A = { 2, 0, 3, 1 };
int[] gols1B = { 1, 1, 0, 2 };
int[] gols1C = { 0, 4, 1, 2 };

int total1A = 0;

for (int rodada = 0; rodada < 4; rodada++)
{
    total1A = total1A + gols1A[rodada];
}

Console.WriteLine($"1A: {total1A} gols");

int total1B = 0;

for (int rodada = 0; rodada < 4; rodada++)
{
    total1B = total1B + gols1B[rodada];
}

Console.WriteLine($"1B: {total1B} gols");

int total1C = 0;

for (int rodada = 0; rodada < 4; rodada++)
{
    total1C = total1C + gols1C[rodada];
}

Console.WriteLine($"1C: {total1C} gols");
