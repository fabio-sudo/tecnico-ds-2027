namespace ApiDoCampeonato.Modelos
{
    // Uma partida do campeonato, com o placar
    public class Partida
    {
        public int Id { get; private set; }
        public string Casa { get; private set; }
        public int GolsDaCasa { get; private set; }
        public string Visitante { get; private set; }
        public int GolsDoVisitante { get; private set; }

        public Partida(int id, string casa, int golsDaCasa, string visitante, int golsDoVisitante)
        {
            Id = id;
            Casa = casa;
            GolsDaCasa = golsDaCasa;
            Visitante = visitante;
            GolsDoVisitante = golsDoVisitante;
        }
    }
}
