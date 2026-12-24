// Exemplo resolvido: um método que só faz, sem devolver nada

string[] escalacao = { "10 - Ana", "4 - Bia", "8 - Caio" };
string[] reservas = { "1 - Duda", "7 - Eva" };

Console.WriteLine("Titulares");
MostrarLinhas(escalacao);
Console.WriteLine("Reservas");
MostrarLinhas(reservas);

void MostrarLinhas(string[] linhas)
{
    for (int i = 0; i < linhas.Length; i++)
    {
        Console.WriteLine($"  {linhas[i]}");
    }
}
