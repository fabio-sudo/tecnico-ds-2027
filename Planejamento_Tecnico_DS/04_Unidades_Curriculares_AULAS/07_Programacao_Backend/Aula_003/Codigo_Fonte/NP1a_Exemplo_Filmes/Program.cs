// BE-NP1a - Exemplo com o tema filmes: duas classes protegidas

Filme viagem = new Filme("A viagem", 110);
Filme robo = new Filme("O robô da escola", 95);
Amigo caio = new Amigo("Caio");

viagem.Avaliar(9);
robo.Avaliar(7);

caio.Emprestar();
caio.Emprestar();
caio.Devolver();

Console.WriteLine(viagem.Apresentar());
Console.WriteLine(robo.Apresentar());
Console.WriteLine(caio.Apresentar());

class Filme
{
    const int NotaMaxima = 10;

    public string Titulo { get; private set; }
    public int Minutos { get; private set; }
    public int Nota { get; private set; }

    public Filme(string titulo, int minutos)
    {
        if (minutos < 1)
        {
            throw new ArgumentException($"Duração inválida: {minutos}. Use 1 minuto ou mais.");
        }

        Titulo = titulo;
        Minutos = minutos;
    }

    public void Avaliar(int nota)
    {
        if (nota < 0 || nota > NotaMaxima)
        {
            throw new ArgumentException($"Nota inválida: {nota}. Use de 0 a {NotaMaxima}.");
        }

        Nota = nota;
    }

    public string Apresentar()
    {
        return $"{Titulo} ({Minutos} min): nota {Nota}";
    }
}

class Amigo
{
    public string Nome { get; private set; }
    public int FilmesEmprestados { get; private set; }

    public Amigo(string nome)
    {
        Nome = nome;
    }

    public void Emprestar()
    {
        FilmesEmprestados = FilmesEmprestados + 1;
    }

    public void Devolver()
    {
        if (FilmesEmprestados == 0)
        {
            throw new ArgumentException($"{Nome} não está com nenhum filme.");
        }

        FilmesEmprestados = FilmesEmprestados - 1;
    }

    public string Apresentar()
    {
        return $"{Nome}: {FilmesEmprestados} filme(s) para devolver";
    }
}
