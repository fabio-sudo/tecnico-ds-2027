// Exemplo resolvido: o método dentro da classe

Jogador ana = new Jogador();
ana.Nome = "Ana";
ana.Camisa = 10;
ana.Gols = 7;

Jogador bia = new Jogador();
bia.Nome = "Bia";
bia.Camisa = 4;
bia.Gols = 3;

ana.MarcarGol();
ana.MarcarGol();
bia.MarcarGol();

Console.WriteLine($"{ana.Camisa} - {ana.Nome}: {ana.Gols} gols");
Console.WriteLine($"{bia.Camisa} - {bia.Nome}: {bia.Gols} gols");

class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;

    public void MarcarGol()
    {
        Gols = Gols + 1;
    }
}
