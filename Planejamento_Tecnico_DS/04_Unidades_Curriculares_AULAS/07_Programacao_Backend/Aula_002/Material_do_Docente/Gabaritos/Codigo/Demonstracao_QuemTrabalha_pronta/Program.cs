// Demonstração: quem estava trabalhando?

Jogadora ana = new Jogadora("Ana", 60, 3);
Jogadora bia = new Jogadora("Bia", 45, 3);
Jogadora eva = new Jogadora("Eva", 0, 0);   // chegou hoje

Jogadora[] time = { ana, bia, eva };

for (int i = 0; i < time.Length; i++)
{
    Console.WriteLine($"{time[i].Nome}: {time[i].CalcularMedia()} pontos por jogo");
}

class Jogadora
{
    public string Nome = "";
    public int Pontos;
    public int Jogos;

    public Jogadora(string nome, int pontos, int jogos)
    {
        Nome = nome;
        Pontos = pontos;
        Jogos = jogos;
    }

    public int CalcularMedia()
    {
        if (Jogos == 0)
        {
            return 0;
        }
        else
        {
            return Pontos / Jogos;
        }
    }
}
