namespace AT03_DuasPortas.Campeonato
{
    public class Time
    {
        public int Id { get; set; }
        public string Nome { get; set; } = "";
        public int Pontos { get; set; }
        public bool Inscrito { get; set; }
        public List<string> Cores { get; set; } = new List<string>();
    }
}
