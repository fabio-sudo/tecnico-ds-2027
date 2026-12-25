namespace AT04_JogosEscolares_solucao.Atletas
{
    public class Corredor : Atleta
    {
        public int Metros { get; private set; }

        public Corredor(string nome, int metros) : base(nome)
        {
            Metros = metros;
        }
    }
}
