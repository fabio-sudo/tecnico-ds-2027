// Exemplo resolvido: um vetor de fichas prontas, que sabem fazer (modelo para o desafio)

Jogador ana = new Jogador("Ana", 10, 7);
Jogador bia = new Jogador("Bia", 4, 3);
Jogador caio = new Jogador("Caio", 8, 5);
Jogador duda = new Jogador("Duda", 11, 9);

ana.MarcarGol();
ana.MarcarGol();

Jogador[] time = { ana, bia, caio, duda };
int total = 0;   // acumulador

for (int i = 0; i < time.Length; i++)
{
    Console.WriteLine(time[i].Apresentar());
    total = total + time[i].Gols;
}

Console.WriteLine($"Total: {total} gols");

class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;

    public Jogador(string nome, int camisa, int gols)
    {
        Nome = nome;
        Camisa = camisa;
        Gols = gols;
    }

    public void MarcarGol()
    {
        Gols = Gols + 1;
    }

    public string Apresentar()
    {
        return $"{Camisa} - {Nome}: {Gols} gols";
    }
}
