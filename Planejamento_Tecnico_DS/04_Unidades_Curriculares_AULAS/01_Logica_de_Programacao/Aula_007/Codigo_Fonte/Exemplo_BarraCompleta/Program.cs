// Exemplo resolvido: a barra de energia completa (decisão encadeada)
// Três situações, testadas em ordem: a mais grave primeiro (Aula 5).

Console.Write("Energia do personagem (0 a 100): ");
int energia = Convert.ToInt32(Console.ReadLine());

if (energia <= 0)
{
    Console.WriteLine("FIM DE JOGO");
}
else if (energia <= 25)
{
    Console.WriteLine("Barra: PERIGO (vermelha)");
}
else
{
    Console.WriteLine("Barra: OK (verde)");
}
