// SA3 - Monitor de Turno (Metalúrgica Horizonte, empresa fictícia)
// Autora: Ana Souza
// Etapa 1: o menu que volta até o usuário escolher Sair.

Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA HORIZONTE");
Console.WriteLine("  Monitor de Turno - Linha de prensas");
Console.WriteLine("==============================================");

int opcao = -1;   // ainda não escolheu nenhuma opção

while (opcao != 0)
{
    Console.WriteLine();
    Console.WriteLine("1 - Registrar leitura");
    Console.WriteLine("2 - Ver resumo do turno");
    Console.WriteLine("0 - Sair");
    Console.Write("Opção: ");
    opcao = Convert.ToInt32(Console.ReadLine());

    if (opcao == 1)
    {
        Console.WriteLine("Registrar leitura: em construção.");
    }
    else if (opcao == 2)
    {
        Console.WriteLine("Resumo do turno: em construção.");
    }
    else if (opcao == 0)
    {
        Console.WriteLine("Turno encerrado. Até logo!");
    }
    else
    {
        Console.WriteLine("Opção inválida. Escolha 1, 2 ou 0.");
    }
}
