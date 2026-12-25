namespace NP1b_CadaUmDoSeuJeito_exemplo.Personagens
{
    public abstract class Personagem
    {
        public string Nome { get; private set; }
        public int Energia { get; private set; }   // de 0 a 100

        public Personagem(string nome)
        {
            Nome = nome;
            Energia = 100;
        }

        public void GastarEnergia(int pontos)
        {
            Energia = Energia - pontos;

            if (Energia < 0)
            {
                Energia = 0;
            }
        }

        public abstract string Agir();   // cada um do seu jeito
    }
}
