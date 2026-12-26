namespace SA1_CadastroDaOficina.Equipes
{
    public class Tecnico
    {
        public string Nome { get; private set; }
        public string Telefone { get; private set; }

        public Tecnico(string nome, string telefone)
        {
            Nome = nome;
            Telefone = telefone;
        }
    }
}
