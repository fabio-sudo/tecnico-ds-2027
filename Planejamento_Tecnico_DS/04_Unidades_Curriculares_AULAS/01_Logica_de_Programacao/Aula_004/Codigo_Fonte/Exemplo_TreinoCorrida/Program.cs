// Exemplo resolvido: o treino de corrida na pista
// O programa lê os números digitados, faz as contas e mostra o resultado.
const int MetrosPorVolta = 400;

// Entrada
Console.Write("Voltas na pista: ");
int voltas = Convert.ToInt32(Console.ReadLine());
Console.Write("Minutos de treino: ");
int minutos = Convert.ToInt32(Console.ReadLine());

// Processamento
int metros = voltas * MetrosPorVolta;
double quilometros = metros / 1000.0;
double horas = minutos / 60.0;
double velocidade = quilometros / horas;

// Saída
Console.WriteLine($"Distância: {metros} metros ({quilometros:F1} km)");
Console.WriteLine($"Velocidade média: {velocidade:F1} km/h");
