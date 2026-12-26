namespace AT04_SalaDoBarril_solucao.Cenario
{
    public interface IAtingivel
    {
        string Nome { get; }
        void ReceberDano(int pontos);
    }
}
