// AT02 - O bônus do artilheiro (prática guiada)
// Regra do campeonato da escola (fictícia): ganha o bônus quem fez pelo menos 3 gols
// OU deu pelo menos 2 assistências na partida.

Console.WriteLine("=== Campeonato de futsal da escola ===");
Console.Write("Gols do jogador na partida: ");
int gols = Convert.ToInt32(Console.ReadLine());
Console.Write("Assistências do jogador na partida: ");
int assistencias = Convert.ToInt32(Console.ReadLine());

if (gols >= 3 || assistencias >= 2)
{
    Console.WriteLine("Bônus do artilheiro: +10 pontos no ranking!");
}
else
{
    Console.WriteLine("Sem bônus nesta partida.");
}

Console.WriteLine("Fim da partida.");
