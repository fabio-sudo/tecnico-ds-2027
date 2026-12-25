// Recuperação da SA1 - A loja de jogos em vetores paralelos (ponto de partida da Parte 1)

string[] titulos = { "Corrida na Lua", "Vila dos Robôs", "Copa do Quintal" };
int[] precos = { 120, 90, 150 };          // em reais
int[] caixas = { 3, 0, 2 };               // quantas caixas há na loja

int[] numeros = { 1, 2 };
string[] clientes = { "Rita", "Ivo" };
int[] jogoDoPedido = { 0, 2 };            // a posição do jogo nos vetores de cima
string[] statusDoPedido = { "Entregue", "Aberto" };

Console.WriteLine("LOJA DE JOGOS");
Console.WriteLine("Jogo               Preço   Caixas");

for (int i = 0; i < titulos.Length; i++)
{
    Console.WriteLine($"{titulos[i],-16}R$ {precos[i],4}{caixas[i],9}");
}

Console.WriteLine();
Console.WriteLine("PEDIDOS");
Console.WriteLine("Pedido  Cliente  Jogo            Status");

for (int i = 0; i < numeros.Length; i++)
{
    Console.WriteLine($"{numeros[i],-8}{clientes[i],-9}{titulos[jogoDoPedido[i]],-16}{statusDoPedido[i]}");
}
