namespace Clube_ComIf_solucao.Espacos
{
    public class Pista : Espaco
    {
        public int Rampas { get; private set; }
        public int RampasSoltas { get; private set; }

        public Pista(string nome, int rampas) : base(nome)
        {
            Rampas = rampas;
        }

        public void RegistrarRampasSoltas(int soltas)
        {
            RampasSoltas = soltas;
        }

        public override string Conferir()
        {
            if (RampasSoltas > 0)
            {
                return $"INTERDITADA: {RampasSoltas} de {Rampas} rampas soltas";
            }
            else
            {
                return $"Tudo certo: {Rampas} rampas firmes";
            }
        }
    }
}
