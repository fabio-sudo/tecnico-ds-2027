// Exemplo resolvido: os passos do grupo, lidos do arquivo do relógio
// linha: pessoa (3); coluna: dia (4). A meta é de 8000 passos por dia.

string[] nomes = { "Ana", "Bia", "Leo" };
int pessoas = 3;
int dias = 4;
int[,] passos = new int[pessoas, dias];   // vazia: os valores vêm do arquivo

string[] linhas = File.ReadAllLines("passos.csv");

for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
{
    string[] campos = linhas[i].Split(';');
    int dia = Convert.ToInt32(campos[1]);
    int valor = Convert.ToInt32(campos[2]);

    for (int pessoa = 0; pessoa < pessoas; pessoa++)   // de quem é esta linha?
    {
        if (nomes[pessoa] == campos[0])
        {
            passos[pessoa, dia - 1] = valor;
        }
    }
}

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
