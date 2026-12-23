// AT03 - Os gols jogo a jogo (prática guiada)
// O vetor guarda os gols de cada jogo. Dá para mostrar todos e consultar um só.

int[] gols = new int[4];   // 4 lugares, todos começando com 0
int total = 0;             // acumulador

for (int i = 0; i < gols.Length; i++)
{
    Console.Write($"Gols no jogo {i + 1}: ");
    gols[i] = Convert.ToInt32(Console.ReadLine());

    total = total + gols[i];
}

Console.WriteLine($"Total de gols: {total}");

for (int i = 0; i < gols.Length; i++)
{
    Console.WriteLine($"Jogo {i + 1}: {gols[i]}");
}

int numero = 0;   // ainda não escolheu nenhum jogo

while (numero < 1 || numero > gols.Length)
{
    Console.Write("Qual jogo você quer ver? ");
    numero = Convert.ToInt32(Console.ReadLine());
}

Console.WriteLine($"Gols no jogo {numero}: {gols[numero - 1]}");
