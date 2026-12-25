// AT06 - O cofrinho que recusa (complementar)

Cofrinho viagem = new Cofrinho("Viagem");
int[] valores = { 10, 0, 15, -20, 5 };

for (int i = 0; i < valores.Length; i++)
{
    viagem.Guardar(valores[i]);
    Console.WriteLine($"Guardou {valores[i]}");
}

Console.WriteLine($"{viagem.Nome}: {viagem.Total} reais");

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
