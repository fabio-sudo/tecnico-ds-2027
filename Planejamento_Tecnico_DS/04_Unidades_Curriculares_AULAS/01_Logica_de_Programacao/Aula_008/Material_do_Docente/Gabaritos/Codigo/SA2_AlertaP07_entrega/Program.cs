// SA2 - Alerta de condição da prensa P-07 (Metalúrgica Horizonte, empresa fictícia)
// Autora: Ana Souza. Entrega da SA2 (Aula 8).
// Aula 7: recusa a leitura fora da faixa do sensor e classifica em CRÍTICO, ATENÇÃO ou NORMAL.
// Faixa do sensor (ficha didática, fictícia): temperatura de 0 a 150 °C; vibração de 0 a 50 mm/s.
// Limites didáticos (LOG-SA2): CRÍTICO quando a temperatura >= 85 °C ou a vibração >= 11 mm/s;
// ATENÇÃO quando a temperatura >= 70 °C ou a vibração >= 7 mm/s.

Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA HORIZONTE");
Console.WriteLine("  Alerta de condição - Prensa P-07");
Console.WriteLine("==============================================");

Console.Write("Temperatura do óleo (°C): ");
double temperatura = Convert.ToDouble(Console.ReadLine());
Console.Write("Vibração (mm/s): ");
double vibracao = Convert.ToDouble(Console.ReadLine());

if (temperatura < 0 || temperatura > 150 || vibracao < 0 || vibracao > 50)
{
    Console.WriteLine("Leitura inválida: confira o sensor.");
}
else if (temperatura >= 85 || vibracao >= 11)
{
    Console.WriteLine("Faixa: CRÍTICO");
}
else if (temperatura >= 70 || vibracao >= 7)
{
    Console.WriteLine("Faixa: ATENÇÃO");
}
else
{
    Console.WriteLine("Faixa: NORMAL");
}
