using Exemplo_RedeSocial.Publicacoes;

// Exemplo: a foto e o vídeo são publicações

Foto quadra = new Foto("Duda", "Treino de sábado");
Video gol = new Video("Rafa", 12);

quadra.Curtir();
quadra.Curtir();
gol.Curtir();

Console.WriteLine($"{quadra.Autor}: foto \"{quadra.Legenda}\"");
Console.WriteLine($"{gol.Autor}: vídeo de {gol.Segundos} s");

List<Publicacao> mural = new List<Publicacao>();
mural.Add(quadra);
mural.Add(gol);

Console.WriteLine("MURAL");

foreach (Publicacao publicacao in mural)
{
    Console.WriteLine($"- {publicacao.Autor}: {publicacao.Curtidas} curtida(s)");
}
