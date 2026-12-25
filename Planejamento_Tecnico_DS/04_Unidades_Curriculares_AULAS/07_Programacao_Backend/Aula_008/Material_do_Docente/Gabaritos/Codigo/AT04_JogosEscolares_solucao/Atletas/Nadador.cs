namespace AT04_JogosEscolares_solucao.Atletas
{
    public class Nadador : Atleta
    {
        public string Estilo { get; private set; }

        public Nadador(string nome, string estilo) : base(nome)
        {
            Estilo = estilo;
        }
    }
}
