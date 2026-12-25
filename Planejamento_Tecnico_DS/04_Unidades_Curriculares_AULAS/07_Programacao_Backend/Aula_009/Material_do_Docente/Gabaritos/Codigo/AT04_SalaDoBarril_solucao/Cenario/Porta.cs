namespace AT04_SalaDoBarril_solucao.Cenario
{
    public class Porta : IAtingivel
    {
        public string Nome { get; private set; }
        public string Estado { get; private set; }

        public Porta(string nome)
        {
            Nome = nome;
            Estado = "trancada";
        }

        public void ReceberDano(int pontos)
        {
            Estado = "arrombada";
        }
    }
}
