namespace Clube_ParaDesenhar.Times
{
    public class Time
    {
        public string Nome { get; private set; }
        public List<Jogador> Jogadores { get; private set; }

        public Time(string nome)
        {
            Nome = nome;
            Jogadores = new List<Jogador>();   // nasce vazia
        }

        public void Incluir(Jogador jogador)
        {
            Jogadores.Add(jogador);   // o jogador já existia
        }
    }
}
