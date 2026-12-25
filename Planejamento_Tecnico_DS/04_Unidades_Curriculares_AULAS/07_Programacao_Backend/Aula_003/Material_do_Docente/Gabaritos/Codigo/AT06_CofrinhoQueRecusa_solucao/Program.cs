// AT06 - O cofrinho que recusa (complementar)

Cofrinho viagem = new Cofrinho("Viagem");
int[] valores = { 10, 0, 15, -20, 5 };
int recusados = 0;   // contador

for (int i = 0; i < valores.Length; i++)
{
    try
    {
        viagem.Guardar(valores[i]);
        Console.WriteLine($"Guardou {valores[i]}");
    }
    catch (ArgumentException recusa)
    {
        Console.WriteLine($"RECUSADO. {recusa.Message}");
        recusados = recusados + 1;
    }
}

Console.WriteLine($"{viagem.Nome}: {viagem.Total} reais");
Console.WriteLine($"Recusados: {recusados}");

class Cofrinho
{
    public string Nome { get; private set; }
    public int Total { get; private set; }   // em reais

    public Cofrinho(string nome)
    {
        Nome = nome;
    }

    public void Guardar(int quanto)
    {
        if (quanto < 1)
        {
            throw new ArgumentException($"Valor inválido: {quanto}. Guarde 1 real ou mais.");
        }

        Total = Total + quanto;
    }
}
