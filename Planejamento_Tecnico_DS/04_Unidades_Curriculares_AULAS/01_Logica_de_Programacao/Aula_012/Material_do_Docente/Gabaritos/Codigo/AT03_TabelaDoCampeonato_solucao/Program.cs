// AT03 - A tabela do campeonato (prática guiada)
// linha: time (3); coluna: rodada (4)

string[] nomes = { "1A", "1B", "1C" };
int[,] gols =
{
    { 2, 0, 3, 1 },
    { 1, 1, 0, 2 },
    { 0, 4, 1, 2 }
};
int times = 3;
int rodadas = 4;

Console.WriteLine("     R1   R2   R3   R4   Total");

for (int time = 0; time < times; time++)
{
    int total = 0;   // acumulador: começa de novo a cada time

    Console.Write(nomes[time]);

    for (int rodada = 0; rodada < rodadas; rodada++)
    {
        Console.Write($"{gols[time, rodada],5}");
        total = total + gols[time, rodada];
    }

    Console.WriteLine($"{total,8}");
}
