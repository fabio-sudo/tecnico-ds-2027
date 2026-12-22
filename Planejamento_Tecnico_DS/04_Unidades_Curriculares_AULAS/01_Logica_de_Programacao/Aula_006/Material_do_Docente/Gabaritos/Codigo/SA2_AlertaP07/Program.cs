// SA2 - Alerta de condição da prensa P-07 (Metalúrgica Horizonte, empresa fictícia)
// Aula 6: classifica a leitura em CRÍTICO ou NÃO CRÍTICO.
// Limites didáticos (LOG-SA2): CRÍTICO quando a temperatura >= 85 °C ou a vibração >= 11 mm/s.

Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA HORIZONTE");
Console.WriteLine("  Alerta de condição - Prensa P-07");
Console.WriteLine("==============================================");

Console.Write("Temperatura do óleo (°C): ");
double temperatura = Convert.ToDouble(Console.ReadLine());
Console.Write("Vibração (mm/s): ");
double vibracao = Convert.ToDouble(Console.ReadLine());

if (temperatura >= 85 || vibracao >= 11)
{
    Console.WriteLine("Faixa: CRÍTICO");
}
else
{
    Console.WriteLine("Faixa: NÃO CRÍTICO");
}
