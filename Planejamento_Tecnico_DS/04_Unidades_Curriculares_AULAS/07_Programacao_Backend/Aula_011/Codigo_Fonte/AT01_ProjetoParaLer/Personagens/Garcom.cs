namespace AT01_ProjetoParaLer.Personagens
{
    public class Garcom : Personagem
    {
        public int Mesas { get; private set; }

        public Garcom(string nome, int mesas) : base(nome)
        {
            Mesas = mesas;
        }

        public override string Agir()
        {
            GastarEnergia(40);
            Mesas = Mesas - 1;
            return $"atende uma mesa: faltam {Mesas}";
        }
    }
}
