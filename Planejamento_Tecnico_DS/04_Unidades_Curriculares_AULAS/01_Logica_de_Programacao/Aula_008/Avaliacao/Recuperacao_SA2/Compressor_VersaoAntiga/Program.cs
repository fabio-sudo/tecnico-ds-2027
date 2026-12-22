// Recuperação da SA2 - Versão antiga do alerta do compressor CP-02 (Metalúrgica Horizonte, empresa fictícia)
// Recebida da equipe anterior. Classifica em CRÍTICO, ATENÇÃO e NORMAL, mas alguma leitura sai na faixa errada.
// Encontre o defeito com o depurador. Cada condição está guardada numa variável bool.

Console.Write("Pressão (bar): ");
double pressao = Convert.ToDouble(Console.ReadLine());
Console.Write("Temperatura (°C): ");
double temperatura = Convert.ToDouble(Console.ReadLine());

bool pressaoCritica = pressao >= 10;
bool temperaturaCritica = temperatura >= 100;
bool pressaoAtencao = pressao >= 8;
bool temperaturaAtencao = temperatura > 80;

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
