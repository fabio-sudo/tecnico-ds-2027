// AT02 - O nível do jogador (prática guiada)
// Regra do jogo (fictícia): 1000 XP ou mais = OURO; 500 ou mais = PRATA; 100 ou mais = BRONZE; menos de 100 = INICIANTE.

Console.Write("XP do jogador: ");
int xp = Convert.ToInt32(Console.ReadLine());

if (xp >= 1000)
{
    Console.WriteLine("Nível: OURO");
}
else if (xp >= 500)
{
    Console.WriteLine("Nível: PRATA");
}
else if (xp >= 100)
{
    Console.WriteLine("Nível: BRONZE");
}
else
{
    Console.WriteLine("Nível: INICIANTE");
}
