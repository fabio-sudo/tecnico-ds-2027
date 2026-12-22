// Recuperação da SA2 - Versão antiga do alerta do compressor CP-02, corrigida (Metalúrgica Horizonte, empresa fictícia)
// Defeito (linha 12): temperatura > 80 deixava de fora o limite 80 °C. A regra é "maior ou igual": temperatura >= 80.

Console.Write("Pressão (bar): ");
double pressao = Convert.ToDouble(Console.ReadLine());
Console.Write("Temperatura (°C): ");
double temperatura = Convert.ToDouble(Console.ReadLine());

bool pressaoCritica = pressao >= 10;
bool temperaturaCritica = temperatura >= 100;
bool pressaoAtencao = pressao >= 8;
bool temperaturaAtencao = temperatura >= 80;

if (pressaoCritica || temperaturaCritica)
{
    Console.WriteLine("Faixa: CRÍTICO");
}
else if (pressaoAtencao || temperaturaAtencao)
{
    Console.WriteLine("Faixa: ATENÇÃO");
}
else
{
    Console.WriteLine("Faixa: NORMAL");
}
