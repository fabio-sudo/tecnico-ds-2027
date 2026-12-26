using Clube_ParaDesenhar.Espacos;
using Clube_ParaDesenhar.Times;

// Recuperação da SA2, Parte 3 - O clube para desenhar

Quadra quadra01 = new Quadra("QUADRA-01", 12);
quadra01.AbrirHorario("18:00");
quadra01.AbrirHorario("19:00");
quadra01.RegistrarPessoas(10);

Piscina piscina01 = new Piscina("PISCINA-01", 26);
piscina01.AbrirHorario("07:00");
piscina01.RegistrarTemperatura(27);

List<Espaco> espacos = new List<Espaco>();
espacos.Add(quadra01);
espacos.Add(piscina01);

foreach (Espaco espaco in espacos)
{
    Console.WriteLine($"{espaco.Nome}: {espaco.Horarios.Count} horário(s). {espaco.Conferir()}");
}

Jogador rita = new Jogador("Rita", 7);
Jogador caio = new Jogador("Caio", 10);

Time azul = new Time("Time Azul");
azul.Incluir(rita);
azul.Incluir(caio);

Console.WriteLine($"{azul.Nome}: {azul.Jogadores.Count} jogadores");
