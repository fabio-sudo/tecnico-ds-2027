// Média de pontos no basquete

const int MetaDePontos = 15;

string[] nomes = { "Ana", "Bia", "Leo" };
int[,] pontos = { { 12, 18, 21 }, { 9, 14, 10 }, { 20, 15, 19 } };

Console.WriteLine("MÉDIA DE PONTOS NO BASQUETE");

for (int jogador = 0; jogador < nomes.Length; jogador++)
{
    double x = CalcularMedia(pontos, jogador);
    string situacao = DizerSituacao(x);
    Console.WriteLine($"{nomes[jogador]}: média {x:F1} - {situacao}");
}

double CalcularMedia(int[,] tabela, int jogador)
{
    double soma = 0;

    for (int partida = 0; partida < 3; partida++)
    {
        soma = soma + tabela[jogador, partida];
    }

    return soma / 3;
}

string DizerSituacao(double media)
{
    string situacao = "abaixo da meta";

    if (media >= MetaDePontos)
    {
        situacao = "na meta";
    }

    return situacao;
}
