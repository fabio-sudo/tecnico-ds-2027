// Exemplo resolvido: o controle do videogame (revisão da SA2)
// Regra (fictícia): bateria ou sinal fora de 0 a 100 = leitura inválida;
// bateria <= 5 ou sinal <= 10 = SEM JOGO; bateria <= 20 ou sinal <= 40 = ALERTA; nos outros casos = PRONTO.

Console.Write("Bateria do controle (%): ");
int bateria = Convert.ToInt32(Console.ReadLine());
Console.Write("Sinal do controle (%): ");
int sinal = Convert.ToInt32(Console.ReadLine());

if (bateria < 0 || bateria > 100 || sinal < 0 || sinal > 100)
{
    Console.WriteLine("Leitura inválida: confira o controle.");
}
else if (bateria <= 5 || sinal <= 10)
{
    Console.WriteLine("SEM JOGO: carregue ou chegue mais perto.");
}
else if (bateria <= 20 || sinal <= 40)
{
    Console.WriteLine("ALERTA: salve o jogo.");
}
else
{
    Console.WriteLine("PRONTO: pode jogar.");
}
