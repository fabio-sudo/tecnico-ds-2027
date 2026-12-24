// Exemplo resolvido: perguntar se o texto vira número

using System.Globalization;

string[] textos = { "5.2", "sem sinal", "", "6.1" };

for (int i = 0; i < textos.Length; i++)
{
    if (double.TryParse(textos[i], CultureInfo.InvariantCulture, out double distancia))
    {
        Console.WriteLine($"[{textos[i]}] é número: {distancia:F1} km");
    }
    else
    {
        Console.WriteLine($"[{textos[i]}] não é número");
    }
}
