// AT04 - Caça aos erros de cálculo (corrigido)
const int PontosPorVitoria = 3;

Console.Write("Vitórias: ");
int vitorias = Convert.ToInt32(Console.ReadLine());
Console.Write("Empates: ");
int empates = Convert.ToInt32(Console.ReadLine());
Console.Write("Derrotas: ");
int derrotas = Convert.ToInt32(Console.ReadLine());

int jogos = vitorias + empates + derrotas;
int pontos = vitorias * PontosPorVitoria + empates;                      // erro 1: a vitória vale 3, o empate vale 1
double aproveitamento = pontos * 100.0 / (jogos * PontosPorVitoria);     // erro 2: int / int cortava para 0

Console.WriteLine($"Jogos: {jogos}");
Console.WriteLine($"Pontos: {pontos}");
Console.WriteLine($"Aproveitamento: {aproveitamento:F1} %");
