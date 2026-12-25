// Recuperação da SA1 - a loja de jogos (o código para desenhar na Parte 3)

Jogo corrida = new Jogo("Corrida na Lua", 120, 4);
Jogo vila = new Jogo("Vila dos Robôs", 90, 0);
Jogo copa = new Jogo("Copa do Quintal", 150, 2);

Pedido pedido1 = new Pedido(1, "Rita", corrida);
Pedido pedido2 = new Pedido(2, "Ivo", copa);

corrida.Vender();
pedido1.Entregar();

Jogo[] jogos = { corrida, vila, copa };
Pedido[] pedidos = { pedido1, pedido2 };

Console.WriteLine("LOJA DE JOGOS");
Console.WriteLine("Jogo               Preço   Caixas");

for (int i = 0; i < jogos.Length; i++)
{
    Console.WriteLine($"{jogos[i].Titulo,-16}R$ {jogos[i].Preco,4}{jogos[i].Caixas,9}");
}

Console.WriteLine();
Console.WriteLine("PEDIDOS");
Console.WriteLine("Pedido  Cliente  Jogo            Status");

for (int i = 0; i < pedidos.Length; i++)
{
    Console.WriteLine($"{pedidos[i].Numero,-8}{pedidos[i].Cliente,-9}{pedidos[i].Jogo.Titulo,-16}{pedidos[i].Status}");
}

class Jogo
{
    const int PrecoMaximo = 500;   // em reais

    public string Titulo { get; private set; }
    public int Preco { get; private set; }     // em reais
    public int Caixas { get; private set; }

    public Jogo(string titulo, int preco, int caixas)
    {
        if (preco < 1 || preco > PrecoMaximo)
        {
            throw new ArgumentException($"Preço inválido em {titulo}: R$ {preco}. Use de 1 a {PrecoMaximo}.");
        }

        Titulo = titulo;
        Preco = preco;
        Caixas = caixas;
    }

    public void Vender()
    {
        if (Caixas == 0)
        {
            throw new InvalidOperationException($"Não há caixa de {Titulo} para vender.");
        }

        Caixas = Caixas - 1;
    }
}

enum StatusDoPedido
{
    Aberto,
    Entregue,
    Cancelado
}

class Pedido
{
    public int Numero { get; private set; }
    public string Cliente { get; private set; }
    public Jogo Jogo { get; private set; }
    public StatusDoPedido Status { get; private set; }

    public Pedido(int numero, string cliente, Jogo jogo)
    {
        Numero = numero;
        Cliente = cliente;
        Jogo = jogo;
        Status = StatusDoPedido.Aberto;
    }

    public void Entregar()
    {
        if (Status != StatusDoPedido.Aberto)
        {
            throw new InvalidOperationException($"O pedido {Numero} está {Status}. Só dá para entregar um pedido Aberto.");
        }

        Status = StatusDoPedido.Entregue;
    }

    public void Cancelar()
    {
        if (Status != StatusDoPedido.Aberto)
        {
            throw new InvalidOperationException($"O pedido {Numero} está {Status}. Só dá para cancelar um pedido Aberto.");
        }

        Status = StatusDoPedido.Cancelado;
    }
}
