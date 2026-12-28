namespace AT07_CompleteOController.Modelos
{
    // Um time do campeonato
    public class Time
    {
        public int Id { get; private set; }
        public string Nome { get; private set; }
        public int Pontos { get; private set; }

        public Time(int id, string nome, int pontos)
        {
            Id = id;
            Nome = nome;
            Pontos = pontos;
        }
    }
}
