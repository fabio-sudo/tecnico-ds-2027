// AT06 - Adivinhe a camisa do craque (complementar)
// O jogador tenta até acertar. O programa diz se o número é maior ou menor.

int camisa = 10;    // o número secreto
int palpite = 0;    // ainda não houve palpite

Console.WriteLine("Adivinhe a camisa do craque (de 1 a 99).");

while (palpite != camisa)
{
    Console.Write("Seu palpite: ");
    palpite = Convert.ToInt32(Console.ReadLine());

    if (palpite < camisa)
    {
        Console.WriteLine("É um número maior.");
    }
    else if (palpite > camisa)
    {
        Console.WriteLine("É um número menor.");
    }
}

Console.WriteLine($"Acertou! É a camisa {camisa}.");
