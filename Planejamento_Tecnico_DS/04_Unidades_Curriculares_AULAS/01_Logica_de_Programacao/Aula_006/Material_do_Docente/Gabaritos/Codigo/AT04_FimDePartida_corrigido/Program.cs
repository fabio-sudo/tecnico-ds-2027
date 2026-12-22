// AT04 - Fim da partida de basquete 3x3 (caça aos erros, em dupla)
// Regra do exercício (simplificada): a partida termina quando o tempo chega a 10 minutos
// OU quando um time chega a 21 pontos.
// Corrigido: || no lugar de && (basta uma condição) e >= no lugar de > (21 pontos já termina).

Console.Write("Minutos jogados: ");
int minutos = Convert.ToInt32(Console.ReadLine());
Console.Write("Pontos do time que está na frente: ");
int pontos = Convert.ToInt32(Console.ReadLine());

if (minutos >= 10 || pontos >= 21)
{
    Console.WriteLine("FIM DE JOGO!");
}
else
{
    Console.WriteLine("A partida continua.");
}
