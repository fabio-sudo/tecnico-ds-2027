// Demonstração: trocar de lugar

Jogador ana = new Jogador();
ana.Nome = "Ana";
ana.Camisa = 10;
ana.Gols = 7;

Jogador duda = new Jogador();
duda.Nome = "Duda";
duda.Camisa = 11;
duda.Gols = 9;

Jogador[] fila = { ana, duda };

for (int i = 0; i < fila.Length; i++)
{
    Console.WriteLine($"{i}: {fila[i].Nome}, {fila[i].Gols} gols");
}

class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;
}
