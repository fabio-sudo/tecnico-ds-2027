namespace AT01_ProjetoParaLer.Personagens
{
    public class Confeiteira : Personagem
    {
        public int Camadas { get; private set; }

        public Confeiteira(string nome, int camadas) : base(nome)
        {
            Camadas = camadas;
        }

        public override string Agir()
        {
            GastarEnergia(Camadas * 5);
            return $"monta um bolo de {Camadas} camadas";
        }
    }
}
