namespace NP1b_CadaUmDoSeuJeito.Personagens
{
    public class Skatista : Personagem
    {
        public string Manobra { get; private set; }

        public Skatista(string nome, string manobra) : base(nome)
        {
            Manobra = manobra;
        }

        public override string Agir()
        {
            GastarEnergia(20);
            return $"acerta o {Manobra} na terceira tentativa";
        }
    }
}
