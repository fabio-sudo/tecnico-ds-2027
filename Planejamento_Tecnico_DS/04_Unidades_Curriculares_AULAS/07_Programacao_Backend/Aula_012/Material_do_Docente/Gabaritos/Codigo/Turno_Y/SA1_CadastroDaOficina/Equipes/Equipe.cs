namespace SA1_CadastroDaOficina.Equipes
{
    public class Equipe
    {
        public string Nome { get; private set; }
        public List<Tecnico> Tecnicos { get; private set; }

        public Equipe(string nome)
        {
            Nome = nome;
            Tecnicos = new List<Tecnico>();   // nasce vazia
        }

        public void Incluir(Tecnico tecnico)
        {
            Tecnicos.Add(tecnico);   // o técnico já existia
        }
    }
}
