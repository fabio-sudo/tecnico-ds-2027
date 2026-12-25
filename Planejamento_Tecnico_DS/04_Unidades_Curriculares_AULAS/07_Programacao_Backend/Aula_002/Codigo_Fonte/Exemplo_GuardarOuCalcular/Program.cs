// Exemplo resolvido: guardar ou calcular?

Mochila minha = new Mochila(20);

minha.Colocar(12);
Console.WriteLine($"{minha.Peso} de {minha.PesoMaximo} kg: {minha.CalcularAviso()}");

minha.Colocar(15);
Console.WriteLine($"{minha.Peso} de {minha.PesoMaximo} kg: {minha.CalcularAviso()}");

class Mochila
{
    public int PesoMaximo;   // em kg
    public int Peso;         // em kg

    public Mochila(int maximo)
    {
        PesoMaximo = maximo;
    }

    public void Colocar(int quilos)
    {
        Peso = Peso + quilos;
    }

    public string CalcularAviso()
    {
        if (Peso > PesoMaximo)
        {
            return "pesada demais";
        }
        else
        {
            return "tudo certo";
        }
    }
}
