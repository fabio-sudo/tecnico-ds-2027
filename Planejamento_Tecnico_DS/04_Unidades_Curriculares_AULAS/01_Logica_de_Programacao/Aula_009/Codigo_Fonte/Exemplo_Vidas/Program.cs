// Exemplo resolvido: a partida continua enquanto houver vidas (laço while)
// O jogador começa com 3 vidas. Depois de cada fase, ele digita quantas restaram.

int vidas = 3;

while (vidas > 0)
{
    Console.WriteLine("A partida continua!");
    Console.Write("Quantas vidas restaram? ");
    vidas = Convert.ToInt32(Console.ReadLine());
}

Console.WriteLine("FIM DE JOGO");
