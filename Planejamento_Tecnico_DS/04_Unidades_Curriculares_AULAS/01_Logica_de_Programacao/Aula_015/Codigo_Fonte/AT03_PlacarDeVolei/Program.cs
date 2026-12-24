// Placar de vôlei: quem ganhou mais sets?

const int Sets = 3;
int setsDoAzul = 0;    // contador
int setsDoVerde = 0;   // contador

Console.WriteLine("PLACAR DE VÔLEI");

for (int numero = 1; numero <= Sets; numero++)
{
    Console.WriteLine($"Set {numero}");
    Console.Write("  Pontos do Azul: ");
    int azul = Convert.ToInt32(Console.ReadLine());
    Console.Write("  Pontos do Verde: ");
    int verde = Convert.ToInt32(Console.ReadLine());

    if (azul > verde)
    {
        setsDoAzul = setsDoAzul + 1;
    }
    else
    {
        setsDoVerde = setsDoVerde + 1;
    }
}

Console.WriteLine($"Azul {setsDoAzul} x {setsDoVerde} Verde");
