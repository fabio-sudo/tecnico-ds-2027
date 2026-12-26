using Exemplo_QuemPassouDoLimite.Maquinas;

// Exemplo: a mesma pergunta, com foreach e com LINQ

List<Prensa> prensas = new List<Prensa>();
prensas.Add(new Prensa("PRENSA-02", 80, 86, 2015));
prensas.Add(new Prensa("PRENSA-05", 95, 31, 2019));
prensas.Add(new Prensa("PRENSA-08", 70, 90, 2012));
prensas.Add(new Prensa("PRENSA-11", 85, 88, 2021));
prensas.Add(new Prensa("PRENSA-12", 75, 75, 2023));

// 1. Quais passaram do limite? Do jeito que a gente já sabia
List<Prensa> acima = new List<Prensa>();

foreach (Prensa prensa in prensas)
{
    if (prensa.Leitura > prensa.Limite)
    {
        acima.Add(prensa);
    }
}

Console.WriteLine($"Com foreach: {acima.Count} acima do limite");

// 2. A mesma pergunta, em uma linha
List<Prensa> quentes = prensas.Where(prensa => prensa.Leitura > prensa.Limite).ToList();

Console.WriteLine($"Com LINQ: {quentes.Count} acima do limite");

// 3. Da pior para a melhor
List<Prensa> daPior = quentes.OrderByDescending(prensa => prensa.CalcularExcesso()).ToList();

foreach (Prensa prensa in daPior)
{
    Console.WriteLine($"- {prensa.Nome}: {prensa.CalcularExcesso()} °C acima");
}

// 4. Quantas são de antes de 2016?
Console.WriteLine($"De antes de 2016: {prensas.Count(prensa => prensa.Ano < 2016)}");
