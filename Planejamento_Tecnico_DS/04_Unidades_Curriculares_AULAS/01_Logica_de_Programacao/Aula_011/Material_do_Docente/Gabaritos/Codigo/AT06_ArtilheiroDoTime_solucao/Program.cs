// AT06 - O artilheiro do time (complementar)
// Dois vetores que andam juntos: a mesma posição é da mesma pessoa.

string[] jogadores = { "Ana", "Bia", "Caio", "Davi" };
int[] gols = { 3, 7, 5, 7 };
int maisGols = 0;
int posicao = 0;   // a posição do artilheiro no vetor

for (int i = 0; i < gols.Length; i++)
{
    Console.WriteLine($"{jogadores[i]}: {gols[i]}");

    if (gols[i] > maisGols)
    {
        maisGols = gols[i];
        posicao = i;
    }
}

Console.WriteLine($"Artilharia: {jogadores[posicao]}, com {maisGols} gols");
