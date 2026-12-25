using AT04_Campeonato.Partidas;
using AT04_Campeonato.Times;

// AT04 - A partida e os gols (composição)

Jogador bia = new Jogador("Bia", "atacante");
Jogador caio = new Jogador("Caio", "goleiro");
Jogador lia = new Jogador("Lia", "meia");

Time escola = new Time("Escola");
escola.Convocar(bia);
escola.Convocar(caio);
escola.Convocar(lia);

Partida decisao = new Partida("Escola x Bairro");
// passo 4: registre os gols: 12 min, Bia; 35 min, Lia; 41 min, Bia

Console.WriteLine($"{escola.Nome}: {escola.Elenco.Count} no elenco");
Console.WriteLine(decisao.Nome);
// passo 5: mostre os gols e o total
