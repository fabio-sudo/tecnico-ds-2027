// AT03 - A ficha do jogador (prática guiada)

Jogador ana = new Jogador();
ana.Nome = "Ana";
ana.Camisa = 10;
ana.Gols = 7;
ana.Posicao = "atacante";

Jogador bia = new Jogador();
bia.Nome = "Bia";
bia.Camisa = 4;
bia.Gols = 3;
bia.Posicao = "goleira";

ana.Gols = ana.Gols + 1;   // gol da Ana

Console.WriteLine($"{ana.Camisa} - {ana.Nome}: {ana.Gols} gols, {ana.Posicao}");
Console.WriteLine($"{bia.Camisa} - {bia.Nome}: {bia.Gols} gols, {bia.Posicao}");

class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;
    public string Posicao = "";
}
