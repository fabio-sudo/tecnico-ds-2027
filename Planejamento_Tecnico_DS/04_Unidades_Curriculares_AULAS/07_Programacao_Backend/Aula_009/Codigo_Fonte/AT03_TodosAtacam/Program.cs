using AT03_TodosAtacam.Personagens;

// AT03 - Todos atacam, cada um do seu jeito

Guerreiro bruna = new Guerreiro("Bruna");
Mago milo = new Mago("Milo");
Arqueiro nina = new Arqueiro("Nina");

List<Personagem> grupo = new List<Personagem>();
grupo.Add(bruna);
grupo.Add(milo);
grupo.Add(nina);

Console.WriteLine("O GRUPO ATACA");

foreach (Personagem personagem in grupo)
{
    Console.WriteLine($"- {personagem.Nome}");
}
