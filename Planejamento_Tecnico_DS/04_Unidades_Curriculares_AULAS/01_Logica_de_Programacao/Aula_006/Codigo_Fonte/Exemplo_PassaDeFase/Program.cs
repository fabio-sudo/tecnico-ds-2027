// Exemplo resolvido: passa de fase?
// Regra do jogo: passa de fase quem juntou pelo menos 100 moedas E ainda tem energia.
// && (E): o resultado só é verdadeiro quando as DUAS condições são verdadeiras.

Console.Write("Moedas juntadas: ");
int moedas = Convert.ToInt32(Console.ReadLine());
Console.Write("Energia: ");
int energia = Convert.ToInt32(Console.ReadLine());

if (moedas >= 100 && energia > 0)
{
    Console.WriteLine("PASSOU DE FASE!");
}
else
{
    Console.WriteLine("Ainda não: tente de novo.");
}
