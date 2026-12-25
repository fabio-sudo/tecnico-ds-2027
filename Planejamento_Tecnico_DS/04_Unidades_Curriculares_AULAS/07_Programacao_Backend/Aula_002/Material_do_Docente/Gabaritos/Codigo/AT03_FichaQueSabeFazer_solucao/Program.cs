// AT03 - A ficha que sabe fazer (prática guiada)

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
bia.TrocarCamisa(7);

Console.WriteLine(ana.Apresentar());
Console.WriteLine(bia.Apresentar());

class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;

    public void MarcarGol()
    {
        Gols = Gols + 1;
    }

    public string Apresentar()
    {
        return $"{Nome} (camisa {Camisa}): {Gols} gols";
    }

    public void TrocarCamisa(int nova)
    {
        Camisa = nova;
    }
}
