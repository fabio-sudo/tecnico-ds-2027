// Exemplo resolvido: os passos do grupo, no relógio
// linha: pessoa (3); coluna: dia (4). A meta é de 8000 passos por dia.

string[] nomes = { "Ana", "Bia", "Leo" };
int[,] passos =
{
    { 6000, 9500, 8000, 4500 },
    { 10200, 7800, 12000, 10000 },
    { 3000, 5000, 8100, 3900 }
};
int pessoas = 3;
int dias = 4;

Console.WriteLine("      Dia 1  Dia 2  Dia 3  Dia 4   Média  Meta");

for (int pessoa = 0; pessoa < pessoas; pessoa++)
{
    double soma = 0;      // acumulador: começa de novo a cada pessoa
    int diasNaMeta = 0;   // contador: começa de novo a cada pessoa

    Console.Write($"{nomes[pessoa]} ");

    for (int dia = 0; dia < dias; dia++)
    {
        Console.Write($"{passos[pessoa, dia],7}");
        soma = soma + passos[pessoa, dia];

        if (passos[pessoa, dia] >= 8000)
        {
            diasNaMeta = diasNaMeta + 1;
        }
    }

    double media = soma / dias;
    Console.WriteLine($"{media,8:F0}{diasNaMeta,6}");
}

int total = 0;

Console.Write("Meta");

for (int dia = 0; dia < dias; dia++)
{
    int pessoasNaMeta = 0;   // contador: começa de novo a cada dia

    for (int pessoa = 0; pessoa < pessoas; pessoa++)
    {
        if (passos[pessoa, dia] >= 8000)
        {
            pessoasNaMeta = pessoasNaMeta + 1;
        }
    }

    Console.Write($"{pessoasNaMeta,7}");
    total = total + pessoasNaMeta;
}

Console.WriteLine($"   Total: {total}");
