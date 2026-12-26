namespace Exemplo_TreinoDoTime.Jogadores
{
    public abstract class Jogador
    {
        public string Nome { get; private set; }

        public Jogador(string nome)
        {
            Nome = nome;
        }

        public abstract string Treinar();   // todo jogador treina; cada um sabe como
    }
}
