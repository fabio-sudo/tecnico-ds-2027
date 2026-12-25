using NP1b_CadaUmDoSeuJeito_exemplo.Personagens;

// BE-NP1b - Personagens: cada um do seu jeito
// O Skatista é o modelo. Troque o elenco pelos seus três personagens.

List<Personagem> elenco = new List<Personagem>();
elenco.Add(new Baterista("Gil"));
elenco.Add(new Vocalista("Mel", "Chuva no telhado"));
elenco.Add(new Roadie("Zeca", 12));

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
