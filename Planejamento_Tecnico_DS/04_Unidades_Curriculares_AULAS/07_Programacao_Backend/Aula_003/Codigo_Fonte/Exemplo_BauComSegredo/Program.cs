// Exemplo resolvido: o baú que não conta o segredo

Bau bau = new Bau(472);

Console.WriteLine(bau.TentarAbrir(100));
Console.WriteLine(bau.TentarAbrir(472));

class Bau
{
    private int _segredo;

    public Bau(int numero)
    {
        _segredo = numero;
    }

    public string TentarAbrir(int numero)
    {
        if (numero == _segredo)
        {
            return "Abriu!";
        }
        else
        {
            return "Continua fechado.";
        }
    }
}
