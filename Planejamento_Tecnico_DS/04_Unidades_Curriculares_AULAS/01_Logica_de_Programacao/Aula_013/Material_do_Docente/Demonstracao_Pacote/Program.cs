// Demonstração do docente (E5): usar uma peça pronta, feita por outra pessoa
// O site do campeonato pede o placar neste formato: [[300,450,200],[250,500,400]]

string[] nomes = { "Bia", "Leo" };
int[,] pontos =
{
    { 300, 450, 200 },
    { 250, 500, 400 }
};

Console.WriteLine($"{nomes.Length} jogadores e {pontos.Length} valores para enviar.");
