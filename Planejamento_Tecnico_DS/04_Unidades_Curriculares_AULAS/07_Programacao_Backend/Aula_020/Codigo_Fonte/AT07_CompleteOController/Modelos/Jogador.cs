namespace AT07_CompleteOController.Modelos
{
    // Um jogador do campeonato
    public class Jogador
    {
        public int Id { get; private set; }
        public string Nome { get; private set; }
        public string Time { get; private set; }
        public string Posicao { get; private set; }
        public int Gols { get; private set; }

        public Jogador(int id, string nome, string time, string posicao, int gols)
        {
            Id = id;
            Nome = nome;
            Time = time;
            Posicao = posicao;
            Gols = gols;
        }
    }
}
