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

// quem tem mais gols vai para a frente: a ficha vai inteira
Jogador guardada = fila[0];
fila[0] = fila[1];
fila[1] = guardada;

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
