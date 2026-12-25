// AT01 - A mochila do personagem, agora numa lista

List<string> mochila = new List<string>();   // nasce vazia
mochila.Add("Poção");
mochila.Add("Escudo");
mochila.Add("Mapa");
mochila.Add("Chave");   // achou uma chave

Console.WriteLine("MOCHILA");

foreach (string item in mochila)
{
    Console.WriteLine($"- {item}");
}

Console.WriteLine($"Itens: {mochila.Count}");
