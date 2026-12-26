namespace Clube_CodigoSujo_solucao.Inscricoes
{
    public class Inscricao
    {
        public string Pessoa { get; private set; }
        public string Modalidade { get; private set; }

        public Inscricao(string pessoa, string modalidade)
        {
            Pessoa = pessoa;
            Modalidade = modalidade;
        }
    }
}
