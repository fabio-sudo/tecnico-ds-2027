namespace AT04_SalaDoBarril_solucao.Personagens
{
    public class Mago : Personagem
    {
        public int Mana { get; private set; }

        public Mago(string nome) : base(nome)
        {
            Mana = 80;
        }

        public void LancarMagia()
        {
            Mana = Mana - 20;
        }

        public override string Atacar()
        {
            LancarMagia();
            return "bola de fogo, 45 de dano";
        }
    }
}
