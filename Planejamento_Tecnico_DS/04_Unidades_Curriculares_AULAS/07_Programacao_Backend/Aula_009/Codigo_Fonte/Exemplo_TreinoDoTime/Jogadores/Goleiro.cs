namespace Exemplo_TreinoDoTime.Jogadores
{
    public class Goleiro : Jogador
    {
        public Goleiro(string nome) : base(nome)
        {
        }

        public override string Treinar()
        {
            return "defende 20 pênaltis";
        }
    }
}
