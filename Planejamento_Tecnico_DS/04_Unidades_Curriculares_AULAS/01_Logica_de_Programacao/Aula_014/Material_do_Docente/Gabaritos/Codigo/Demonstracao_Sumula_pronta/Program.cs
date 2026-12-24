// Demonstração do docente (E2): a súmula vai para um arquivo

string[] times = { "Azul", "Verde" };
int[,] sets =
{
    { 25, 23, 27 },
    { 20, 25, 25 }
};

string[] sumula = new string[3];   // título e dois times
sumula[0] = "SÚMULA DO JOGO";

for (int time = 0; time < 2; time++)
{
    string linha = $"{times[time],-6}";   // acumulador de texto

    for (int set = 0; set < 3; set++)
    {
        linha = linha + $"{sets[time, set],4}";
    }

    sumula[time + 1] = linha;
}

for (int i = 0; i < sumula.Length; i++)
{
    Console.WriteLine(sumula[i]);
}

File.WriteAllLines("sumula.txt", sumula);
Console.WriteLine("Súmula gravada em sumula.txt.");
