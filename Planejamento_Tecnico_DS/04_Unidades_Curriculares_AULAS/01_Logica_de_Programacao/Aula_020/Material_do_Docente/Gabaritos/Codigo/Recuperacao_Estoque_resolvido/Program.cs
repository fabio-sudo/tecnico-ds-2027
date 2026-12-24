// Estoque da cantina do time: quando pedir mais copos de açaí. Dados fictícios.

const int LimiteParaRepor = 10;   // copos
const int LimiteParaPedir = 20;   // copos

int[] copos = { 4, 10, 11, 20, 21 };

for (int i = 0; i < copos.Length; i++)
{
    Console.WriteLine($"{copos[i]} copos: {Avisar(copos[i])}");
}

// ---------- Métodos ----------

string Avisar(int quantidade)
{
    if (quantidade <= LimiteParaRepor)
    {
        return "REPOR";
    }

    if (quantidade <= LimiteParaPedir)
    {
        return "PEDIR";
    }

    return "OK";
}
