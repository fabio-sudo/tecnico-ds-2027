// AT01 - Um método de Lógica, longe da ficha

Jogador ana = new Jogador();
ana.Nome = "Ana";
ana.Camisa = 10;
ana.Gols = 7;

Jogador bia = new Jogador();
bia.Nome = "Bia";
bia.Camisa = 4;
bia.Gols = 3;

ana.Gols = SomarGol(ana.Gols);
ana.Gols = SomarGol(ana.Gols);
bia.Gols = SomarGol(bia.Gols);

Console.WriteLine($"{ana.Camisa} - {ana.Nome}: {ana.Gols} gols");
Console.WriteLine($"{bia.Camisa} - {bia.Nome}: {bia.Gols} gols");

int SomarGol(int gols)
{
    return gols + 1;
}

class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;
}
