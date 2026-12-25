namespace AT04_SalaDoBarril_solucao.Personagens
{
    public class Arqueiro : Personagem
    {
        public int Flechas { get; private set; }

        public Arqueiro(string nome) : base(nome)
        {
            Flechas = 10;
        }

        public void Atirar()
        {
            Flechas = Flechas - 1;
        }

        public override string Atacar()
        {
            Atirar();
            return "flecha certeira, 20 de dano";
        }
    }
}
