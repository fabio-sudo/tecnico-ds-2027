// Exemplo resolvido: a ficha que já nasce preenchida

Jogador ana = new Jogador("Ana", 10, 7);
Jogador bia = new Jogador("Bia", 4, 3);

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

    public string Apresentar()
    {
        return $"{Camisa} - {Nome}: {Gols} gols";
    }
}
