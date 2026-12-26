using Clube_ComIf.Espacos;

// Recuperação da SA2, Parte 1 - O clube do bairro (fictício)

Espaco quadra01 = new Espaco("QUADRA-01", "quadra", 12);
Espaco quadra02 = new Espaco("QUADRA-02", "quadra", 12);
Espaco piscina01 = new Espaco("PISCINA-01", "piscina", 26);
Espaco piscina02 = new Espaco("PISCINA-02", "piscina", 26);

quadra01.Registrar(10);
quadra02.Registrar(15);
piscina01.Registrar(27);
piscina02.Registrar(24);

List<Espaco> espacos = new List<Espaco>();
espacos.Add(quadra01);
espacos.Add(quadra02);
espacos.Add(piscina01);
espacos.Add(piscina02);

Console.WriteLine("CONFERÊNCIA DO DIA");

foreach (Espaco espaco in espacos)
{
    Console.WriteLine($"{espaco.Nome,-12}{espaco.Conferir()}");
}
