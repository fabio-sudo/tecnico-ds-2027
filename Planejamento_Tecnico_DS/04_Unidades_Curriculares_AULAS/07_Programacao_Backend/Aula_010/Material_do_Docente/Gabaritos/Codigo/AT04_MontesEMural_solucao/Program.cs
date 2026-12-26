using AT04_MontesEMural_solucao.Jogadores;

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

List<Jogador> artilheiros = campeonato
    .Where(jogador => jogador.Gols > 3)
    .OrderByDescending(jogador => jogador.Gols)
    .ToList();

Console.WriteLine();
Console.WriteLine("ARTILHEIROS");

foreach (Jogador jogador in artilheiros)
{
    Console.WriteLine($"{jogador.Nome,-8}{jogador.Gols} gols");
}

Console.WriteLine($"Continuam na lista: {campeonato.Count}");

int semGol = campeonato.Count(jogador => jogador.Gols == 0);
int gols = campeonato.Sum(jogador => jogador.Gols);

Console.WriteLine();
Console.WriteLine($"Sem gol: {semGol}");
Console.WriteLine($"Gols no campeonato: {gols}");

int verdes = campeonato.Count(jogador => jogador.Time == "Verde" && jogador.Gols > 0);

Console.WriteLine($"Do time Verde, com gol: {verdes}");

List<Jogador> faltosos = campeonato
    .Where(jogador => jogador.Faltas > 2)
    .OrderByDescending(jogador => jogador.Faltas)
    .ToList();

Console.WriteLine();
Console.WriteLine("MAIS DE DUAS FALTAS");

foreach (Jogador jogador in faltosos)
{
    Console.WriteLine($"{jogador.Nome,-8}{jogador.Faltas} faltas");
}

Console.WriteLine();
Console.WriteLine("GOLS POR TIME");

foreach (var monte in campeonato.GroupBy(jogador => jogador.Time))
{
    Console.WriteLine($"{monte.Key,-10}{monte.Sum(jogador => jogador.Gols)} gols, {monte.Count(jogador => jogador.Gols > 0)} fizeram gol");
}

var mural = campeonato
    .Where(jogador => jogador.Gols > 3)
    .OrderByDescending(jogador => jogador.Gols)
    .Select(jogador => new { jogador.Nome, Saldo = jogador.Gols - jogador.Faltas })
    .ToList();

Console.WriteLine();
Console.WriteLine("MURAL DA QUADRA");

foreach (var linha in mural)
{
    Console.WriteLine($"{linha.Nome}: {linha.Saldo}");
}
