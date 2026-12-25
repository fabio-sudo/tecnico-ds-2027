namespace AT04_SalaDoBarril_solucao.Personagens
{
    public class Guerreiro : Personagem
    {
        public int Escudos { get; private set; }

        public Guerreiro(string nome) : base(nome)
        {
            Escudos = 3;
        }

        public void UsarEscudo()
        {
            Escudos = Escudos - 1;
        }

        public override string Atacar()
        {
            return "golpe de espada, 30 de dano";
        }
    }
}
