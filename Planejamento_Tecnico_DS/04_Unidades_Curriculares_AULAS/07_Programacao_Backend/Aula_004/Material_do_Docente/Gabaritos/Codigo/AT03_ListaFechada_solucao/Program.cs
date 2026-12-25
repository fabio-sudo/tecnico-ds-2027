// AT03 - A lista fechada (prática guiada)

Jogador ana = new Jogador("Ana", 1, PosicaoEmCampo.Gol);
Jogador bia = new Jogador("Bia", 4, PosicaoEmCampo.Defesa);
Jogador caio = new Jogador("Caio", 12, PosicaoEmCampo.Gol);
Jogador duda = new Jogador("Duda", 11, PosicaoEmCampo.Ataque);
bia.MudarPosicao(PosicaoEmCampo.Lateral);

Jogador[] time = { ana, bia, caio, duda };
int noGol = 0;   // contador

for (int i = 0; i < time.Length; i++)
{
    Console.WriteLine(time[i].Apresentar());

    if (time[i].Posicao == PosicaoEmCampo.Gol)
    {
        noGol = noGol + 1;
    }
}

Console.WriteLine($"No gol: {noGol}");

enum PosicaoEmCampo
{
    Gol,
    Defesa,
    Meio,
    Ataque,
    Lateral
}

class Jogador
{
    const int CamisaMaxima = 99;

    public string Nome { get; private set; }
    public int Camisa { get; private set; }
    public PosicaoEmCampo Posicao { get; private set; }

    public Jogador(string nome, int camisa, PosicaoEmCampo posicao)
    {
        if (camisa < 1 || camisa > CamisaMaxima)
        {
            throw new ArgumentException($"Camisa inválida: {camisa}. Use de 1 a {CamisaMaxima}.");
        }

        Nome = nome;
        Camisa = camisa;
        Posicao = posicao;
    }

    public void MudarPosicao(PosicaoEmCampo nova)
    {
        Posicao = nova;
    }

    public string Apresentar()
    {
        return $"{Camisa} - {Nome}: {Posicao}";
    }
}
