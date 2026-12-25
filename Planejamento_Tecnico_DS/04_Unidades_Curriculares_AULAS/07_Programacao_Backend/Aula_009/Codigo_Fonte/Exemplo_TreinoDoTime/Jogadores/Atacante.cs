namespace Exemplo_TreinoDoTime.Jogadores
{
    public class Atacante : Jogador
    {
        public int Chutes { get; private set; }   // quantos chutes por treino

        public Atacante(string nome, int chutes) : base(nome)
        {
            Chutes = chutes;
        }

        public override string Treinar()
        {
            return $"chuta {Chutes} vezes a gol";
        }
    }
}
