// Exemplo resolvido: todo mundo lê, só a ficha grava

Jogador ana = new Jogador("Ana", 10, 7);
Jogador bia = new Jogador("Bia", 4, 3);

ana.MarcarGol();
bia.MarcarGol();

Console.WriteLine(ana.Gols);
Console.WriteLine(ana.Apresentar());
Console.WriteLine(bia.Apresentar());

class Jogador
{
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
        Camisa = nova;
    }

    public string Apresentar()
    {
        return $"{Camisa} - {Nome}: {Gols} gols";
    }
}
