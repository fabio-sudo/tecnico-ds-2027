// SA2 - Versão antiga do alerta da prensa P-07 (Metalúrgica Horizonte, empresa fictícia)
// Recebida da equipe anterior. Classifica em CRÍTICO, ATENÇÃO e NORMAL, mas alguma leitura sai na faixa errada.
// Encontre o defeito com o depurador (AT05, Parte D). Cada condição está guardada numa variável bool.

Console.Write("Temperatura do óleo (°C): ");
double temperatura = Convert.ToDouble(Console.ReadLine());
Console.Write("Vibração (mm/s): ");
double vibracao = Convert.ToDouble(Console.ReadLine());

bool temperaturaCritica = temperatura >= 85;
bool vibracaoCritica = vibracao > 11;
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
