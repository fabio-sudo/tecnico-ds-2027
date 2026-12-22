// Recuperação da SA1 - Fechamento do turno do setor de embalagem
// Metalúrgica Horizonte (empresa fictícia)
const int DuracaoTurnoMin = 480;   // turno de 8 horas
const int MetaPorHora = 200;       // caixas boas por hora

Console.WriteLine("FECHAMENTO DO TURNO - SETOR DE EMBALAGEM");
Console.WriteLine();

Console.Write("Caixas montadas: ");
int caixasMontadas = Convert.ToInt32(Console.ReadLine());
Console.Write("Caixas com defeito: ");
int caixasDefeito = Convert.ToInt32(Console.ReadLine());
Console.Write("Minutos de parada: ");
int minutosParada = Convert.ToInt32(Console.ReadLine());

int caixasBoas = caixasMontadas - caixasDefeito;
double percentualDefeito = caixasDefeito * 100.0 / caixasMontadas;
double horasEfetivas = (DuracaoTurnoMin - minutosParada) / 60.0;
double caixasPorHora = caixasBoas / horasEfetivas;
int metaDoTurno = MetaPorHora * DuracaoTurnoMin / 60;
double percentualMeta = caixasBoas * 100.0 / metaDoTurno;

Console.WriteLine();
Console.WriteLine($"Caixas boas: {caixasBoas}");
Console.WriteLine($"Percentual de defeito: {percentualDefeito:F1} %");
Console.WriteLine($"Caixas por hora efetiva: {caixasPorHora:F1} caixas/h");
Console.WriteLine($"Atingimento da meta: {percentualMeta:F1} %");
