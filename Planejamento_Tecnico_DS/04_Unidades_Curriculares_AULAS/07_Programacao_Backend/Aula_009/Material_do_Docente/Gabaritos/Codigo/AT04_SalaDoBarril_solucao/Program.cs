using AT04_SalaDoBarril_solucao.Cenario;
using AT04_SalaDoBarril_solucao.Personagens;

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

Barril barril = new Barril("Barril de óleo");
Porta porta = new Porta("Porta do castelo");

List<IAtingivel> sala = new List<IAtingivel>();
sala.Add(bruna);
sala.Add(milo);
sala.Add(barril);
sala.Add(porta);

Console.WriteLine();
Console.WriteLine("A BOLA DE FOGO EXPLODE NA SALA");

foreach (IAtingivel alvo in sala)
{
    alvo.ReceberDano(45);
    Console.WriteLine($"- {alvo.Nome} levou 45 de dano");
}

Console.WriteLine($"{bruna.Nome}: {bruna.Vida} de vida");
Console.WriteLine($"{barril.Nome}: {barril.Estado}");
Console.WriteLine($"{porta.Nome}: {porta.Estado}");
