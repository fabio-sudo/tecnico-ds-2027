// Exemplo: o vetor tem três lugares, mas só duas fichas. O programa para no meio, de propósito.

Jogador ana = new Jogador();
ana.Nome = "Ana";
ana.Camisa = 10;
ana.Gols = 7;

Jogador bia = new Jogador();
bia.Nome = "Bia";
bia.Camisa = 4;
bia.Gols = 3;

Jogador[] time = new Jogador[3];   // três lugares, todos vazios
time[0] = ana;
time[1] = bia;

for (int i = 0; i < time.Length; i++)
{
    Console.WriteLine($"{time[i].Camisa} - {time[i].Nome}: {time[i].Gols} gols");
}

class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;
}
