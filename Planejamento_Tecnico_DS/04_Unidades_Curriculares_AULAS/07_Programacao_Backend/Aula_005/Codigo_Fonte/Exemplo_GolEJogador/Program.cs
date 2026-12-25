// Exemplo: o gol guarda quem marcou (o código das cartas da AT02)

Jogador ana = new Jogador("Ana");
Jogador bia = new Jogador("Bia");

Gol primeiro = new Gol(12, ana);
ana.MarcarGol();
Gol segundo = new Gol(77, ana);
ana.MarcarGol();

Console.WriteLine(primeiro.Narrar());
Console.WriteLine(segundo.Narrar());
Console.WriteLine(ana.Apresentar());
Console.WriteLine(bia.Apresentar());

class Jogador
{
    public string Nome { get; private set; }
    public int Gols { get; private set; }

    public Jogador(string nome)
    {
        Nome = nome;
    }

    public void MarcarGol()
    {
        Gols = Gols + 1;
    }

    public string Apresentar()
    {
        return $"{Nome}: {Gols} gol(s)";
    }
}

class Gol
{
    const int MinutoMaximo = 120;

    public int Minuto { get; private set; }
    public Jogador Autor { get; private set; }

    public Gol(int minuto, Jogador autor)
    {
        if (minuto < 1 || minuto > MinutoMaximo)
        {
            throw new ArgumentException($"Minuto inválido: {minuto}. Use de 1 a {MinutoMaximo}.");
        }

        Minuto = minuto;
        Autor = autor;
    }

    public string Narrar()
    {
        return $"{Minuto} min: gol! Quem marcou: {Autor.Nome}.";
    }
}
