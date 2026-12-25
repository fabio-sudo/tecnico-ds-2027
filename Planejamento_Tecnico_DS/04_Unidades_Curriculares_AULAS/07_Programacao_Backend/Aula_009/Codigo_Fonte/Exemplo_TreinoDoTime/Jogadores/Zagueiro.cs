namespace Exemplo_TreinoDoTime.Jogadores
{
    public class Zagueiro : Jogador
    {
        public Zagueiro(string nome) : base(nome)
        {
        }

        public override string Treinar()
        {
            return "cabeceia 25 bolas para longe";
        }
    }
}
