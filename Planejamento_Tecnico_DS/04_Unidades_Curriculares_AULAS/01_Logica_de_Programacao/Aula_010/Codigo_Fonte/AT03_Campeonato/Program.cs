// AT03 - O campeonato (prática guiada)
// Futsal da escola (fictício): 4 jogos. Do jeito que está, o programa lê um jogo só e termina.

Console.WriteLine("CAMPEONATO DE FUTSAL DA ESCOLA");

Console.Write("Nossos gols: ");
int nossos = Convert.ToInt32(Console.ReadLine());
Console.Write("Gols deles: ");
int deles = Convert.ToInt32(Console.ReadLine());

if (nossos > deles)
{
    Console.WriteLine("Vitória!");
}
