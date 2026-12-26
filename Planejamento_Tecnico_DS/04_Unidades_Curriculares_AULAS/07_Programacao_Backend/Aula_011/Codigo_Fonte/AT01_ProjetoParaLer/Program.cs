using AT01_ProjetoParaLer.Personagens;

// AT01 - Um projeto para ler (tema: a cozinha)

List<Personagem> elenco = new List<Personagem>();
elenco.Add(new Chef("Ivo", "moqueca"));
elenco.Add(new Confeiteira("Lina", 4));
elenco.Add(new Garcom("Beto", 6));

Console.WriteLine("HORA DE AGIR");

foreach (Personagem personagem in elenco)
{
    Console.WriteLine($"- {personagem.Nome} {personagem.Agir()}");
}

Console.WriteLine();
Console.WriteLine("ENERGIA QUE SOBROU");

foreach (Personagem personagem in elenco)
{
    Console.WriteLine($"- {personagem.Nome}: {personagem.Energia}");
}
