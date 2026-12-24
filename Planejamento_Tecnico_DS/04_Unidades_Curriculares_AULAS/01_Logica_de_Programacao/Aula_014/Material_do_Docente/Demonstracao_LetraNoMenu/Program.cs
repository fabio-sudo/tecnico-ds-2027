// Demonstração do docente (E5): a letra digitada no menu do jogo

int opcao = -1;   // ainda não escolheu

while (opcao != 0)
{
    Console.WriteLine("1 - Jogar   0 - Sair");
    Console.Write("Opção: ");
    opcao = Convert.ToInt32(Console.ReadLine());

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
