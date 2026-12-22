// Exemplo resolvido: a média de pontos no basquete
int jogo1 = 20;
int jogo2 = 25;
int jogo3 = 16;
int total = jogo1 + jogo2 + jogo3;

// Cuidado: int dividido por int corta as casas decimais
int mediaCortada = total / 3;

// Com 3.0 na conta, o resultado tem casas decimais
double media = total / 3.0;

Console.WriteLine($"Total de pontos: {total}");
Console.WriteLine($"Média com int / int: {mediaCortada}");
Console.WriteLine($"Média com 3.0: {media:F1}");
