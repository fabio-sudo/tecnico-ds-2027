// AT06 - Quem é o cestinha?

const int MetaDePontos = 15;
const int Partidas = 3;

string[] nomes = { "Ana", "Bia", "Leo" };
int[,] pontos = { { 12, 18, 21 }, { 9, 14, 10 }, { 20, 15, 19 } };

Console.WriteLine("MÉDIA DE PONTOS NO BASQUETE");

for (int jogador = 0; jogador < nomes.Length; jogador++)
{
    double media = CalcularMedia(pontos, jogador);
    string situacao = DizerSituacao(media);
    Console.WriteLine($"{nomes[jogador]}: média {media:F1} - {situacao}");
}

int cestinha = AcharCestinha(pontos);
Console.WriteLine($"Cestinha: {nomes[cestinha]}");

double CalcularMedia(int[,] tabela, int jogador)
{
    double soma = 0;

    for (int partida = 0; partida < Partidas; partida++)
    {
        soma = soma + tabela[jogador, partida];
    }

    return soma / Partidas;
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

int AcharCestinha(int[,] tabela)
{
    int melhor = 0;   // até aparecer outro, o melhor é o primeiro

    for (int jogador = 1; jogador < nomes.Length; jogador++)
    {
        if (CalcularMedia(tabela, jogador) > CalcularMedia(tabela, melhor))
        {
            melhor = jogador;
        }
    }

    return melhor;
}
