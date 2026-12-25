using AT03_OsPersonagens_solucao.Personagens;

// AT03 - Os personagens do jogo

Guerreiro bruna = new Guerreiro("Bruna");
Mago milo = new Mago("Milo");
Arqueiro nina = new Arqueiro("Nina");

bruna.UsarEscudo();
bruna.ReceberDano(130);
milo.LancarMagia();
milo.ReceberDano(130);
nina.Atirar();
nina.ReceberDano(45);

Console.WriteLine($"{bruna.Nome}: {bruna.Vida} de vida, {bruna.Escudos} escudo(s)");
Console.WriteLine($"{milo.Nome}: {milo.Vida} de vida, {milo.Mana} de mana");
Console.WriteLine($"{nina.Nome}: {nina.Vida} de vida, {nina.Flechas} flecha(s)");

List<Personagem> grupo = new List<Personagem>();
grupo.Add(bruna);
grupo.Add(milo);
grupo.Add(nina);

Console.WriteLine("O GRUPO");

foreach (Personagem personagem in grupo)
{
    Console.WriteLine($"- {personagem.Nome}: {personagem.Vida} de vida");
}
