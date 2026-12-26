namespace NP1b_CadaUmDoSeuJeito_exemplo.Personagens
{
    public class Roadie : Personagem
    {
        public int Cabos { get; private set; }

        public Roadie(string nome, int cabos) : base(nome)
        {
            Cabos = cabos;
        }

        public override string Agir()
        {
            GastarEnergia(10);
            return $"confere os {Cabos} cabos do palco";
        }
    }
}
