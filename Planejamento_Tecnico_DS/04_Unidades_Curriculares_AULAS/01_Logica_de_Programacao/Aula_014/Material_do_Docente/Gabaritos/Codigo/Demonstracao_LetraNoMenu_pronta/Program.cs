// Demonstração do docente (E5): a letra digitada no menu do jogo

int opcao = -1;   // ainda não escolheu

while (opcao != 0)
{
    Console.WriteLine("1 - Jogar   0 - Sair");
    Console.Write("Opção: ");

    if (!int.TryParse(Console.ReadLine(), out opcao))
    {
        opcao = -1;   // letra não é opção
    }

    if (opcao == 1)
    {
        Console.WriteLine("Partida iniciada.");
    }
    else if (opcao == 0)
    {
        Console.WriteLine("Até logo!");
    }
    else
    {
        Console.WriteLine("Opção inválida.");
    }
}
