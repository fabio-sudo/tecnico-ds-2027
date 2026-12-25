using AT06_SeriesParaAssistir_solucao.Series;

namespace AT06_SeriesParaAssistir_solucao.Listas
{
    public class ListaParaAssistir
    {
        public string Nome { get; private set; }
        public List<Serie> Series { get; private set; }

        public ListaParaAssistir(string nome)
        {
            Nome = nome;
            Series = new List<Serie>();
        }

        public void Guardar(Serie serie)
        {
            Series.Add(serie);
        }
    }
}
