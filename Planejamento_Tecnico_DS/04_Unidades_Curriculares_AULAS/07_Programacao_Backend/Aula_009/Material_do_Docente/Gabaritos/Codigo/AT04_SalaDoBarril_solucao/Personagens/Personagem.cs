using AT04_SalaDoBarril_solucao.Cenario;

namespace AT04_SalaDoBarril_solucao.Personagens
{
    public abstract class Personagem : IAtingivel
    {
        public string Nome { get; private set; }
        public int Vida { get; private set; }

        public Personagem(string nome)
        {
            Nome = nome;
            Vida = 100;
        }

        public void ReceberDano(int pontos)
        {
            Vida = Vida - pontos;

            if (Vida < 0)
            {
                Vida = 0;
            }
        }

        public abstract string Atacar();
    }
}
