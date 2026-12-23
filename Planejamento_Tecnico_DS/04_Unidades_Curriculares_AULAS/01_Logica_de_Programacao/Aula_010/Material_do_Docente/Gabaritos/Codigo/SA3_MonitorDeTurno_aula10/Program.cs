// SA3 - Monitor de Turno (Metalúrgica Horizonte, empresa fictícia)
// Autora: Ana Souza
// Etapa 1: o menu, as leituras da P-07 com recusa e o resumo do turno.

Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA HORIZONTE");
Console.WriteLine("  Monitor de Turno - Linha de prensas");
Console.WriteLine("==============================================");

int opcao = -1;        // ainda não escolheu nenhuma opção
int quantidade = 0;    // quantas leituras há no turno
double soma = 0;       // acumulador
double maxima = 0;     // o menor valor do sensor: qualquer leitura ganha
double minima = 150;   // o maior valor do sensor: qualquer leitura ganha

while (opcao != 0)
{
    Console.WriteLine();
    Console.WriteLine("1 - Registrar leituras");
    Console.WriteLine("2 - Ver resumo do turno");
    Console.WriteLine("0 - Sair");
    Console.Write("Opção: ");
    opcao = Convert.ToInt32(Console.ReadLine());

    if (opcao == 1)
    {
        soma = 0;
        maxima = 0;
        minima = 150;

        Console.Write("Quantas leituras? ");
        quantidade = Convert.ToInt32(Console.ReadLine());

        for (int leitura = 1; leitura <= quantidade; leitura++)
        {
            double temperatura = -1;   // leitura nova: ainda não foi feita

            while (temperatura < 0 || temperatura > 150)
            {
                Console.Write($"Temperatura {leitura}, de 0 a 150 °C: ");
                temperatura = Convert.ToDouble(Console.ReadLine());
            }

            soma = soma + temperatura;

            if (temperatura > maxima)
            {
                maxima = temperatura;
            }

            if (temperatura < minima)
            {
                minima = temperatura;
            }
        }

        Console.WriteLine("Leituras registradas.");
    }
    else if (opcao == 2)
    {
        if (quantidade <= 0)
        {
            Console.WriteLine("Nenhuma leitura registrada.");
        }
        else
        {
            double media = soma / quantidade;

            Console.WriteLine("RESUMO DO TURNO - Prensa P-07");
            Console.WriteLine($"Leituras: {quantidade}");
            Console.WriteLine($"Média: {media:F1} °C");
            Console.WriteLine($"Máxima: {maxima:F1} °C");
            Console.WriteLine($"Mínima: {minima:F1} °C");
        }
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
