// Demonstração do docente (E2): a súmula vai para um arquivo

string[] times = { "Azul", "Verde" };
int[,] sets =
{
    { 25, 23, 27 },
    { 20, 25, 25 }
};

Console.WriteLine("SÚMULA DO JOGO");

for (int time = 0; time < 2; time++)
{
    Console.Write($"{times[time],-6}");

    for (int set = 0; set < 3; set++)
    {
        Console.Write($"{sets[time, set],4}");
    }

    Console.WriteLine();
}
