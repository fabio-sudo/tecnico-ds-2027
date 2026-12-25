using AT04_Campeonato_solucao.Partidas;
using AT04_Campeonato_solucao.Times;

// AT04 - A partida e os gols (composição)

Jogador bia = new Jogador("Bia", "atacante");
Jogador caio = new Jogador("Caio", "goleiro");
Jogador lia = new Jogador("Lia", "meia");

Time escola = new Time("Escola");
escola.Convocar(bia);
escola.Convocar(caio);
escola.Convocar(lia);

Partida decisao = new Partida("Escola x Bairro");
decisao.RegistrarGol(12, bia);
decisao.RegistrarGol(35, lia);
decisao.RegistrarGol(41, bia);

Console.WriteLine($"{escola.Nome}: {escola.Elenco.Count} no elenco");
Console.WriteLine(decisao.Nome);

foreach (Gol gol in decisao.Gols)
{
    Console.WriteLine($"- {gol.Minuto} min: {gol.Autor.Nome}");
}

Console.WriteLine($"Gols: {decisao.Gols.Count}");
