namespace AT04_FaseDoChefe.Chefes
{
    public class Chefe
    {
        const int VidaMaxima = 100;

        public string Nome { get; private set; }
        public int Vida { get; private set; }

        public Chefe(string nome)
        {
            Nome = nome;
            Vida = VidaMaxima;
        }

        public void LevarGolpe(int dano)
        {
            if (dano < 1 || dano > VidaMaxima)
            {
                throw new ArgumentException($"Dano inválido: {dano}. Use de 1 a {VidaMaxima}.");
            }

            Vida = Vida - dano;

            if (Vida < 0)
            {
                Vida = 0;
            }
        }
    }
}
