using AT04_Campeonato_solucao.Times;

namespace AT04_Campeonato_solucao.Partidas
{
    public class Partida
    {
        public string Nome { get; private set; }
        public List<Gol> Gols { get; private set; }

        public Partida(string nome)
        {
            Nome = nome;
            Gols = new List<Gol>();   // nasce vazia
        }

        public void RegistrarGol(int minuto, Jogador autor)
        {
            Gols.Add(new Gol(minuto, autor));   // o gol nasce aqui dentro
        }
    }
}
