namespace AT01_GuerreiroEMago.Personagens
{
    public class Mago
    {
        public string Nome { get; private set; }
        public int Vida { get; private set; }
        public int Mana { get; private set; }

        public Mago(string nome)
        {
            Nome = nome;
            Vida = 100;
            Mana = 80;
        }

        public void ReceberDano(int pontos)
        {
            Vida = Vida - pontos;
        }

        public void LancarMagia()
        {
            Mana = Mana - 20;
        }
    }
}
