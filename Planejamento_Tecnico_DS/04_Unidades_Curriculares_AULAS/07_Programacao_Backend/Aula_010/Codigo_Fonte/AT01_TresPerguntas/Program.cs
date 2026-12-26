using AT01_TresPerguntas.Jogadores;

// AT01 - Três perguntas, três foreach
// O último número é o de faltas. Hoje ele não entra na conta.

List<Jogador> time = new List<Jogador>();
time.Add(new Jogador("Bia", "Azul", 7, 1));
time.Add(new Jogador("Caio", "Azul", 0, 0));
time.Add(new Jogador("Duda", "Azul", 2, 5));
time.Add(new Jogador("Rafa", "Azul", 4, 2));

// Bloco A
foreach (Jogador jogador in time)
{
    if (jogador.Gols > 3)
    {
        Console.WriteLine($"A: {jogador.Nome}");
    }
}

// Bloco B
int b = 0;

foreach (Jogador jogador in time)
{
    if (jogador.Gols == 0)
    {
        b = b + 1;
    }
}

Console.WriteLine($"B: {b}");

// Bloco C
int c = 0;

foreach (Jogador jogador in time)
{
    c = c + jogador.Gols;
}

Console.WriteLine($"C: {c}");
