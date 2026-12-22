// Exemplo resolvido: o resultado da partida (campeonato de futsal da escola, fictício)
// Três caminhos: vitória, empate ou derrota. Só um deles acontece.

Console.Write("Gols do nosso time: ");
int golsTime = Convert.ToInt32(Console.ReadLine());
Console.Write("Gols do adversário: ");
int golsAdversario = Convert.ToInt32(Console.ReadLine());

if (golsTime > golsAdversario)
{
    Console.WriteLine("VITÓRIA: +3 pontos");
}
else if (golsTime == golsAdversario)
{
    Console.WriteLine("EMPATE: +1 ponto");
}
else
{
    Console.WriteLine("DERROTA: 0 pontos");
}
