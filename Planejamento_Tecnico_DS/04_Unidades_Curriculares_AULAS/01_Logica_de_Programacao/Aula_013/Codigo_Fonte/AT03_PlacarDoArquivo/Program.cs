// AT03 - O placar que vem do arquivo (prática guiada)
// linha: jogador (2); coluna: fase (3). Os pontos estão escritos no código: placar novo, programa novo.

string[] nomes = { "Bia", "Leo" };
int jogadores = 2;
int fases = 3;
int[,] pontos =
{
    { 300, 450, 200 },
    { 250, 500, 400 }
};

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
