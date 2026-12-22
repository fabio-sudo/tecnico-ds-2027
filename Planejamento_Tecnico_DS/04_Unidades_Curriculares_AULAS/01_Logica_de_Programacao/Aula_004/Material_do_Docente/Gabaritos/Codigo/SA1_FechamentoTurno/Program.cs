// Fechamento do turno - versão 2 (Aula 4, entrega da SA1)
// Metalúrgica Horizonte (empresa fictícia)
const int DuracaoTurnoMin = 480;   // turno de 8 horas
const int MetaPorHora = 120;       // peças boas por hora

Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA HORIZONTE");
Console.WriteLine("  Fechamento do turno - Linha de estampagem");
Console.WriteLine("==============================================");
Console.WriteLine("Bem-vindo(a) ao fechamento do turno.");
Console.WriteLine();

// Entrada: os números da ficha do turno
Console.Write("Peças produzidas: ");
int pecasProduzidas = Convert.ToInt32(Console.ReadLine());
Console.Write("Peças refugadas: ");
int pecasRefugadas = Convert.ToInt32(Console.ReadLine());
Console.Write("Minutos de parada: ");
int minutosParada = Convert.ToInt32(Console.ReadLine());

// Processamento: os quatro indicadores
int pecasBoas = pecasProduzidas - pecasRefugadas;
double percentualRefugo = pecasRefugadas * 100.0 / pecasProduzidas;
double horasEfetivas = (DuracaoTurnoMin - minutosParada) / 60.0;
double producaoPorHora = pecasBoas / horasEfetivas;
int metaDoTurno = MetaPorHora * DuracaoTurnoMin / 60;
double percentualMeta = pecasBoas * 100.0 / metaDoTurno;

// Saída
Console.WriteLine();
Console.WriteLine("RESULTADO DO TURNO");
Console.WriteLine($"Peças boas: {pecasBoas}");
Console.WriteLine($"Percentual de refugo: {percentualRefugo:F1} %");
Console.WriteLine($"Produção por hora efetiva: {producaoPorHora:F1} peças/h");
Console.WriteLine($"Atingimento da meta: {percentualMeta:F1} %");
