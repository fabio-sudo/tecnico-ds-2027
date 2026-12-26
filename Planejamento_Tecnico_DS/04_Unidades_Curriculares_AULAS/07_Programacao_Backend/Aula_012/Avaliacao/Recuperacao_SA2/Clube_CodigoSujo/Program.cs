using Clube_CodigoSujo.Inscricoes;

// Recuperação da SA2, Parte 4 - As inscrições do clube

List<Inscricao> l = new List<Inscricao>();
l.Add(new Inscricao("Rita", "futsal"));
l.Add(new Inscricao("Caio", "natação"));
l.Add(new Inscricao("Lina", "skate"));
l.Add(new Inscricao("Teo", "futsal"));
l.Add(new Inscricao("Nara", "natação"));
l.Add(new Inscricao("Davi", "skate"));

Console.WriteLine("INSCRIÇÕES DO MÊS");

int x = 0;
int y = 0;
foreach (Inscricao i in l)
{
    if (i.Modalidade == "futsal")
    {
        x = x + 1;
        y = y + 70;
    }
}
Console.WriteLine($"futsal: {x} inscrições, {y} reais");

int x2 = 0;
int y2 = 0;
foreach (Inscricao i in l)
{
    if (i.Modalidade == "natação")
    {
        x2 = x2 + 1;
        y2 = y2 + 90;
    }
}
Console.WriteLine($"natação: {x2} inscrições, {y2} reais");

int x3 = 0;
int y3 = 0;
foreach (Inscricao i in l)
{
    if (i.Modalidade == "skate")
    {
        x3 = x3 + 1;
        y3 = y3 + 50;
    }
}
Console.WriteLine($"skate: {x3} inscrições, {y3} reais");

Console.WriteLine($"Total: {y + y2 + y3} reais");
