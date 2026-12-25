// AT01 - A mochila do personagem

// a mochila tem lugar para 3 itens
string[] mochila = new string[3];
mochila[0] = "Poção";
mochila[1] = "Escudo";
mochila[2] = "Mapa";

Console.WriteLine("MOCHILA");

for (int i = 0; i < mochila.Length; i++)
{
    Console.WriteLine($"- {mochila[i]}");
}

Console.WriteLine($"Itens: {mochila.Length}");
