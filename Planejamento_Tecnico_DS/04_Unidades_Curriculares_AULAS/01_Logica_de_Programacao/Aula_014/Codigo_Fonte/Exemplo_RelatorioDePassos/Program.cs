// Exemplo resolvido: o relatório dos passos do grupo
// linha: pessoa (3); coluna: dia (4)

const int MetaDePassos = 8000;

string[] nomes = { "Ana", "Bia", "Leo" };
int pessoas = 3;
int dias = 4;
int[,] passos = new int[pessoas, dias];   // vazia: 0 quer dizer sem registro
int ignoradas = 0;                        // contador

string[] linhas = File.ReadAllLines("passos.csv");

for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
{
    string[] campos = linhas[i].Split(';');
    int dia = Convert.ToInt32(campos[1]);

    if (int.TryParse(campos[2], out int valor))
    {
        for (int pessoa = 0; pessoa < pessoas; pessoa++)   // de quem é esta linha?
        {
            if (nomes[pessoa] == campos[0])
            {
                passos[pessoa, dia - 1] = valor;
            }
        }
    }
    else
    {
        Console.WriteLine($"Linha {i + 1} ignorada: {linhas[i]}");
        ignoradas = ignoradas + 1;
    }
}

string[] relatorio = new string[pessoas + 2];   // cabeçalho, pessoas e ignoradas
relatorio[0] = "      Dia 1  Dia 2  Dia 3  Dia 4   Média  Meta";

for (int pessoa = 0; pessoa < pessoas; pessoa++)
{
    string linha = $"{nomes[pessoa]} ";   // acumulador de texto

    for (int dia = 0; dia < dias; dia++)
    {
        linha = linha + $"{passos[pessoa, dia],7}";
    }

    double media = CalcularMedia(passos, pessoa);
    int naMeta = ContarDiasNaMeta(passos, pessoa);
    relatorio[pessoa + 1] = linha + $"{media,8:F0}{naMeta,6}";
}

relatorio[pessoas + 1] = $"Linhas ignoradas: {ignoradas}. O 0 quer dizer sem registro.";

MostrarLinhas(relatorio);
File.WriteAllLines("relatorio_passos.txt", relatorio);
Console.WriteLine("Relatório gravado em relatorio_passos.txt.");

// ---------- Métodos ----------

double CalcularMedia(int[,] passos, int pessoa)
{
    double soma = 0;   // acumulador
    int validos = 0;   // contador: só os dias com registro

    for (int dia = 0; dia < dias; dia++)
    {
        if (passos[pessoa, dia] > 0)
        {
            soma = soma + passos[pessoa, dia];
            validos = validos + 1;
        }
    }

    return soma / validos;
}

int ContarDiasNaMeta(int[,] passos, int pessoa)
{
    int naMeta = 0;   // contador

    for (int dia = 0; dia < dias; dia++)
    {
        if (passos[pessoa, dia] >= MetaDePassos)
        {
            naMeta = naMeta + 1;
        }
    }

    return naMeta;
}

void MostrarLinhas(string[] linhas)
{
    for (int i = 0; i < linhas.Length; i++)
    {
        Console.WriteLine(linhas[i]);
    }
}
