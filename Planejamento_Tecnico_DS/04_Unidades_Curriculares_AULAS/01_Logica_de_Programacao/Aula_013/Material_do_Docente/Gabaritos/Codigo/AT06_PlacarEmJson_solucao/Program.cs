// AT06 - O placar em JSON, com um pacote do NuGet (complementar)
// linha: jogador (2); coluna: fase (3). Placar novo: troca-se só o arquivo.

using Newtonsoft.Json;

string[] nomes = { "Bia", "Leo" };
int jogadores = 2;
int fases = 3;
int[,] pontos = new int[jogadores, fases];   // vazia: os valores vêm do arquivo

string[] linhas = File.ReadAllLines("pontos_fases.csv");

for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
{
    string[] campos = linhas[i].Split(';');
    int fase = Convert.ToInt32(campos[1]);
    int valor = Convert.ToInt32(campos[2]);

    for (int jogador = 0; jogador < jogadores; jogador++)   // de quem é esta linha?
    {
        if (nomes[jogador] == campos[0])
        {
            pontos[jogador, fase - 1] = valor;
        }
    }
}

Console.WriteLine("        F1    F2    F3   Total");

for (int jogador = 0; jogador < jogadores; jogador++)
{
    int total = 0;

    Console.Write($"{nomes[jogador]} ");

    for (int fase = 0; fase < fases; fase++)
    {
        Console.Write($"{pontos[jogador, fase],6}");
        total = total + pontos[jogador, fase];
    }

    Console.WriteLine($"{total,8}");
}

Console.WriteLine();
Console.WriteLine(JsonConvert.SerializeObject(nomes));
Console.WriteLine(JsonConvert.SerializeObject(pontos));
