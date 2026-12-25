using Exemplo_TreinoDoTime.Jogadores;

// Exemplo: um pedido só, "treinem!", e cada um treina do seu jeito

List<Jogador> time = new List<Jogador>();
time.Add(new Goleiro("Caio"));
time.Add(new Zagueiro("Duda"));
time.Add(new Atacante("Bia", 40));
time.Add(new Atacante("Rafa", 25));

Console.WriteLine("TREINEM!");

foreach (Jogador jogador in time)
{
    Console.WriteLine($"- {jogador.Nome} {jogador.Treinar()}");
}
