namespace AT04_SalaDoBarril_solucao.Cenario
{
    public class Barril : IAtingivel
    {
        public string Nome { get; private set; }
        public string Estado { get; private set; }

        public Barril(string nome)
        {
            Nome = nome;
            Estado = "inteiro";
        }

        public void ReceberDano(int pontos)
        {
            Estado = "em pedaços";
        }
    }
}
