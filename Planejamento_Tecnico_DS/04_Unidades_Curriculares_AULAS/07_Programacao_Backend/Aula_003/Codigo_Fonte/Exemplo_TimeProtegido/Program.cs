// Exemplo resolvido: um time em que ninguém escreve um absurdo (modelo para o desafio)

Jogador ana = new Jogador("Ana", 10, 7);
Jogador bia = new Jogador("Bia", 4, 3);
Jogador caio = new Jogador("Caio", 8, 5);
Jogador duda = new Jogador("Duda", 11, 9);

ana.MarcarGol();
bia.TrocarCamisa(7);

Jogador[] time = { ana, bia, caio, duda };

for (int i = 0; i < time.Length; i++)
{
    Console.WriteLine(time[i].Apresentar());
}

class Jogador
{
    const int CamisaMaxima = 99;

    public string Nome { get; private set; }
    public int Camisa { get; private set; }
    public int Gols { get; private set; }

    public Jogador(string nome, int camisa, int gols)
    {
        Nome = nome;
        TrocarCamisa(camisa);   // a mesma porta, a mesma regra
        Gols = gols;
    }

    public void MarcarGol()
    {
        Gols = Gols + 1;
    }

    public void TrocarCamisa(int nova)
    {
        if (nova < 1 || nova > CamisaMaxima)
        {
            throw new ArgumentException($"A camisa vai de 1 a {CamisaMaxima}.");
        }

        Camisa = nova;
    }

    public string Apresentar()
    {
        return $"{Camisa} - {Nome}: {Gols} gols";
    }
}
