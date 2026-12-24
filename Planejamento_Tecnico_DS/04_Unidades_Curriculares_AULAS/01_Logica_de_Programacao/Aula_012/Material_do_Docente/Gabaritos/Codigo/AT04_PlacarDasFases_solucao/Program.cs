// AT04 - O placar das fases
// linha: jogador (2); coluna: fase (3). A tabela mostra o total de cada jogador e o de cada fase.

string[] nomes = { "Bia", "Leo" };
int jogadores = 2;
int fases = 3;
int[,] pontos = new int[jogadores, fases];   // 2 x 3 = 6 lugares, todos começando com 0

for (int jogador = 0; jogador < jogadores; jogador++)
{
    for (int fase = 0; fase < fases; fase++)
    {
        Console.Write($"Pontos de {nomes[jogador]} na fase {fase + 1}: ");
        pontos[jogador, fase] = Convert.ToInt32(Console.ReadLine());
    }
}

Console.WriteLine();
Console.WriteLine("        F1    F2    F3   Total");

for (int jogador = 0; jogador < jogadores; jogador++)
{
    int totalDoJogador = 0;

    Console.Write($"{nomes[jogador]} ");

    for (int fase = 0; fase < fases; fase++)
    {
        Console.Write($"{pontos[jogador, fase],6}");
        totalDoJogador = totalDoJogador + pontos[jogador, fase];
    }

    Console.WriteLine($"{totalDoJogador,8}");
}

int totalGeral = 0;

Console.Write("Soma");

for (int fase = 0; fase < fases; fase++)
{
    int totalDaFase = 0;   // acumulador: começa de novo a cada fase

    for (int jogador = 0; jogador < jogadores; jogador++)
    {
        totalDaFase = totalDaFase + pontos[jogador, fase];
    }

    Console.Write($"{totalDaFase,6}");
    totalGeral = totalGeral + totalDaFase;
}

Console.WriteLine($"{totalGeral,8}");
