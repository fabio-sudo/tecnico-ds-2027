// Exemplo resolvido: o copo de açaí tem três tamanhos, e só três

Copo rita = new Copo("Rita", TamanhoDoCopo.Medio);
Copo ivo = new Copo("Ivo", TamanhoDoCopo.Grande);

Console.WriteLine(rita.Tamanho);
Console.WriteLine(rita.Apresentar());
Console.WriteLine(ivo.Apresentar());

enum TamanhoDoCopo
{
    Pequeno,
    Medio,
    Grande
}

class Copo
{
    public string Cliente { get; private set; }
    public TamanhoDoCopo Tamanho { get; private set; }

    public Copo(string cliente, TamanhoDoCopo tamanho)
    {
        Cliente = cliente;
        Tamanho = tamanho;
    }

    public int CalcularMl()
    {
        if (Tamanho == TamanhoDoCopo.Pequeno)
        {
            return 300;
        }
        else if (Tamanho == TamanhoDoCopo.Medio)
        {
            return 500;
        }
        else
        {
            return 700;
        }
    }

    public string Apresentar()
    {
        return $"{Cliente}: açaí de {CalcularMl()} ml";
    }
}
