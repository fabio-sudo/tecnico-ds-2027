namespace AT04_SalaDeEsportes.Materiais
{
    public class Material
    {
        public int Id { get; set; }
        public string Nome { get; set; } = "";
        public string Esporte { get; set; } = "";
        public int Armario { get; set; }
        public int Quantidade { get; set; }
    }
}
