using AT03_OsPersonagens.Personagens;

// AT03 - Os personagens do jogo

Guerreiro bruna = new Guerreiro("Bruna");
Mago milo = new Mago("Milo");

bruna.UsarEscudo();
bruna.ReceberDano(130);
milo.LancarMagia();
milo.ReceberDano(130);

Console.WriteLine($"{bruna.Nome}: {bruna.Vida} de vida, {bruna.Escudos} escudo(s)");
Console.WriteLine($"{milo.Nome}: {milo.Vida} de vida, {milo.Mana} de mana");
