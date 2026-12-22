// AT04 - Caça aos erros de cálculo
// Este programa compila, mas mostra resultados errados.
// Teste com os casos da tabela, encontre os 2 erros e corrija.
const int PontosPorVitoria = 3;

Console.Write("Vitórias: ");
int vitorias = Convert.ToInt32(Console.ReadLine());
Console.Write("Empates: ");
int empates = Convert.ToInt32(Console.ReadLine());
Console.Write("Derrotas: ");
int derrotas = Convert.ToInt32(Console.ReadLine());

int jogos = vitorias + empates + derrotas;
int pontos = vitorias + empates * PontosPorVitoria;
double aproveitamento = pontos / (jogos * PontosPorVitoria) * 100;

Console.WriteLine($"Jogos: {jogos}");
Console.WriteLine($"Pontos: {pontos}");
Console.WriteLine($"Aproveitamento: {aproveitamento:F1} %");
