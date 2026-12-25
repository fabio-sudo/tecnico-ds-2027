using AT04_Campeonato.Times;

namespace AT04_Campeonato.Partidas
{
    public class Partida
    {
        public string Nome { get; private set; }
        // passo 1: a lista dos gols

        public Partida(string nome)
        {
            Nome = nome;
            // passo 2: a lista nasce vazia
        }

        // passo 3: o método RegistrarGol
    }
}
