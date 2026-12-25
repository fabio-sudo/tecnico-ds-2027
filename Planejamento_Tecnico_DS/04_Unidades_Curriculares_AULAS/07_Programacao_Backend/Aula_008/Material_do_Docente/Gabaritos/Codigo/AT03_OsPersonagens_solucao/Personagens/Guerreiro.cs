namespace AT03_OsPersonagens_solucao.Personagens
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
    }
}
