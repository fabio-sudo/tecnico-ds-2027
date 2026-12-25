using AT06_SeriesParaAssistir_solucao.Listas;
using AT06_SeriesParaAssistir_solucao.Series;

// AT06 - As séries para assistir: do diagrama para o código

Serie abacate = new Serie("Planeta Abacate");
abacate.LancarEpisodio("A semente", 42);
abacate.LancarEpisodio("Sem casca", 45);

Serie serra = new Serie("Resgate na Serra");
serra.LancarEpisodio("O primeiro chamado", 38);

ListaParaAssistir sexta = new ListaParaAssistir("Sexta à noite");
sexta.Guardar(abacate);
sexta.Guardar(serra);

ListaParaAssistir familia = new ListaParaAssistir("Com a família");
familia.Guardar(serra);

List<ListaParaAssistir> listas = new List<ListaParaAssistir>();
listas.Add(sexta);
listas.Add(familia);

foreach (ListaParaAssistir lista in listas)
{
    Console.WriteLine(lista.Nome);

    foreach (Serie serie in lista.Series)
    {
        Console.WriteLine($"- {serie.Titulo}: {serie.Episodios.Count} episódio(s), {serie.CalcularMinutos()} min");
    }
}
