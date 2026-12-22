// Demonstração de abertura da Aula 1 (LOG-A001) — uso exclusivo do docente.
// Mostre apenas a EXECUÇÃO aos alunos: este código é a solução esperada da LOG-SA1 (entrega na Aula 4).
// Só usa estrutura de sequência: entrada -> processamento -> saída (sem decisões nem repetições).
// Empresa e dados fictícios (Metalúrgica Horizonte).
using System.Globalization;

CultureInfo.CurrentCulture = new CultureInfo("pt-BR");

const int DuracaoTurnoMin = 480;   // turno de 8 h de tempo programado
const int MetaPorHora = 120;       // peças boas por hora

Console.WriteLine("=== Metalúrgica Horizonte · Fechamento do turno ===");
Console.Write("Peças produzidas: ");
int produzidas = int.Parse(Console.ReadLine()!);
Console.Write("Peças refugadas: ");
int refugadas = int.Parse(Console.ReadLine()!);
Console.Write("Minutos de parada: ");
int minutosParada = int.Parse(Console.ReadLine()!);

int producaoLiquida = produzidas - refugadas;
double percentualRefugo = (double)refugadas / produzidas * 100;
double horasEfetivas = (DuracaoTurnoMin - minutosParada) / 60.0;
double producaoPorHora = producaoLiquida / horasEfetivas;
double metaDoTurno = MetaPorHora * DuracaoTurnoMin / 60.0;
double atingimentoMeta = producaoLiquida / metaDoTurno * 100;

Console.WriteLine();
Console.WriteLine($"Produção líquida ........ {producaoLiquida} peças");
Console.WriteLine($"Refugo .................. {percentualRefugo:F1} %");
Console.WriteLine($"Produção por hora efetiva {producaoPorHora:F1} peças/h");
Console.WriteLine($"Atingimento da meta ..... {atingimentoMeta:F1} %");
