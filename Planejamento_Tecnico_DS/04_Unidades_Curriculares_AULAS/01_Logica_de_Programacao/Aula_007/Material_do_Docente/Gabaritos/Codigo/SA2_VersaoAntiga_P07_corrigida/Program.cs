// SA2 - Versão antiga do alerta da prensa P-07, corrigida (Metalúrgica Horizonte, empresa fictícia)
// Defeito (linha 11): vibracao > 11 deixava de fora o limite 11 mm/s. A regra é "maior ou igual": vibracao >= 11.

Console.Write("Temperatura do óleo (°C): ");
double temperatura = Convert.ToDouble(Console.ReadLine());
Console.Write("Vibração (mm/s): ");
double vibracao = Convert.ToDouble(Console.ReadLine());

bool temperaturaCritica = temperatura >= 85;
bool vibracaoCritica = vibracao >= 11;
bool temperaturaAtencao = temperatura >= 70;
bool vibracaoAtencao = vibracao >= 7;

if (temperaturaCritica || vibracaoCritica)
{
    Console.WriteLine("Faixa: CRÍTICO");
}
else if (temperaturaAtencao || vibracaoAtencao)
{
    Console.WriteLine("Faixa: ATENÇÃO");
}
else
{
    Console.WriteLine("Faixa: NORMAL");
}
