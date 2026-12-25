// Recuperação da SA1 - Parte 4: este programa funciona, mas só quem escreveu entende

C a = new C("Corrida na Lua", 120, 4, 1, "Rita");
C b = new C("Vila dos Robôs", 90, 0, 0, "");
C d = new C("Copa do Quintal", 150, 2, 2, "Ivo");
a.F();

C[] x = { a, b, d };

Console.WriteLine("LOJA DE JOGOS");
Console.WriteLine("Jogo               Preço   Caixas");
for (int i = 0; i < x.Length; i++)
{
    Console.WriteLine($"{x[i].T,-16}R$ {x[i].P,4}{x[i].Q,9}");
}

Console.WriteLine();
Console.WriteLine("PEDIDOS");
Console.WriteLine("Pedido  Cliente  Jogo            Status");
for (int i = 0; i < x.Length; i++)
{
    if (x[i].N > 0)
    {
        Console.WriteLine($"{x[i].N,-8}{x[i].L,-9}{x[i].T,-16}{x[i].S}");
    }
}

class C
{
    public string T { get; private set; }
    public int P { get; private set; }
    public int Q { get; private set; }
    public int N { get; private set; }
    public string L { get; private set; }
    public string S { get; private set; }

    public C(string t, int p, int q, int n, string l)
    {
        if (p < 1 || p > 500)
        {
            throw new ArgumentException("Erro");
        }

        T = t;
        P = p;
        Q = q;
        N = n;
        L = l;
        S = "Aberto";
    }

    public void F()
    {
        if (Q == 0 || S != "Aberto")
        {
            throw new InvalidOperationException("Erro");
        }

        Q = Q - 1;
        S = "Entregue";
    }
}
