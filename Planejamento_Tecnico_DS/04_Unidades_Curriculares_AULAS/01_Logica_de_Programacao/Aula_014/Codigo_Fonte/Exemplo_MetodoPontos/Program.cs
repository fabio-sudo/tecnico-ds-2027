// Exemplo resolvido: um método que devolve um número

const int PontosPorVitoria = 3;

Console.WriteLine($"Time Azul: {CalcularPontos(5, 2)} pontos");
Console.WriteLine($"Time Verde: {CalcularPontos(4, 4)} pontos");
Console.WriteLine($"Time Branco: {CalcularPontos(6, 0)} pontos");

int CalcularPontos(int vitorias, int empates)
{
    int pontos = vitorias * PontosPorVitoria + empates;
    return pontos;
}
