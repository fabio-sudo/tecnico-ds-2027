namespace AT03_TimeDaEscola_solucao.Times
{
    public class Time
    {
        public string Nome { get; private set; }
        public List<Jogador> Elenco { get; private set; }

        public Time(string nome)
        {
            Nome = nome;
            Elenco = new List<Jogador>();   // nasce vazia
        }

        public void Convocar(Jogador jogador)
        {
            Elenco.Add(jogador);   // o jogador já existia
        }
    }
}
