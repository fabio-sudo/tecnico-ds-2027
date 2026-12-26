using AT03_TodosAtacam_solucao.Personagens;

// AT03 - Todos atacam, cada um do seu jeito

Guerreiro bruna = new Guerreiro("Bruna");
Mago milo = new Mago("Milo");
Arqueiro nina = new Arqueiro("Nina");
Curandeiro lia = new Curandeiro("Lia");

List<Personagem> grupo = new List<Personagem>();
grupo.Add(bruna);
grupo.Add(milo);
grupo.Add(nina);
grupo.Add(lia);

Console.WriteLine("O GRUPO ATACA");

foreach (Personagem personagem in grupo)
{
    Console.WriteLine($"- {personagem.Nome}: {personagem.Atacar()}");
}
