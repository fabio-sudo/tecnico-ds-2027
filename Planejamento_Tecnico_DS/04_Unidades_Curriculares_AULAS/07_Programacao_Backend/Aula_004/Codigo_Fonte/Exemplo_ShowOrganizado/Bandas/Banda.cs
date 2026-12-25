namespace Exemplo_ShowOrganizado.Bandas
{
    public class Banda
    {
        public string Nome { get; private set; }
        public string Estilo { get; private set; }

        public Banda(string nome, string estilo)
        {
            Nome = nome;
            Estilo = estilo;
        }
    }
}
