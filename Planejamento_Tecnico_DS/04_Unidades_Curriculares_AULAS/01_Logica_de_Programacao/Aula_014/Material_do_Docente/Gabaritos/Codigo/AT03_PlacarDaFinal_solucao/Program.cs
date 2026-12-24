// AT03 - O placar da final (prática guiada)

const int PontosParaPassar = 1000;
const int Fases = 3;

string[] nomes = { "Bia", "Leo", "Nina" };
int[,] pontos =
{
    { 300, 450, 200 },
    { 250, 500, 400 },
    { 500, 200, 400 }
};

string[] placar = new string[nomes.Length + 1];   // o título e os jogadores
placar[0] = "PLACAR DA FINAL";

for (int jogador = 0; jogador < nomes.Length; jogador++)
{
    int total = SomarPontos(pontos, jogador);
    string situacao = "fora";

    if (total >= PontosParaPassar)
    {
        situacao = "passou";
    }

    placar[jogador + 1] = $"{nomes[jogador]}: {total} pontos - {situacao}";
}

MostrarLinhas(placar);
File.WriteAllLines("placar.txt", placar);
Console.WriteLine("Placar gravado em placar.txt.");

// ---------- Métodos ----------

int SomarPontos(int[,] pontos, int jogador)
{
    int total = 0;   // acumulador

    for (int fase = 0; fase < Fases; fase++)
    {
        total = total + pontos[jogador, fase];
    }

    return total;
}

void MostrarLinhas(string[] linhas)
{
    for (int i = 0; i < linhas.Length; i++)
    {
        Console.WriteLine(linhas[i]);
    }
}
