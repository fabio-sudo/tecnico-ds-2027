using AT04_JogosEscolares_solucao.Atletas;

namespace AT04_JogosEscolares_solucao.Delegacoes
{
    public class Delegacao
    {
        public string Escola { get; private set; }
        public List<Atleta> Atletas { get; private set; }

        public Delegacao(string escola)
        {
            Escola = escola;
            Atletas = new List<Atleta>();
        }

        public void Inscrever(Atleta atleta)
        {
            Atletas.Add(atleta);
        }

        public int ContarMedalhas()
        {
            int total = 0;

            foreach (Atleta atleta in Atletas)
            {
                total = total + atleta.Medalhas;
            }

            return total;
        }
    }
}
