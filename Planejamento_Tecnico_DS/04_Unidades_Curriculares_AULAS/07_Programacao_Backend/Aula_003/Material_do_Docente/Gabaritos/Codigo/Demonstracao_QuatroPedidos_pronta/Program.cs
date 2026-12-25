// Demonstração: quatro pedidos de camisa.

Jogador bia = new Jogador("Bia", 4, 3);
int[] pedidos = { 7, 0, 99, 100 };

for (int i = 0; i < pedidos.Length; i++)
{
    try
    {
        bia.TrocarCamisa(pedidos[i]);
        Console.WriteLine($"Pedido {pedidos[i]}: aceito");
    }
    catch (ArgumentException recusa)
    {
        Console.WriteLine($"Pedido {pedidos[i]}: RECUSADO. {recusa.Message}");
    }
}

Console.WriteLine(bia.Apresentar());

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
