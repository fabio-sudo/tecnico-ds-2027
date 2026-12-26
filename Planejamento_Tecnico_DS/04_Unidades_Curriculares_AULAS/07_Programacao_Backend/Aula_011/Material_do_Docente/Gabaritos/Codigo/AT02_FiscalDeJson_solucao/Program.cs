using System.Text.Json;

// AT02 - O fiscal de JSON
// Ele lê os seis arquivos da pasta saves e diz quem passa.

List<string> nomes = new List<string>() { "A", "B", "C", "D", "E", "F" };

foreach (string nome in nomes)
{
    string texto = File.ReadAllText($"../../../saves/{nome}.json");

    try
    {
        JsonDocument.Parse(texto);
        Console.WriteLine($"{nome}: passa");
    }
    catch (JsonException erro)
    {
        Console.WriteLine($"{nome}: parou na linha {erro.LineNumber + 1}");
    }
}
