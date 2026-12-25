// AT03 - A lista fechada (prática guiada)

Jogador ana = new Jogador("Ana", 1, "Gol");
Jogador bia = new Jogador("Bia", 4, "Defesa");
Jogador caio = new Jogador("Caio", 12, "gol");
Jogador duda = new Jogador("Duda", 11, "Ataque");

Jogador[] time = { ana, bia, caio, duda };
int noGol = 0;   // contador

for (int i = 0; i < time.Length; i++)
{
    Console.WriteLine(time[i].Apresentar());

    if (time[i].Posicao == "Gol")
    {
        noGol = noGol + 1;
    }
}

Console.WriteLine($"No gol: {noGol}");

class Jogador
{
    const int CamisaMaxima = 99;

    public string Nome { get; private set; }
    public int Camisa { get; private set; }
    public string Posicao { get; private set; }

    public Jogador(string nome, int camisa, string posicao)
    {
        if (camisa < 1 || camisa > CamisaMaxima)
        {
            throw new ArgumentException($"Camisa inválida: {camisa}. Use de 1 a {CamisaMaxima}.");
        }

        Nome = nome;
        Camisa = camisa;
        Posicao = posicao;
    }

    public void MudarPosicao(string nova)
    {
        Posicao = nova;
    }

    public string Apresentar()
    {
        return $"{Camisa} - {Nome}: {Posicao}";
    }
}
