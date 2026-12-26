namespace Clube_CodigoSujo_solucao.Inscricoes
{
    public class Modalidade
    {
        public string Nome { get; private set; }
        public int Mensalidade { get; private set; }   // em reais

        public Modalidade(string nome, int mensalidade)
        {
            Nome = nome;
            Mensalidade = mensalidade;
        }
    }
}
