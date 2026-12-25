// Recuperação da SA1 - a loja de jogos sem proteção (ponto de partida da Parte 2)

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
    public string Titulo { get; set; }
    public int Preco { get; set; }     // em reais
    public int Caixas { get; set; }

    public Jogo(string titulo, int preco, int caixas)
    {
        Titulo = titulo;
        Preco = preco;
        Caixas = caixas;
    }

    public void Vender()
    {
        Caixas = Caixas - 1;
    }
}

class Pedido
{
    public int Numero { get; set; }
    public string Cliente { get; set; }
    public Jogo Jogo { get; set; }
    public string Status { get; set; }

    public Pedido(int numero, string cliente, Jogo jogo)
    {
        Numero = numero;
        Cliente = cliente;
        Jogo = jogo;
        Status = "Aberto";
    }

    public void Entregar()
    {
        Status = "Entregue";
    }

    public void Cancelar()
    {
        Status = "Cancelado";
    }
}
