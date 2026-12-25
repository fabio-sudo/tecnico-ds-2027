namespace AT06_SeriesParaAssistir_solucao.Series
{
    public class Serie
    {
        public string Titulo { get; private set; }
        public List<Episodio> Episodios { get; private set; }

        public Serie(string titulo)
        {
            Titulo = titulo;
            Episodios = new List<Episodio>();
        }

        public void LancarEpisodio(string titulo, int minutos)
        {
            Episodios.Add(new Episodio(titulo, minutos));
        }

        public int CalcularMinutos()
        {
            int total = 0;

            foreach (Episodio episodio in Episodios)
            {
                total = total + episodio.Minutos;
            }

            return total;
        }
    }
}
