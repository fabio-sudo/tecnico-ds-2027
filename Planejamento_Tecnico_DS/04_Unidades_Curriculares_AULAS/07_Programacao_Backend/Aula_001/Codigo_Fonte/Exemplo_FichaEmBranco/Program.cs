// Exemplo resolvido: o que há numa ficha nova, antes e depois de preencher

Jogador novo = new Jogador();
Console.WriteLine($"Nome: [{novo.Nome}] Camisa: {novo.Camisa} Gols: {novo.Gols}");

novo.Nome = "Caio";
novo.Camisa = 8;
novo.Gols = 5;
Console.WriteLine($"Nome: [{novo.Nome}] Camisa: {novo.Camisa} Gols: {novo.Gols}");

class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;
}
