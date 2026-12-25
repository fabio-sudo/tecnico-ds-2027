using AT03_TimeDaEscola.Times;

// AT03 - O time da escola e a seleção (agregação)

// os jogadores existem antes dos times
Jogador bia = new Jogador("Bia", "atacante");
Jogador caio = new Jogador("Caio", "goleiro");
Jogador lia = new Jogador("Lia", "meia");
Jogador nina = new Jogador("Nina", "zagueira");

Time escola = new Time("Escola");
// passo 4: convoque a Bia, o Caio e a Lia

Time selecao = new Time("Seleção da cidade");
// passo 5: convoque a Bia e a Nina

// passo 7: a Bia se machuca aqui

List<Time> times = new List<Time>();
times.Add(escola);
times.Add(selecao);

foreach (Time time in times)
{
    Console.WriteLine(time.Nome);
    // passo 6: mostre quantos são e quem são
}
