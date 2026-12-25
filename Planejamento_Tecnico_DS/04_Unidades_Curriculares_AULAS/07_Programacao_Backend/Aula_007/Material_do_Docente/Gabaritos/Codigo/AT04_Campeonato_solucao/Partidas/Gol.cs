using AT04_Campeonato_solucao.Times;

namespace AT04_Campeonato_solucao.Partidas
{
    public class Gol
    {
        public int Minuto { get; private set; }
        public Jogador Autor { get; private set; }

        public Gol(int minuto, Jogador autor)
        {
            if (minuto < 1 || minuto > 120)
            {
                throw new ArgumentException($"Minuto inválido: {minuto}. Use de 1 a 120.");
            }

            Minuto = minuto;
            Autor = autor;
        }
    }
}
