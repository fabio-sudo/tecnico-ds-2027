// AT03 - A ficha que se protege (prática guiada)

Jogador ana = new Jogador("Ana", 10, 7);
Jogador bia = new Jogador("Bia", 4, 3);

ana.MarcarGol();
bia.MarcarGol();
bia.TrocarCamisa(7);

Console.WriteLine(ana.Apresentar());
Console.WriteLine(bia.Apresentar());

class Jogador
{
    const int CamisaMaxima = 99;

    public string Nome { get; private set; }
    public int Camisa { get; private set; }
    public int Gols { get; private set; }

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
        if (nova < 1 || nova > CamisaMaxima)
        {
            throw new ArgumentException($"A camisa vai de 1 a {CamisaMaxima}.");
        }

        Camisa = nova;
    }

    public string Apresentar()
    {
        return $"{Camisa} - {Nome}: {Gols} gols";
    }
}
