namespace ApiDaOficina.Modelos
{
    // Um equipamento da oficina
    public class Equipamento
    {
        public int Id { get; private set; }
        public string Nome { get; private set; }
        public string Tipo { get; private set; }
        public int Ano { get; private set; }

        public Equipamento(int id, string nome, string tipo, int ano)
        {
            Id = id;
            Nome = nome;
            Tipo = tipo;
            Ano = ano;
        }
    }
}
