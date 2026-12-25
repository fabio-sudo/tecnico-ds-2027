namespace AT01_GuerreiroEMago.Personagens
{
    public class Guerreiro
    {
        public string Nome { get; private set; }
        public int Vida { get; private set; }
        public int Escudos { get; private set; }

        public Guerreiro(string nome)
        {
            Nome = nome;
            Vida = 100;
            Escudos = 3;
        }

        public void ReceberDano(int pontos)
        {
            Vida = Vida - pontos;

            if (Vida < 0)
            {
                Vida = 0;
            }
        }

        public void UsarEscudo()
        {
            Escudos = Escudos - 1;
        }
    }
}
