namespace AT03_OsPersonagens_solucao.Personagens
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
    }
}
