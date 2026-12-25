namespace AT06_ReservaDaQuadra_solucao.Quadras
{
    public class Quadra
    {
        public string Nome { get; private set; }
        public string Esporte { get; private set; }

        public Quadra(string nome, string esporte)
        {
            Nome = nome;
            Esporte = esporte;
        }
    }
}
