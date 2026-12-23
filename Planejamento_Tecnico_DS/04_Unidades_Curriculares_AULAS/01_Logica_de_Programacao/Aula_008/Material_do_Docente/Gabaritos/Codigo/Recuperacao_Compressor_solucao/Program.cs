// Recuperação da SA2 - Alerta do compressor de ar CP-02 (Metalúrgica Horizonte, empresa fictícia)
// Limites didáticos: CRÍTICO quando a pressão >= 10 bar ou a temperatura >= 100 °C;
// ATENÇÃO quando a pressão >= 8 bar ou a temperatura >= 80 °C.
// Faixa do sensor (ficha didática, fictícia): pressão de 0 a 16 bar; temperatura de 0 a 150 °C.

Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA HORIZONTE");
Console.WriteLine("  Alerta de condição - Compressor CP-02");
Console.WriteLine("==============================================");

Console.Write("Pressão (bar): ");
double pressao = Convert.ToDouble(Console.ReadLine());
Console.Write("Temperatura (°C): ");
double temperatura = Convert.ToDouble(Console.ReadLine());

if (pressao < 0 || pressao > 16 || temperatura < 0 || temperatura > 150)
{
    Console.WriteLine("Leitura inválida: confira o sensor.");
}
else if (pressao >= 10 || temperatura >= 100)
{
    Console.WriteLine("Faixa: CRÍTICO");
}
else if (pressao >= 8 || temperatura >= 80)
{
    Console.WriteLine("Faixa: ATENÇÃO");
}
else
{
    Console.WriteLine("Faixa: NORMAL");
}
