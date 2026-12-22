// AT06 - Quando a prensa está NORMAL? (complementar)
// NORMAL: nenhum sensor chegou ao limite de ATENÇÃO (70 °C e 7 mm/s, limites didáticos da SA2).

Console.Write("Temperatura do óleo (°C): ");
double temperatura = Convert.ToDouble(Console.ReadLine());
Console.Write("Vibração (mm/s): ");
double vibracao = Convert.ToDouble(Console.ReadLine());

if (temperatura < 70 && vibracao < 7)
{
    Console.WriteLine("NORMAL");
}
else
{
    Console.WriteLine("Não está NORMAL: ATENÇÃO ou CRÍTICO (as duas faixas entram na Aula 7).");
}
