// AT03 - Pontuação na corrida do videogame
const int PontosPorVolta = 100;

Console.Write("Voltas completadas: ");
int voltas = Convert.ToInt32(Console.ReadLine());
Console.Write("Moedas coletadas: ");
int moedas = Convert.ToInt32(Console.ReadLine());
Console.Write("Voltas sem batida: ");
int voltasSemBatida = Convert.ToInt32(Console.ReadLine());

int pontos = voltas * PontosPorVolta + moedas;
double percentualSemBatida = voltasSemBatida * 100.0 / voltas;

Console.WriteLine($"Pontos: {pontos}");
Console.WriteLine($"Voltas sem batida: {percentualSemBatida:F1} %");
