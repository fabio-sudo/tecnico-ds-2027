namespace AT04_JogosEscolares_solucao.Atletas
{
    public abstract class Atleta
    {
        public string Nome { get; private set; }
        public int Medalhas { get; private set; }

        public Atleta(string nome)
        {
            Nome = nome;
        }

        public void GanharMedalha()
        {
            Medalhas = Medalhas + 1;
        }
    }
}
