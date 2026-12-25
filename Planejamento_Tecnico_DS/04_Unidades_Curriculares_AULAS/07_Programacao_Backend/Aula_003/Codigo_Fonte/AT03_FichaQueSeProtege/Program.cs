// AT03 - A ficha que se protege (prática guiada)

Jogador ana = new Jogador("Ana", 10, 7);
Jogador bia = new Jogador("Bia", 4, 3);

ana.MarcarGol();
bia.MarcarGol();
ana.Gols = -5;
bia.TrocarCamisa(0);

Console.WriteLine(ana.Apresentar());
Console.WriteLine(bia.Apresentar());

class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;

    public Jogador(string nome, int camisa, int gols)
    {
        Nome = nome;
        Camisa = camisa;
        Gols = gols;
    }

    public void MarcarGol()
    {
        Gols = Gols + 1;
    }

    public void TrocarCamisa(int nova)
    {
        Camisa = nova;
    }

    public string Apresentar()
    {
        return $"{Camisa} - {Nome}: {Gols} gols";
    }
}
