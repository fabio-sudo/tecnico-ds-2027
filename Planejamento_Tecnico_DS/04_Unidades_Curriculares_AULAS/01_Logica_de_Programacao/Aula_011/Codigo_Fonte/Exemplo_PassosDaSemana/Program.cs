// Exemplo resolvido: os passos da semana, no relógio
// O vetor já nasce com os valores. O programa conta em quantos dias a meta foi batida.

int[] passos = { 8200, 5400, 10150, 7900, 8000, 12300, 4600 };
int diasNaMeta = 0;   // contador

for (int i = 0; i < passos.Length; i++)
{
    if (passos[i] >= 8000)
    {
        diasNaMeta = diasNaMeta + 1;
    }
}

Console.WriteLine($"Dias na meta: {diasNaMeta} de {passos.Length}");
