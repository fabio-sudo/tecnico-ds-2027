using AT03_PerguntasDoCampeonato.Jogadores;

// AT03 - As perguntas do campeonato: as mesmas 12 cartas, agora no programa
// Cada linha tem o nome, o time, os gols e as faltas.

List<Jogador> campeonato = new List<Jogador>();
campeonato.Add(new Jogador("Bia", "Azul", 7, 1));
campeonato.Add(new Jogador("Caio", "Azul", 0, 0));
campeonato.Add(new Jogador("Duda", "Azul", 2, 5));
campeonato.Add(new Jogador("Rafa", "Azul", 4, 2));
campeonato.Add(new Jogador("Iara", "Verde", 5, 1));
campeonato.Add(new Jogador("Téo", "Verde", 1, 3));
campeonato.Add(new Jogador("Lia", "Verde", 3, 0));
campeonato.Add(new Jogador("Zeca", "Verde", 0, 2));
campeonato.Add(new Jogador("Nina", "Laranja", 6, 2));
campeonato.Add(new Jogador("Otto", "Laranja", 2, 4));
campeonato.Add(new Jogador("Gil", "Laranja", 3, 1));
campeonato.Add(new Jogador("Mel", "Laranja", 1, 0));

Console.WriteLine($"Jogadores: {campeonato.Count}");
