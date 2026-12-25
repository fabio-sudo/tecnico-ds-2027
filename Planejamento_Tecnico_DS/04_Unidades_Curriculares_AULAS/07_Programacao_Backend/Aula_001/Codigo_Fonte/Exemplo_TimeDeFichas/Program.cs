// Exemplo resolvido: um vetor de fichas

Jogador ana = new Jogador();
ana.Nome = "Ana";
ana.Camisa = 10;
ana.Gols = 7;

Jogador bia = new Jogador();
bia.Nome = "Bia";
bia.Camisa = 4;
bia.Gols = 3;

Jogador caio = new Jogador();
caio.Nome = "Caio";
caio.Camisa = 8;
caio.Gols = 5;

Jogador duda = new Jogador();
duda.Nome = "Duda";
duda.Camisa = 11;
duda.Gols = 9;

Jogador[] time = { ana, bia, caio, duda };   // um vetor só: de fichas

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
