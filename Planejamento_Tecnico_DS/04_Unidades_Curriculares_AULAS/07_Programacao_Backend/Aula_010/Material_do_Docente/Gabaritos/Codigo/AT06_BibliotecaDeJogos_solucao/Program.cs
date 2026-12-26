using AT06_BibliotecaDeJogos_solucao.Jogos;

// AT06 - A biblioteca de jogos (complementar)
// Cada linha tem o título, o gênero, as horas jogadas e se já foi zerado.

List<Jogo> biblioteca = new List<Jogo>();
biblioteca.Add(new Jogo("Reino de Barro", "aventura", 42, true));
biblioteca.Add(new Jogo("Placar Final", "esporte", 65, false));
biblioteca.Add(new Jogo("Curva Molhada", "corrida", 18, false));
biblioteca.Add(new Jogo("Torre dos Ecos", "aventura", 27, false));
biblioteca.Add(new Jogo("Quadra 9", "esporte", 12, true));
biblioteca.Add(new Jogo("Ponte de Papel", "quebra-cabeça", 6, true));
biblioteca.Add(new Jogo("Rali do Sertão", "corrida", 33, true));
biblioteca.Add(new Jogo("Farol Azul", "aventura", 3, false));

Console.WriteLine($"Jogos: {biblioteca.Count}");

List<Jogo> porZerar = biblioteca.Where(jogo => jogo.Zerado == false).ToList();

Console.WriteLine();
Console.WriteLine("FALTA ZERAR");

foreach (Jogo jogo in porZerar)
{
    Console.WriteLine($"- {jogo.Titulo}");
}

Console.WriteLine();
Console.WriteLine($"Horas jogadas: {biblioteca.Sum(jogo => jogo.Horas)}");

Console.WriteLine();
Console.WriteLine("HORAS POR GÊNERO");

foreach (var monte in biblioteca.GroupBy(jogo => jogo.Genero))
{
    Console.WriteLine($"{monte.Key,-15}{monte.Sum(jogo => jogo.Horas)} h");
}

var podio = biblioteca
    .OrderByDescending(jogo => jogo.Horas)
    .Select(jogo => new { jogo.Titulo, jogo.Horas })
    .Take(3)
    .ToList();

Console.WriteLine();
Console.WriteLine("OS TRÊS MAIS JOGADOS");

foreach (var linha in podio)
{
    Console.WriteLine($"{linha.Titulo}: {linha.Horas} h");
}
