using AT03_TimeDaEscola_solucao.Times;

// AT03 - O time da escola e a seleção (agregação)

// os jogadores existem antes dos times
Jogador bia = new Jogador("Bia", "atacante");
Jogador caio = new Jogador("Caio", "goleiro");
Jogador lia = new Jogador("Lia", "meia");
Jogador nina = new Jogador("Nina", "zagueira");

Time escola = new Time("Escola");
escola.Convocar(bia);
escola.Convocar(caio);
escola.Convocar(lia);

Time selecao = new Time("Seleção da cidade");
selecao.Convocar(bia);
selecao.Convocar(nina);

bia.Machucar();

List<Time> times = new List<Time>();
times.Add(escola);
times.Add(selecao);

foreach (Time time in times)
{
    Console.WriteLine($"{time.Nome}: {time.Elenco.Count} no elenco");

    foreach (Jogador jogador in time.Elenco)
    {
        Console.WriteLine($"- {jogador.Apresentar()}");
    }
}
