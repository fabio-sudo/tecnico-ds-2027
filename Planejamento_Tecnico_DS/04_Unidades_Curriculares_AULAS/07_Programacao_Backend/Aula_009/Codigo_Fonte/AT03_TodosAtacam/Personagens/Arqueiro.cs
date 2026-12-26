namespace AT03_TodosAtacam.Personagens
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
    }
}
