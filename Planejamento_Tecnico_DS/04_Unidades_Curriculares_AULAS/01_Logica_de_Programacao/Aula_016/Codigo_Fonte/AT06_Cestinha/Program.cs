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

// Aqui: chame o seu método e mostre o nome do cestinha.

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

// Aqui: escreva o método AcharCestinha. Ele recebe a tabela e devolve o número (int) de quem tem a maior média.
