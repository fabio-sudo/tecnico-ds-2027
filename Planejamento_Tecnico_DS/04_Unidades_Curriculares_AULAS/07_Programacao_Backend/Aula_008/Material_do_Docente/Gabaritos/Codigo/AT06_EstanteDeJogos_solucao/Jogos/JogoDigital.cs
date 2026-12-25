namespace AT06_EstanteDeJogos_solucao.Jogos
{
    public class JogoDigital : Jogo
    {
        public int TamanhoEmGb { get; private set; }

        public JogoDigital(string titulo, int tamanho) : base(titulo)
        {
            TamanhoEmGb = tamanho;
        }
    }
}
