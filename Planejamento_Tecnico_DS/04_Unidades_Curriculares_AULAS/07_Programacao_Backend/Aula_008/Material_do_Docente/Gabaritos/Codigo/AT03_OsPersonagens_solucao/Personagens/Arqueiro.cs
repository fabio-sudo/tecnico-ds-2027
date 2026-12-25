namespace AT03_OsPersonagens_solucao.Personagens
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
