// Exemplo resolvido: a ficha de uma jogadora

Jogador ana = new Jogador();
ana.Nome = "Ana";
ana.Camisa = 10;
ana.Gols = 7;

Console.WriteLine($"{ana.Camisa} - {ana.Nome}: {ana.Gols} gols");

class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;
}
