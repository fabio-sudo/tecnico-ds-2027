using Exemplo_NaTomada.Aparelhos;

// Exemplo: o que está na tomada não é da mesma família, mas tudo recarrega

List<IRecarregavel> naTomada = new List<IRecarregavel>();
naTomada.Add(new Celular("Celular da Bia", 55));
naTomada.Add(new Patinete("Patinete do Téo", 50));
naTomada.Add(new Controle("Controle do videogame"));

Console.WriteLine("NA TOMADA");

foreach (IRecarregavel aparelho in naTomada)
{
    Console.WriteLine($"- {aparelho.Nome}: faltam {aparelho.CalcularMinutos()} min");
}
