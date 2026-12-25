namespace NP1b_CadaUmDoSeuJeito_exemplo.Personagens
{
    public class Baterista : Personagem
    {
        public int Baquetas { get; private set; }

        public Baterista(string nome) : base(nome)
        {
            Baquetas = 4;
        }

        public override string Agir()
        {
            GastarEnergia(40);
            Baquetas = Baquetas - 1;
            return $"faz o solo e quebra uma baqueta: sobram {Baquetas}";
        }
    }
}
