// Exemplo resolvido: duas fichas do mesmo modelo

Jogador ana = new Jogador();
ana.Nome = "Ana";
ana.Camisa = 10;
ana.Gols = 7;

Jogador bia = new Jogador();
bia.Nome = "Bia";
bia.Camisa = 4;
bia.Gols = 3;

ana.Gols = ana.Gols + 1;   // a Ana fez mais um gol

Console.WriteLine($"{ana.Camisa} - {ana.Nome}: {ana.Gols} gols");
Console.WriteLine($"{bia.Camisa} - {bia.Nome}: {bia.Gols} gols");

class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;
}
