// SA3 - Monitor de Turno (Metalúrgica Horizonte, empresa fictícia)
// Autora: Ana Souza
// Etapa 3, em andamento: a tabela das prensas vem do arquivo do coletor.

using System.Globalization;

Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA HORIZONTE");
Console.WriteLine("  Monitor de Turno - Linha de prensas");
Console.WriteLine("==============================================");

int opcao = -1;        // ainda não escolheu nenhuma opção
int quantidade = 0;    // quantas leituras há no turno
double[] temperaturas = new double[0];   // as leituras do turno: ainda não há nenhuma

// A tabela do turno: linha = prensa (3); coluna = hora (4)
string[] prensas = { "P-03", "P-07", "P-09" };
int maquinas = 3;
int horas = 4;
string arquivo = "leituras_turno.csv";   // gravado pelo coletor

while (opcao != 0)
{
    Console.WriteLine();
    Console.WriteLine("1 - Registrar leituras");
    Console.WriteLine("2 - Ver resumo do turno");
    Console.WriteLine("3 - Ver leituras do turno");
    Console.WriteLine("4 - Ver tabela das prensas");
    Console.WriteLine("0 - Sair");
    Console.Write("Opção: ");
    opcao = Convert.ToInt32(Console.ReadLine());

    if (opcao == 1)
    {
        quantidade = 0;   // registro novo: ainda não foi digitada

        while (quantidade < 1 || quantidade > 8)
        {
            Console.Write("Quantas leituras, de 1 a 8? ");
            quantidade = Convert.ToInt32(Console.ReadLine());
        }

        temperaturas = new double[quantidade];

        for (int i = 0; i < temperaturas.Length; i++)
        {
            double temperatura = -1;   // leitura nova: ainda não foi feita

            while (temperatura < 0 || temperatura > 150)
            {
                Console.Write($"Temperatura {i + 1}, de 0 a 150 °C: ");
                temperatura = Convert.ToDouble(Console.ReadLine());
            }

            temperaturas[i] = temperatura;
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
            double soma = 0;          // acumulador
            double maxima = 0;        // o menor valor do sensor: qualquer leitura ganha
            double minima = 150;      // o maior valor do sensor: qualquer leitura ganha
            int leituraDaMaxima = 1;  // até aparecer outra, a maior é a primeira
            int alertas = 0;          // contador

            for (int i = 0; i < temperaturas.Length; i++)
            {
                soma = soma + temperaturas[i];

                if (temperaturas[i] > maxima)
                {
                    maxima = temperaturas[i];
                    leituraDaMaxima = i + 1;
                }

                if (temperaturas[i] < minima)
                {
                    minima = temperaturas[i];
                }

                if (temperaturas[i] >= 70)
                {
                    alertas = alertas + 1;
                }
            }

            double media = soma / quantidade;

            Console.WriteLine("RESUMO DO TURNO - Prensa P-07");
            Console.WriteLine($"Leituras: {quantidade}");
            Console.WriteLine($"Média: {media:F1} °C");
            Console.WriteLine($"Máxima: {maxima:F1} °C, na leitura {leituraDaMaxima}");
            Console.WriteLine($"Mínima: {minima:F1} °C");
            Console.WriteLine($"Alertas: {alertas}");
        }
    }
    else if (opcao == 3)
    {
        if (quantidade == 0)
        {
            Console.WriteLine("Nenhuma leitura registrada.");
        }
        else
        {
            Console.WriteLine("LEITURAS DO TURNO - Prensa P-07");

            for (int i = 0; i < temperaturas.Length; i++)
            {
                if (temperaturas[i] >= 70)
                {
                    Console.WriteLine($"Leitura {i + 1}: {temperaturas[i]:F1} °C - ALERTA");
                }
                else
                {
                    Console.WriteLine($"Leitura {i + 1}: {temperaturas[i]:F1} °C");
                }
            }
        }
    }
    else if (opcao == 4)
    {
        if (File.Exists(arquivo))
        {
            double[,] tabela = new double[maquinas, horas];   // vazia: os valores vêm do arquivo
            string[] linhas = File.ReadAllLines(arquivo);
            Console.WriteLine($"Arquivo {arquivo}: {linhas.Length - 1} leituras.");

            for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
            {
                string[] campos = linhas[i].Split(';');
                int hora = Convert.ToInt32(campos[1]);
                double temperatura = Convert.ToDouble(campos[2], CultureInfo.InvariantCulture);   // com ponto

                for (int maquina = 0; maquina < maquinas; maquina++)   // de qual prensa é esta linha?
                {
                    if (prensas[maquina] == campos[0])
                    {
                        tabela[maquina, hora - 1] = temperatura;
                    }
                }
            }

            Console.WriteLine("TABELA DO TURNO - temperatura em °C");
            Console.WriteLine("         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas");

            for (int maquina = 0; maquina < maquinas; maquina++)
            {
                double soma = 0;   // acumulador: começa de novo a cada prensa
                int alertas = 0;   // contador: começa de novo a cada prensa

                Console.Write($"{prensas[maquina]}   ");

                for (int hora = 0; hora < horas; hora++)
                {
                    Console.Write($"{tabela[maquina, hora],8:F1}");
                    soma = soma + tabela[maquina, hora];

                    if (tabela[maquina, hora] >= 70)
                    {
                        alertas = alertas + 1;
                    }
                }

                double media = soma / horas;
                Console.WriteLine($"{media,8:F1}{alertas,9}");
            }

            int totalDeAlertas = 0;

            Console.Write("Alertas");

            for (int hora = 0; hora < horas; hora++)
            {
                int alertasDaHora = 0;   // contador: começa de novo a cada hora

                for (int maquina = 0; maquina < maquinas; maquina++)
                {
                    if (tabela[maquina, hora] >= 70)
                    {
                        alertasDaHora = alertasDaHora + 1;
                    }
                }

                Console.Write($"{alertasDaHora,8}");
                totalDeAlertas = totalDeAlertas + alertasDaHora;
            }

            Console.WriteLine($"   Total: {totalDeAlertas}");
        }
        else
        {
            Console.WriteLine($"Arquivo {arquivo} não encontrado. Confira se o coletor gravou o arquivo.");
        }
    }
    else if (opcao == 0)
    {
        Console.WriteLine("Turno encerrado. Até logo!");
    }
    else
    {
        Console.WriteLine("Opção inválida. Escolha 1, 2, 3, 4 ou 0.");
    }
}
