namespace Exemplo_SumulaDoJogo.Jogos
{
    public class Partida
    {
        public string Nome { get; private set; }
        private List<Gol> gols = new List<Gol>();

        public Partida(string nome)
        {
            Nome = nome;
        }

        public void MarcarGol(string jogador, int minuto)
        {
            gols.Add(new Gol(jogador, minuto));
        }

        public void MostrarSumula()
        {
            Console.WriteLine(Nome);

            foreach (Gol gol in gols)
            {
                Console.WriteLine($"- {gol.Minuto} min, {gol.Jogador}");
            }
        }

        private class Gol   // a classe de dentro: só a Partida usa
        {
            public string Jogador { get; private set; }
            public int Minuto { get; private set; }

            public Gol(string jogador, int minuto)
            {
                Jogador = jogador;
                Minuto = minuto;
            }
        }
    }
}
