// Placar de vôlei: quem ganhou mais sets?

const int Sets = 3;
int setsDoAzul = 0;    // contador
int setsDoVerde = 0;   // contador

Console.WriteLine("PLACAR DE VÔLEI");

for (int numero = 1; numero <= Sets; numero++)
{
    Console.WriteLine($"Set {numero}");
    int azul = LerPontos("  Pontos do Azul: ");
    int verde = LerPontos("  Pontos do Verde: ");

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

// ---------- Métodos ----------

int LerPontos(string pergunta)
{
    int pontos = -1;   // ainda não foi digitado

    while (pontos < 0)
    {
        Console.Write(pergunta);

        if (!int.TryParse(Console.ReadLine(), out pontos))
        {
            pontos = -1;   // letra não é ponto: pergunta de novo
        }
    }

    return pontos;
}
