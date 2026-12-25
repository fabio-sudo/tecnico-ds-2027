namespace AT06_SeriesParaAssistir_solucao.Series
{
    public class Episodio
    {
        public string Titulo { get; private set; }
        public int Minutos { get; private set; }

        public Episodio(string titulo, int minutos)
        {
            Titulo = titulo;
            Minutos = minutos;
        }
    }
}
